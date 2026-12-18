# TVT-MP 時間価値取引型交差点管理 詳細設計メモ 第6巻

作成日: 2026-12-14

本書は、内部交差点の**即時Uターン禁止**について、詳細設計第5巻 **§32.41** の実装前確定設計に対する**実装単位1〜10の実装記録**と、**読み取り専用反証レビュー・追加検証**の記録である。実装単位10は新規 runner 作成と軽量検証までで、3,000台 simulation の実走行完了とは区別する。

**2026-12-17 追記。** 2,000台・即時Uターン禁止の**予備検証**は本書 **§20** に記録する。**追記（最新）。** FCFS・TVT-MP・signalized UXsim の **DUO 更新 600秒／50秒**あわせて **6ケース**がすべて完走・監査済みである（§20.2〜§20.8）。研究**標準は 3,000 台**のままである。2,000台結果を正式な 3,000台比較へ混入させない。**実装単位11**の 3,000台正式監査・再実験は**未完了**である。

進捗の最新再開地点は `ORDER_EXCHANGE_PROGRESS_5.md` である。

第5巻 §32.41.15 の「production 未変更」「実装未着手」「test 未着手」は **2026-12-09 時点の歴史**である。削除しない。最新の実装・検証状態は本書を参照する。

## 1. 文書の目的と適用範囲

本書の目的は、後日の新しい作業から即時Uターン禁止改修を正確に再開できるよう、次を残すことである。

- 確定設計のうち、実装単位1〜9でコードになった契約
- 実装した production 関数と接続箇所
- 発見した不整合、原因、採用した修正
- 専用testと方式別統合testで確認した範囲
- 確認していない範囲
- 実装単位10の完了範囲と、実装単位11の再開条件
- 反証レビュー、baseline／Candidate 進路・到着時刻差、追加 test A〜D
- 2,000台・即時Uターン禁止の予備検証結果（FCFS／TVT-MP／signalized × DUO 600秒／50秒の6ケース完走・監査、§20）

適用範囲は即時Uターン禁止改修である。TVT-MP の経済評価、支払い、順位台帳、600秒・50秒の既存実験結果そのものは変更しない。

新しいフェーズ名称は置かない。実装単位の番号は第5巻 **§32.41.14** の1〜11をそのまま使う。

## 2. 第5巻との関係

| 文書 | 役割 |
|------|------|
| `ORDER_EXCHANGE_TIME_VALUE_TRANSACTION_DESIGN_NOTES_5.md` **§32.40** | 即時Uターンの発見、600秒／50秒の件数、採用方針。歴史として維持 |
| 同 **§32.41.2〜§32.41.16** | 実装前の確定設計。契約の正本。本文は書き換えない |
| 同 **§32.41.15** | 当時は実装未着手。最新状態ではない |
| 本書 | 実装単位1〜10の実装・修正・検証、反証レビュー、2,000台予備検証（§20）の記録 |
| `ORDER_EXCHANGE_PROGRESS_4.md` **§21.9.42** | 実装着手前の進捗。歴史として維持 |
| `ORDER_EXCHANGE_PROGRESS_5.md` | 実装単位1〜10、追加 test、2,000台予備検証の進捗 |

第5巻の設計を、実装中に変更した箇所は **BATCH Level 2 の星型 mimic に対する Case E** だけである。共通判定 `Node.is_immediate_u_turn` の Node identity 契約自体は変えていない。変えたのは、星型 mimic では mimic Node 上の identity が実 World の Uターン関係を表さないため、**判定を実 World の Link へ戻してから同じ共通判定を呼ぶ**点である。

第5巻 §32.41.2 に挙がる名称候補（`filter_outlinks_excluding_immediate_u_turn`、`require_route_is_not_prohibited_immediate_u_turn`）は設計時の候補名である。実装の共有入口は `Node.is_immediate_u_turn` であり、各方式の helper がそれを呼ぶ。

## 3. 参照正本

設計:

- 第5巻 §32.41.2 属性と helper の役割
- §32.41.3 共通判定（Node identity、self-loop 除外、平行 Link）
- §32.41.4 新規選択時の候補除外
- §32.41.5 保存済み進路は差し替えない
- §32.41.6 仮進路
- §32.41.8 fail-fast と隠れた fallback 禁止
- §32.41.11 合法候補 0 件
- §32.41.12 self-loop は禁止対象外
- §32.41.13 test と監査
- §32.41.14 実装単位
- §32.41.15 当時の未着手状態（歴史）
- §32.41.16 当時未確定だった項目

進捗:

- 第4巻 §21.9.42（実装着手前）
- 第5巻（本書と対になる最新進捗）

## 4. 実装単位1〜9の実装記録

第5巻 §32.41.14 の順序に従う。実装単位10は本書 §13.1・§14。実装単位11の 3,000台正式再実験は未完了（本書 §13.2）。2,000台予備検証は §20。

| 単位 | 内容 | 状態 |
|------|------|------|
| 1 | `prohibit_immediate_u_turn` と `is_immediate_u_turn` | 実装済み |
| 2 | `route_next_link_choice` への接続 | 実装済み |
| 3 | 共通判定・通常選択・合法候補0件・RNG・World copy の単体test | 実装済み |
| 4 | Candidate 保存済み進路 | 実装済み |
| 5 | Candidate unbound 仮進路 | 実装済み |
| 6 | BATCH Level 2 固定進路 | 実装済み。のちに Case E へ接続 |
| 7 | BATCH Level 2 仮進路 | 実装済み。のちに Case E へ接続 |
| 8 | 最終 transfer 防御 | 実装済み。Level 2 は Case E へ接続 |
| 9 | 方式別の小規模統合test | 実装済み。ただし §12 の未検証が残る |
| 10 | 新規 runner で内部36 Node を禁止 | **完了（runner 作成・軽量検証）。3,000台 simulation 未実行**（§13.1） |
| 11 | 新規 scenario での再実験と比較 | 未着手 |

**表の履歴。** 上記単位10の「未着手」は、本書 **2026-12-14 初版**時点の記録であった。§13.1 に当時の文言を残す。

変更した production は次の5ファイルである。

- `uxsim/uxsim.py`
- `uxsim/order_control_tvt_mp_candidate_local_vehicle_advance.py`
- `uxsim/order_control_tvt_mp_candidate_unbound_fcfs_transfer.py`
- `uxsim/order_control_tvt_mp_candidate_binding_transfer.py`
- `uxsim/order_control_batch_level_2_reference.py`

**現在の Git 状態。** 実装単位1〜9の上記5ファイルと、当時の専用 test 9件・研究メモ（本書・進捗第5巻の初版）は **commit `1a978a6` で保存・push 済み**である。

**歴史（本書 2026-12-14 初版時点）。** この5ファイルは「未コミット」と記載していた。

`diagnostics` 内の古い Level 2 複製は変更していない。

## 5. 共通Uターン判定

実装は `Node.is_immediate_u_turn(current_inlink, candidate_outlink)`（`uxsim/uxsim.py`）である。

判定は Link 名の文字列解析ではない。Node object identity（`is` / `is not`）を使う。

`prohibit_immediate_u_turn` が False なら常に False を返す。これが禁止設定 False の後方互換である。既定値は False。

True のとき、次をすべて満たすと True になる。

1. `current_inlink.end_node is` この Node
2. `current_inlink.start_node is not` この Node（self-loop はここで除外）
3. `candidate_outlink.start_node is` この Node
4. `candidate_outlink.end_node is current_inlink.start_node`

平行する B→A が複数あっても、終端 Node が同じなら各 outlink が個別に True になる。最初の1本だけを禁止する実装にはしていない。

self-loop（start と end が同じ Node）は §32.41.12 どおり禁止対象外である。専用の mimic 側判定式は追加していない。

## 6. 方式別の実装

### 6.1 通常 route choice と specified_route

`Vehicle.route_next_link_choice` は、禁止対象 Node では Uターン outlink を候補から外したあと、既存の hard deterministic または確率選択を行う。指定経路（specified route）も、禁止 Uターンを隠れた fallback で復活させない。

signalized UXsim、FCFS、TVT-MP 実 World の通常走行は、この選択を通る。

### 6.2 Candidate 保存済み進路

保存済み進路が禁止 Uターンなら、別 outlink へ差し替えない。`RuntimeError` で停止する。

対象の主ファイルは `order_control_tvt_mp_candidate_local_vehicle_advance.py`。局所 Node は baseline snapshot の pickle 複製なので、実 Node の `prohibit_immediate_u_turn=True` は局所 Node へ属性として残る。

### 6.3 Candidate unbound 仮進路

保存済み進路がない車両は、構造上の合法 outlink から Uターンを除き、その後に容量・入口空間と Vehicle ID 剰余選択を行う。

除外後に outlink が元からあるのに合法候補が 0 件なら `RuntimeError`。容量不足は待ちであり、Uターンの再許可ではない。

対象の主ファイルは `order_control_tvt_mp_candidate_unbound_fcfs_transfer.py`。

### 6.4 BATCH Level 2 固定進路と仮進路

固定進路（kind A）は `_require_fixed_route_not_prohibited_immediate_u_turn`。禁止なら進路を kind B へ落とさず、Vehicle ID 仮進路へ fallback せず、clearance や容量不足より前に `RuntimeError` で停止する。

仮進路（kind B）は `_structural_legal_outlinks_excluding_immediate_u_turn`。outlink.id 昇順、構造上合法と現在 acceptable の分離、流入容量、入口空間、Vehicle ID 剰余、`virtual_outlink_choices` の記録形式は維持する。構造上合法が 0 件なら `RuntimeError`。容量・入口空間不足で現在候補が 0 件なら `STOP_QUEUE`。

正式 mimic では、これらの判定は §7 の Case E を通る。

### 6.5 最終 transfer 防御

防御は第二の進路選択ではない。禁止なら物理状態を書く前に停止し、別 outlink へ差し替えない。`route_next_link` も書き換えない。

### 6.6 Candidate binding partition 1 と baseline 進路

TVT-MP の **baseline 仮想 World** では、過去から引き継ぐのは**確定 C 順位**であり、**過去の進路そのものではない**。baseline 内の live 進路は、通常 UXsim の `route_next_link_choice` 等が決める。過去の formal route が baseline の live 選択を拘束する設計ではない。

**Candidate 局所 World** は **real World** を T 時点で copy したものである（baseline fork の World ではない）。horizon は研究設定どおり `configured_horizon_steps`（多くは baseline と同じ step 数）で進める。

**binding partition 1**（`order_control_tvt_mp_local_binding_rank_sequence.py`）で進路を決めるとき、今回 baseline から参照する優先順は次である。

1. 今回 baseline の**物理通過時進路**（passage）
2. 今回 baseline の**到着時進路**（arrival）
3. 上記がなく、かつ **snapshot 時点で対象 Node に未到着**のときだけ、**過去 formal route**（`rank_state.formal_route_next_link_name`）へ fallback する

3 の fallback の帳簿上の出所は **`RANK_LEDGER_FORMAL_ROUTE`** である。この fallback は**順位台帳を更新せず**、baseline の live 進路も拘束しない。

**unbound 車両**（保存済み binding 進路が無い場合）は、baseline 進路があればそれを使う。なければ、禁止 Uターンを除外した**仮進路**を選ぶ（§6.3）。

**Candidate 新規到着**（局所 advance で inlink から対象 Node に到達したとき）は、`order_control_tvt_mp_candidate_local_vehicle_advance.py` の production 経路で `_apply_current_target_binding_route` → `incoming_vehicles.append` → `record_order_control_node_arrival` が走る。禁止 Uターン判定は物理状態変更前である（§6.2・§8）。

## 7. BATCH Level 2 Case E

### 7.1 発見した構造

正式 mimic は星型である。`_build_mimic_world` は次を作る。

- 上流: ``_mimic_up_<実inlink名>``
- 中央: 実 Node と同名の mimic Node
- 下流: `_mimic_sink_<実outlink名>`

実 World の A→B の直後の B→A は、mimic では次になる。

- inlink: `_mimic_up_A_to_B` → 中央 B
- outlink: 中央 B → `_mimic_sink_B_to_A`

`is_immediate_u_turn` は「outlink の終端 Node が inlink の開始 Node と同一 object」かを見る。星型では開始 Node と終端 sink が別 object なので、mimic Node 上で呼んでも実 World の Uターンを True にできない。

`prohibit_immediate_u_turn=True` を mimic Node へコピーするだけでは足りない。属性はコピー済みでも、Node identity が実 World と一致しない。

### 7.2 採用した Case E

`uxsim/order_control_batch_level_2_reference.py` のみを変更した。`Node.is_immediate_u_turn` の意味は変えていない。星型の長さ、自由流速度、容量、車線、clearance、sink、時間進行、RNG、Vehicle ID 剰余も変えていない。

対応表:

- 既存の `node_maps["real_to_mimic_link"]` は維持する。
- `_build_mimic_world` がその逆写像 `mimic_to_real_link` を作る。Link object identity である。Link 名の解析では探さない。平行 Link も1本ずつ別 object として対応する。
- 戻り値の `node_maps` とトップレベルに載せる。World 全体のグローバル変数や module 変数には置かない。1回の Level 2 推定の中だけで使う。

引継ぎ:

```
estimate_order_control_batch_t_trigger_level_2_reference
  → _run_limited_virtual_loop
    → _serve_reference_batch_queue
      → _evaluate_vehicle_reference
        → _transfer_vehicle_reference
```

各段は keyword-only の `real_node` と `mimic_to_real_link` を渡す。正式入口は bundle の `node_maps` から取る。

共通 helper:

`_is_prohibited_immediate_u_turn_in_level_2`

責務は1つである。mimic Link を実 Link へ戻し、`real_node.is_immediate_u_turn(real_inlink, real_outlink)` を呼ぶ。Uターンの Node 関係を helper 内に再実装しない。

接続した3か所:

1. 固定進路: `_require_fixed_route_not_prohibited_immediate_u_turn`
2. 仮進路候補: `_structural_legal_outlinks_excluding_immediate_u_turn`
3. 最終防御: `_require_level_2_transfer_not_prohibited_immediate_u_turn`

例外:

正式経路で `real_node` と `mimic_to_real_link` の片方だけ、または必要な mimic Link が map に無い場合は `RuntimeError`。Node 名、mimic Link 名、対応表の不整合を含める。

次はしない。判定省略、False を返して通過、mimic Node への黙った fallback、Link 名からの推測、別 outlink の選択。

手製 World の単体testとの互換:

`real_node` と `mimic_to_real_link` は optional keyword-only である。両方省略のときだけ、その World 内の `Node.is_immediate_u_turn` を使う。実装単位6〜8の直接単体testは対応表を渡さない。正式 mimic 経路は必ず対応表を渡す。未指定の単体testと、正式経路で map が壊れた状態を同じ fallback にしない。

self-loop:

正式 `_build_mimic_world` は、同一 Link が inlink かつ outlink の self-loop を星型へ二重登録できない。Case E は判定式を mimic 側へ追加せず、実 Node の共通判定へ委譲する。self-loop の単体確認は identity map で共通判定を呼ぶ形に留まり、正式星型 mimic 上の self-loop 再現は未解決である。

## 8. 最終 transfer 防御の対象6経路

防御は通過を決めたあと、物理移動の前に置く。別の合法 outlink は選ばない。

| # | 経路 | 実装 |
|---|------|------|
| 1 | 通常 merge、signalized UXsim、TVT-MP 実 World の共通 transfer | `Node._transfer_one_vehicle_between_links` が `Node._require_final_transfer_not_prohibited_immediate_u_turn` を `transfer_context="normal / shared transfer"` で呼ぶ |
| 2 | 現行 BATCH service queue | `_serve_order_control_batch_service_queue_internal` が clearance・容量の前と、物理移動 `_transfer_vehicle` の両方で同 helper を `"BATCH service queue"` で呼ぶ |
| 3 | FCFS clearance なし | `transfer_fcfs_no_clearance` が `"FCFS no-clearance"` で呼ぶ |
| 4 | FCFS clearance あり | `transfer_fcfs_clearance` が `"FCFS clearance"` で呼ぶ |
| 5 | Candidate binding と unbound の共通 transfer | `order_control_tvt_mp_candidate_binding_transfer._require_candidate_local_transfer_not_prohibited_immediate_u_turn`。`_transfer_one_vehicle_like_uxsim` の先頭で呼ぶ。局所 Node の `is_immediate_u_turn` を使う |
| 6 | BATCH Level 2 transfer | `_require_level_2_transfer_not_prohibited_immediate_u_turn`。正式 mimic では Case E 経由で実 Node の `is_immediate_u_turn` を使う |

1〜4は実 World の Node 上で共通判定を直接呼ぶ。5は局所コピー上の Node で呼ぶ。6は星型のため Case E で実 Link へ戻してから呼ぶ。

## 9. BATCH Level 2 の kind B と通常形成の区別

未到着車両を BATCH へ登録すること自体は、正式形成で可能である。候補抽出 `get_order_control_batch_candidates_by_inlink` は `incoming_vehicles` ではなく inlink 上の車両を見る。`earliest_arrival_timestep <= t_trigger` かつ未割当が条件である。trigger 自体は到着済み（`incoming_vehicles`）に限る。

一方、`transfer_batch` は service queue 先頭車両が `incoming_vehicles` に無いとき `head_arrival_wait` とし、新規形成を始めない。したがって Level 2（`form_order_control_batch` → `_resolve_order_control_batch_t_trigger` の level 2）も、その時点では呼ばれない。

そのため、未到着車両を queue 先頭へ手動登録し、`estimate_order_control_batch_t_trigger_level_2_reference` を直接呼ぶ test は、**正式 Level 2 API の内部契約**である。通常の `transfer_batch` からその snapshot で新規形成が起動することの検証ではない。

該当 test 名:

`test_level_2_api_contract_kind_b_excludes_prohibited_u_turn`

（`tests/test_batch_level_2_mimic_u_turn_setting.py`）

原典調査で、次の条件が揃えば通常経路から Level 2 が既存 queue の未到着 kind B を見る余地がある、と整理した。ただしこの統合 test は未作成・未実行である。

- 先頭 unit は到着済み（`head_arrival_wait` が立たない）
- 未到着 X は後続 unit
- `batch_size >= 2` で、trigger inlink の候補数が batch_size 未満なら別 inlink まで登録が進む
- 先行通過による clearance 未充足で、登録直後の serve が先頭を空にせず queue を残す
- 後の時刻に別 inlink の未割当 trigger Y が到着し、形成が Level 2 を呼ぶ
- X の `route_next_link` が現在 inlink 自身なら kind B。outlink を既に持っていれば kind A になる
- 自由流どおりに既に着いているはずの車両を「未到着のまま候補」にするには、遅延した未到着である必要がある

この条件付き構成を、実装済みの統合 test と混同しない。

## 10. test 一覧と検証結果

新規 test ファイルは次の11件である（Git の現状は進捗第5巻 §4）。**1〜10件目**と実装単位10の runner 3本は push 済み **`32fa619`** に含まれる。**11件目**（identity 直接監査）のみ未コミット。

1. ``tests/test_immediate_u_turn_prohibition.py``
2. `tests/test_tvt_mp_candidate_saved_route_u_turn_prohibition.py`
3. `tests/test_tvt_mp_candidate_unbound_route_u_turn_prohibition.py`
4. `tests/test_batch_level_2_fixed_route_u_turn_prohibition.py`
5. `tests/test_batch_level_2_provisional_route_u_turn_prohibition.py`
6. `tests/test_batch_level_2_mimic_u_turn_setting.py`
7. `tests/test_final_transfer_u_turn_defense.py`
8. `tests/test_immediate_u_turn_integration.py`
9. `tests/test_tvt_mp_candidate_u_turn_integration.py`
10. `tests/test_tvt_mp_candidate_formal_route_fallback_u_turn.py`（§17。formal fallback と Uターン）
11. `tests/test_tvt_mp_candidate_local_transfer_identity_audit.py`（§10.5。Candidate 局所 transfer の Link identity 直接監査）

利用者 Terminal で、実装単位1〜9相当の専用・統合 test は **81 passed in 16.86s** である。`git diff --check` は exit code 0 である。

追加ファイル 10 件目だけを実行した結果は **4 passed in 1.36s** である（§17）。11 件目だけを実行した結果は **1 passed in 16.74s**、exit code 0 である（§10.5）。81件合格を**全 production 経路の保証**と扱わない。リポジトリ全 test は未実行である。

### 10.1 実装単位9で確認した方式

`tests/test_immediate_u_turn_integration.py` と Candidate 専用ファイルで、次を小規模 World の正式入口から確認した。

- 標準 UXsim（`World.exec_simulation`）
- signalized UXsim
- FCFS（clearance 既定1、および clearance 0）
- 現行 BATCH（service queue。Level 2 推定そのものはこの統合の必須条件にしていない）
- TVT-MP 実 World
- TVT-MP baseline fork（`run_snapshot_fixed_baseline_fork`）
- TVT-MP Candidate 局所計算（別ファイル。§10.3）
- 禁止設定 False のとき、唯一の outlink が Uターンなら従来どおり使う後方互換

### 10.2 signalized の研究設定と、統合 test が確認した範囲

研究ネットワークの信号設定として記録する値は次である。

- `signal=(59, 0, 59, 0)`
- 東西: `signal_group=0`
- 南北: `signal_group=2`
- offset 式: `((row + column) % 4) * (sum(SIGNAL_SETTING) / 4)`
- その式が作る offset の4種類: `0`、`29.5`、`59`、`88.5`

全交差点 offset=0 は別 trial 条件である。基本設定の4種類と混同しない。

実装単位9の赤信号統合 test が確認したのは、`signal=[59, 0, 59, 0]` と `signal_offset=59.0` の1条件である。赤の間は B で待ち、その後に合法な B→C へ入り、目的地到着で `state=="end"` になる。B→A には入らない。4種類の offset をこの test だけで網羅した、とは記録しない。

### 10.3 TVT-MP Candidate 局所計算の統合 test

ファイル: `tests/test_tvt_mp_candidate_u_turn_integration.py`

関数: `test_tvt_mp_candidate_local_integration_preserves_u_turn_prohibition`

構成:

- 単一十字路。中央 `intersection` のみ `prohibit_immediate_u_turn=True`
- 周辺 north / east / south / west は禁止対象外
- 参加8台、2波。buyer / seller は test が指定しない
- `evaluation_end=50`
- `baseline_horizon=20`
- `tmax=75`（評価終了後も horizon 分の余裕）
- `max_candidate_visit_count=8`
- `deltan=1`、`reaction_time=1`、単車線

入口は `World.exec_simulation` である。評価終了が設定されているとき、production は各 timestep で `run_tvt_mp_driver` を呼ぶ。test は Candidate 形成関数や局所計算関数を直接呼ばず、mock もしない。

確認に使った記録は `build_tvt_mp_research_output` の戻り値である。

- transaction が1件以上あること（選定された Candidate の証拠）
- buyer と seller が visit の role に現れること
- `candidate_passage_timestep is not None` の visit が1件以上あること（局所計算が通過時刻を残した証拠）
- 実 World の旅行ログで、中央 inlink の直後が逆方向 outlink ではないこと
- 合法な `intersection_to_*` 通過があること
- 研究 visit の `predicted_route_next_link_name`（あれば formal / actual も）が、その車の出発方向に対応する即時Uターン outlink ではないこと

**歴史（§10.3 作成時点）。** 局所 World の全 Link 通過先を、局所 Link object 単位で直接監査してはいない、と記載した。**2026-12-16 以降**、同一論点の**小規模直接監査**は §10.5 で実施済みである。本節（driver 統合）の確認範囲は変わらない。研究 visit の予測進路名は、選定取引に載った visit の記録である。

### 10.4 BATCH Level 2 の test が通した経路

`tests/test_batch_level_2_mimic_u_turn_setting.py` には次が含まれる。

- 正式 `_build_mimic_world` による禁止属性 True / False のコピー
- Case E helper による A→B→A 禁止と A→B→C 許可
- 平行 B→A をすべて禁止
- 対応表の欠落は `RuntimeError`
- 固定進路・仮進路フィルタ・最終防御を、正式 mimic bundle 上の production helper で検査
- 合法な固定進路 trigger について `estimate_order_control_batch_t_trigger_level_2_reference` を直接呼び、通過と実 World 不変を確認
- kind B は §9 の API 内部契約 test。通常 `transfer_batch` 到達の統合ではない

実装単位6〜8の手製 World test は、対応表なしの optional 引数のまま維持している。

### 10.5 Candidate 局所 transfer の Link object identity 直接監査

ファイル: `tests/test_tvt_mp_candidate_local_transfer_identity_audit.py`

関数: `test_candidate_local_transfers_keep_link_identity_and_exclude_immediate_u_turn`

**正式 production 入口（test は production 未変更）。**

- `build_tvt_mp_candidate_local_state`
- `initialize_tvt_mp_candidate_local_virtual_calculation_state`
- `run_tvt_mp_candidate_local_virtual_calculation`

局所計算の実際の **binding scan** と **unbound scan** を通す。test 専用の疑似 transfer で結果を作らない。

**観測（test 側 monkeypatch）。** `_transfer_one_vehicle_like_uxsim` を次の **2 モジュール**でそれぞれ wrap する。

1. `order_control_tvt_mp_candidate_binding_transfer._transfer_one_vehicle_like_uxsim`
2. `order_control_tvt_mp_candidate_unbound_fcfs_transfer._transfer_one_vehicle_like_uxsim`

unbound は **import 時に関数参照を保持**するため、binding 側だけの patch では unbound 通過を観測できない。wrap は原本を**同じ引数**で呼び、**正常終了した場合だけ**成功 transfer を記録する。例外時は成功として記録しない。test 終了時に monkeypatch が元の参照を復元する。wrap は車両状態・進路・順位・capacity・clearance を変更しない。

**監査対象。** 対象 Node の実際の **inlink→outlink 物理通過**（`_transfer_one_vehicle_like_uxsim` が完了した移動）。研究 visit の予測進路名ではなく、**transfer 引数の Link object** を直接確認する。

各成功 transfer について、少なくとも次を assert する。

- `inlink.end_node is target_node`
- `outlink.start_node is target_node`
- inlink / outlink が**局所 World** に登録された Link object（`get_link`・Node の `inlinks` / `outlinks` と `is`）
- real World の同名 Link とは **別 object**（`is not`）
- `target_node.prohibit_immediate_u_turn is True`
- `is_immediate_u_turn(inlink, outlink) is False`

小規模十字路では、即時 Uターンとなる逆方向 outlink（例: `center_to_north`）と合法 outlink を併置し、通過は合法側のみである。

**利用者 Terminal:** `py_compile` PASS。**pytest:** **1 passed in 16.74s**、exit code 0。Copilot が test 原典を独立確認済み。

**本 run で観測した成功 transfer（合計 3）。**

- binding: buyer 1 台、seller 1 台
- unbound: 1 台
- 禁止即時 Uターンの**成功** transfer: **0 件**

binding / unbound の wrap 観測件数は、`timestep_results` に含まれる `transferred_binding_visit_keys` 件数・`transferred_vehicle_records` 件数と**一致**する（いずれも成功した `_transfer_one_vehicle_like_uxsim` 1 回につき 1 件）。

**outlink boundary との区別。** outlink boundary での車両除去は、対象 Node の inlink→outlink 通過ではない。監査件数に含めない。同一車両が Node 通過後に boundary で除去され得るため、**車両名の非重複は要求しない**。

**検証範囲の限界（検証済みと書かない）。**

- 小規模十字路の **1 回**の Candidate 局所計算で、**実際に成功した**対象 Node 通過についての監査である。
- **すべての** Candidate 局所計算、交通条件、禁止 Uターン例外経路、3,000 台正式実験全体を保証しない。
- **実装単位11**の標準 3,000台正式監査（新規 output 上の `route_audit_identity` 等）は未実施である。**追記（2026-12-17）:** 2,000台 FCFS・signalized 禁止版では共通監査モジュールによる World／CSV 0件監査まで完了している（§20）。**歴史（同追記時点）:** TVT-MP 2,000台は実行中・未確認と記録した。**追記（最新）:** TVT-MP を含む DUO 600秒／50秒の6ケースすべてで World／CSV 即時Uターン 0 を確認済み（§20.2〜§20.7）。
- §12 に残る「全 inlink・全 outlink・全シナリオ」の直接監査は、本節で**完了したわけではない**。

## 11. 発見した問題と修正履歴

結果だけでなく、原因と修正理由を残す。

### 11.1 Candidate 直接 scan test の累積配列

原因: 直接 scan は simulation loop が現在時刻の `cum_arrival` / `cum_departure` 要素を足す前の状態で helper を呼んでいた。

修正: test 側で現在時刻分の累積要素を用意した。production の累積更新契約は変えていない。

### 11.2 mimic への禁止属性コピー不足

原因: `_build_mimic_world` が中央 Node を作るとき `prohibit_immediate_u_turn` を渡していなかった。

修正: 実 Node の値を mimic Node 生成時にコピーする。これだけでは星型の identity 不一致は残る（次項）。

### 11.3 星型による Node identity 判定の不成立

原因: §7.1。mimic の上流 Node と sink Node は実 World の A と同一 object ではない。

修正前の失敗例: mimic Node の `is_immediate_u_turn` を直接呼び、True を期待する test。星型を維持する限り、その期待は production 契約と合わない。

### 11.4 Case E

原因: 属性コピーでは Uターン関係が復元できない。

修正: §7.2。星型は維持し、判定だけ実 Link へ戻す。正式経路の map 欠落は停止。手製 test は optional 引数で従来判定を残す。

### 11.5 実装単位6の古い段階 test

原因: 実装単位7で kind B の仮進路除外を入れたあと、単位6の test が「kind B は Uターンをそのまま選ぶ」という古い段階の期待を残していた。

修正: その test の期待を、単位7の最新契約（Uターン除外後の合法 outlink）へ更新した。単位6の固定進路契約は維持した。

### 11.6 signalized 赤信号 test の終了条件

原因: B→C へ入った時点で loop を break していた。進入と目的地到着は別であり、`state=="end"` の前に assert していた。

修正: `state=="end"` まで `exec_simulation` を続ける。赤待機、B→A 不使用、B→C 進入の確認は維持した。

### 11.7 baseline fork test の手動状態変更

原因: A→B 進入後に `x`、`link_arrival_time`、`arrival_time`、`arrival_tiebreaker`、`incoming_vehicles` を test が書き換えていた。未到着の current visit は production が最初から arrival を None にする。

修正: 手動変更を削除し、simulation が作った未到着 snapshot のまま `run_snapshot_fixed_baseline_fork` を呼ぶ。horizon は 30 のまま。

### 11.8 Candidate 統合 test のコメント構文

原因: import 直後の説明文が `#` なしで文になっていた。

修正: その2行をコメントにした。交通条件と assert は変えていない。

### 11.9 Candidate 統合 test の Analyzer 初期化

原因: 統合 test の World 構築で Analyzer 初期化が研究 runner と同じ前提を満たさず、実行時に落ちる状態があった。

修正: test の World 構築側で Analyzer を初期化できる形へ合わせた。production の Analyzer 契約は変えていない。局所計算の中身の監査範囲は §10.3 のままである。

## 12. 未検証事項

次は未実施である。検証済みと書かない。実装単位10の runner 作成、§10.5 の小規模直接監査をもって、下記がすべて解消したわけではない。

- **Candidate 局所 World 内の全 Link 通過先の網羅的直接監査**（§10.5 は小規模十字路・1 回の局所計算・成功 transfer 3 件に限る。§10.3 の driver 統合は visit 名と実 World ログまで。**歴史:** 初版から「直接監査は未実施」と記載していた）
- BATCH Level 2 kind B を、通常 `transfer_batch` から Level 2 が起動する snapshot で通す統合 test
- 正式星型 mimic 上への self-loop 構築（既存の同名 Link 二重追加制約）
- `diagnostics` 内の古い Level 2 複製の追従
- リポジトリ全 test
- 正式監査 JSON キー（第5巻 §32.41.16）。**追記（2026-12-17）:** 共通モジュール `research_scripts/audit_immediate_u_turn_common.py` と 2,000台禁止版 runner は、`ImmediateUTurnAuditResult` のフィールド名および `immediate_u_turn_audit.json` / manifest キーを実装・使用している（§20.1）。第5巻 §32.41.16 の「未確定」文言は歴史として残す。3,000台正式比較用の最終キー確定は、実装単位11で別途確認する
- **3,000 台禁止版 runner の simulation 実走行**
- **即時 Uターン 0 件の正式監査**（3,000台禁止版の新規 output）。**追記（2026-12-17）:** FCFS・signalized UXsim の **2,000台禁止版（DUO 600秒）**では World／CSV 監査で内部即時Uターン 0 を確認済み（§20.2・§20.3）。**追記（最新）:** TVT-MP 2,000台禁止版（DUO 600秒）および FCFS／TVT-MP／signalized の **DUO 50秒禁止版**でも内部即時Uターン 0・World／CSV 一致を確認済み（§20.4〜§20.7）。3,000台禁止版の正式監査は未実施
- **実装単位11**の正式監査・再実験・比較（**標準 3,000台**）。2,000台予備検証は §20（6ケース完走済み）。2,000台結果を 3,000台正式比較へ混入させない
- **baseline と Candidate の到着時刻差**を、実際の交通トレースで発生確認した記録（§17 の可能性と混同しない）
- DUO 更新 **50 秒**の最終評価（第5巻 §32.40）。**追記（最新）:** 2,000台禁止版で DUO 600秒対50秒の6ケース比較を実施した（§20.8）。正式採用判断は**未確定**のまま
- Git add、commit、push：本メモ更新では Git を操作していない。**歴史（2026-12-16）:** 当時の未コミットは研究メモ2巻と `tests/test_tvt_mp_candidate_local_transfer_identity_audit.py` の3ファイル、push 済み HEAD は **`32fa619`** と記録した。**Git基準（利用者指定）:** branch `feature/common-seed-rng-foundation`、最新 push 済みコミット **`e8e9059`**（2,000台・DUO 600秒の3方式禁止版 runner、共通監査モジュール、関連 test、前回までの研究メモを含む）。今回追加した **DUO 50秒禁止版 runner 3本**は、Git 保存対象として**未確認**である（§20.1）

第5巻 §32.41.16 に残っていた「設定 API の正式名」「例外文の最終テンプレート」「正式監査 JSON のキー名」のうち、2,000台禁止版では監査 JSON／manifest キーが実装済みである（§20.1）。3,000台正式比較での最終確定と、設定 API・例外文テンプレートの文書確定は、実装単位11でまだ閉じていない。実装単位1〜10（runner まで）は Node コンストラクタ引数 `prohibit_immediate_u_turn` と `RuntimeError` メッセージで動いている。

## 13. 実装単位10・11の再開情報

### 13.1 実装単位10

**歴史（本書 2026-12-14 初版時点）。** 未着手。新規 runner を作り、6×6 grid の内部36 Node に `prohibit_immediate_u_turn=True` を設定する。外部24 OD Node は禁止対象外。既存 runner と既存 output は変更しない。

**2026-12-16 時点の完了記録。** 上記の新規 runner を **3 本**作成した。いずれも**既存正式 runner からの独立コピー**である。production、既存 runner、既存 output は**変更していない**。各 runner の `SCENARIO_NAME` には **`_prohibit_immediate_u_turn`** を付けた。**既存 output directory が存在する場合は停止**する契約を runner に入れた。

| 方式 | runner パス |
|------|-------------|
| FCFS | `research_scripts/run_fcfs_6x6_grid_3000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn.py` |
| TVT-MP | `research_scripts/run_tvt_mp_6x6_grid_3000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn.py` |
| signalized UXsim | `research_scripts/run_signalized_uxsim_6x6_grid_3000_vehicle_common_seed_rng_prohibit_immediate_u_turn.py` |

**Node 設定契約（3 本共通）。**

- **内部36 Node:** `prohibit_immediate_u_turn=True`
- **外部24 OD Node:** `prohibit_immediate_u_turn=False`

**利用者 Terminal で確認済み（3 方式とも）。**

- `py_compile` PASS
- static validation PASS
- 内部36 Node すべて `True`
- 外部24 OD Node すべて `False`
- 複製元 runner との差分を Copilot が独立確認

**signalized UXsim 追加確認。**

- `signal=(59, 0, 59, 0)` を維持
- 東西 `signal_group=0`、南北 `signal_group=2`
- offset 式（`((row + column) % 4) * (sum(SIGNAL_SETTING) / 4)`）を維持

**未実施（実装単位10の完了範囲外）。**

- 3,000 台 **simulation の実行**
- 内部 Node **即時 Uターン 0 件**の正式監査

実装単位10は**新規 runner 作成と軽量検証完了**と記録する。**実走行完了**とは書かない。実走行と比較監査は実装単位11である。

### 13.2 実装単位11（3,000台正式は未完了）

**歴史（本書 2026-12-14／2026-12-16 時点）。** 未着手。新規 scenario と新規 output directory で再実験する。既存の600秒・50秒 output は変更しない。当時「禁止版の新規 output はまだ生成されていない」と記載した。

監査・比較の対象（3,000台正式再実験向け。変更しない）:

- 内部 Node の即時Uターン Vehicle 数 0
- 内部 Node の即時Uターン事象数 0
- `route_audit_identity` 上の内部 Node 逆方向隣接対 0
- 全車完走
- traffic clearance
- FIFO
- transaction
- AWT
- AWWT
- Route-Conditional AWT / AWWT
- actual travel time
- detour
- FCFS 比遅延の p90 / p95 / p99 / 最大
- 120秒超、180秒超
- VOT 上位10%と1%

50秒設定の最終評価（positive / negative / mixed）は第5巻 §32.40 の保留のままである。実装単位11で**標準 3,000台**の新規 scenario の simulation を実行し、**新規 output を生成したうえで**正式監査・比較を行う。既存の600秒・50秒 output と既存非禁止版 output は変更しない。

**追記（2026-12-17）。** 実装単位11の準備として、共通即時Uターン監査モジュールと **2,000台・即時Uターン禁止**の予備検証 runner を作成し、FCFS・signalized UXsim の 2,000台禁止版（DUO 600秒）は**正式出力成功まで完了**した（§20）。**歴史（同追記時点）:** TVT-MP 2,000台禁止版は Mac 標準 Terminal で**実走行中**であり、完了・監査結果は当時**未確認**と記録した（§20.4 の歴史段落）。

**追記（最新）。** TVT-MP 2,000台・DUO 600秒禁止版は完走・監査済みである。さらに FCFS／TVT-MP／signalized の **DUO 50秒禁止版**も完走・監査済みであり、**6ケースすべて終了**した（§20.2〜§20.8）。これらは**短時間の予備検証**であり、**実装単位11の 3,000台正式監査・3方式全体効率比較の完了ではない**。2,000台結果を正式な 3,000台比較へ混入させない。

## 14. 研究標準シナリオと DUO 更新間隔の位置付け

**標準シナリオは 3,000 台**である。2,000 台は、計算時間を短縮して結果をレビューするための**補助シナリオ**である。

TVT-MP の標準**参加率は 80%**、非参加率は **20%** である。

DUO 更新間隔は従来 **600 秒**を基本としていたが、**50 秒**の方が適切かを検討している途中で、即時 Uターンの問題を発見した。**今回の禁止改修は、DUO 更新 50 秒を不採用とするものではない**（第5巻 §32.40 の 50 秒最終評価保留は維持）。即時Uターン禁止の採用は、600秒と50秒の比較・採用判断を閉じない。

**BATCH** も即時 Uターン禁止の対象である。ただし BATCH 本体は今後改修予定であり、**今回の標準 3 方式 runner（FCFS／TVT-MP／signalized UXsim）には含めていない**。

**追記（2026-12-17）。** §20 の 2,000台・即時Uターン禁止は、当初 DUO **既定 600 秒**の予備検証として開始した。**追記（最新）:** 同一禁止条件で DUO **50 秒**版も実施し、600秒／50秒の3方式比較を記録した（§20.5〜§20.8）。600秒と50秒の違いは**実 World の DUO 経路情報更新間隔**である。TVT-MP の baseline／Candidate 局所 World の既存処理は変更していない。2,000台・seed 0 の一条件であり、以前の 3,000台比較（signalized が最も効率的だった記録）を覆す一般結論にはしない。DUO 50秒の正式採用判断は**未確定**である。

## 15. 読み取り専用反証レビュー（実装単位1〜10）

実装単位1〜10について、Cursor の高度モデルで**読み取り専用の反証レビュー**を実施した。

**結論の要約（標準 3 方式）。**

- 禁止 Uターンが物理通過する具体的な **silent bypass** は**発見されなかった**。
- ただし、**全経路の正しさが証明されたわけではない**。

**Copilot による Terminal 原典の限定的独立確認**（レビューで挙がった重要経路の一部）。

- 通常・共有 transfer
- FCFS clearance あり／なし
- BATCH service queue
- Candidate binding transfer
- Candidate 保存済み進路
- Candidate unbound 進路選択

確認した契約:

- 禁止 Uターン判定は**物理状態変更前**にある。
- 禁止検出時に**別 outlink へ勝手に差し替えない**。

**今回実施していない監査（反証レビュー時点の不足。§10.5 で一部補強）。**

- BATCH Level 2 の**全経路**監査
- Candidate 局所 World の**全シナリオ・全通過先**の網羅的直接監査（§10.5 の小規模 transfer identity 監査とは別）

**81 件 test 合格**（§10）は、**全 production 経路の保証**と扱わない。

## 16. baseline と Candidate の到着時刻差（反証結果）

**重要な反証結果**として次を記録する。

同じ snapshot から始まっても、baseline と Candidate では、前方車両の通過時刻、clearance、上流車両の流入、outlink 境界近似などが**異なり得る**。

そのため、**baseline horizon 内に未到着だった車両が、Candidate では同じ horizon 内に到着する可能性**を、production 上**排除できない**。

**撤回.** 以前メモ・議論にあった「baseline で未到着なら Candidate でも到着しない」という結論は**撤回**する。

**未実施.** 実際の交通トレースによる**発生確認**は未実施である。**可能性**と**実証**を混同しない。

## 17. 追加 test（formal route fallback と Uターン、A〜D）

ファイル: `tests/test_tvt_mp_candidate_formal_route_fallback_u_turn.py`

production は変更していない。test は production の `build_tvt_mp_local_binding_rank_sequence`、`initialize_tvt_mp_candidate_*`、`advance_tvt_mp_candidate_local_vehicles_and_register_new_arrivals` などを通す。

| test | 確認内容 |
|------|----------|
| A `test_a_legal_formal_fallback_is_used_on_candidate_new_arrival` | 合法 formal fallback（例: `B_to_C`）が **Candidate 新規到着**で適用される |
| B `test_b_prohibited_formal_fallback_stops_on_candidate_new_arrival` | 禁止 formal fallback（例: `B_to_A`）を新規到着で拒否。別 outlink へ差し替えず、主要状態を復元 |
| C `test_c_baseline_passage_route_is_preferred_over_past_formal_route` | 今回 baseline の物理通過時進路が過去 formal route より優先 |
| D `test_d_baseline_route_choice_is_not_bound_to_past_formal_route` | 通常 `route_next_link_choice` は過去 formal route に拘束されない |

**利用者 Terminal:** **4 passed in 1.36s**。Copilot が test 原典を独立確認済み。

**test の限界（検証済みと書かない）。**

- D は **baseline fork 全体の統合 test ではない**。
- A／B は、実際の baseline と Candidate の**到着時刻差の発生を再現していない**（snapshot 未到着の最小 World）。
- B の復元 assert は、車両位置、`incoming_vehicles`、`route_next_link`、rank ledger などの**主要状態**が対象である。**全状態の完全復元**までは保証しない。

fixture 修正の経緯（A／B が `_require_vehicle_can_be_advanced` で停止した件）は、走行中車両を通常 UXsim と同様 **`VEHICLES_RUNNING` に登録**する必要があったことである。production の整合性検査は削除・回避していない。

## 18. 次の作業（技術メモ）

進捗の作業順は `ORDER_EXCHANGE_PROGRESS_5.md` §7 を参照する。

**歴史（2026-12-16 追記）。** §10.5 の小規模 Candidate 局所 **transfer identity 直接監査 test** は実装済みである（当時未コミット）。禁止版 3,000台 runner 3本、`tests/test_tvt_mp_candidate_formal_route_fallback_u_turn.py`、研究メモ2巻の**前回更新**は push 済み **`32fa619`**（branch `feature/common-seed-rng-foundation`）に含まれる、と記録した。当時の次作業は (1) 上記3ファイルの Git 保存、(2) 実装単位11準備、であった。

**歴史（2026-12-17 時点の次の作業）。** 当時は (1) TVT-MP 2,000台・即時Uターン禁止の実走行完了待ち、(2) 必要なら2,000台3方式の予備比較整理、(3) 実装単位11の3,000台正式監査、(4) Git 保存の利用者判断、と記録した。

**最新の次の作業:**

1. **実装単位11**の標準 **3,000台**禁止版 simulation・正式監査・比較へ進む（§13.2）。既存 runner と既存 600秒・50秒 output は変更しない。
2. DUO 更新 600秒対50秒の**正式採用判断**は未確定のまま保留する（§20.8・§20.9）。2,000台結果だけで採用を断定しない。
3. 必要なら、TVT-MP 取引成立率・候補形成数など追加分析、または複数 seed での安定性確認を検討する。ただし**正式な 3,000台・3方式全体効率比較入力にはしない**。
4. Git 保存は利用者が別途判断する。本メモ更新では Git を操作していない。push 済み基準は **`e8e9059`**。DUO 50秒禁止版 runner 3本の Git 保存対象確認は未了（§20.1）。別件 `research_scripts/route_choice_rng_diagnostic.py` は含めない。

**歴史（本節初版）。** 当時の次作業は、上記 identity 直接監査 test の検討・実装であった。

第5巻 §32.41 の確定設計は変更しない。§12 の「全通過先網羅監査」は、必要なら単位11と独立に拡張する。

## 19. 検索語

即時Uターン、Uターン禁止、`prohibit_immediate_u_turn`、`is_immediate_u_turn`、Node identity、self-loop、平行Link、保存済み進路、仮進路、fail-fast、最終transfer防御、`_require_final_transfer_not_prohibited_immediate_u_turn`、FCFS no-clearance、FCFS clearance、BATCH service queue、Candidate local transfer、BATCH Level 2、星型 mimic、`_mimic_up_`、`_mimic_sink_`、Case E、`mimic_to_real_link`、`real_to_mimic_link`、`_is_prohibited_immediate_u_turn_in_level_2`、kind A、kind B、`head_arrival_wait`、`transfer_batch`、`test_level_2_api_contract_kind_b_excludes_prohibited_u_turn`、signal `(59, 0, 59, 0)`、signal_group 0、signal_group 2、offset 0、29.5、59、88.5、内部36 Node、外部24 OD Node、実装単位9、実装単位10、実装単位11、81 passed、4 passed、1 passed、`RANK_LEDGER_FORMAL_ROUTE`、formal route fallback、`test_tvt_mp_candidate_formal_route_fallback_u_turn`、`_transfer_one_vehicle_like_uxsim`、`test_tvt_mp_candidate_local_transfer_identity_audit`、Link object identity、transfer wrap、monkeypatch、反証レビュー、baseline 未到着、Candidate 到着時刻差、3000台、2000台、_prohibit_immediate_u_turn、`audit_immediate_u_turn_common`、`immediate_u_turn_audit.json`、zero_check_passed、world_csv_counts_agree、vehicle_plan_sha256、予備検証、全test未実施、3,000台実走行未実施、DUO 600秒、DUO 50秒、`duo_update_time`、取引成立数、FIFO、World／CSV監査、Route-Conditional AWT、Route-Conditional AWWT、平均迂回時間、e8e9059

関連語: 折返し、逆方向Link、即時折返し、u-turn、immediate U-turn、星型局所ネットワーク、mimic World、正式推定入口、API内部契約、通常形成到達、binding partition 1、DUO 50秒、600秒、AWT、AWWT、Route-Conditional、迂回時間、signalized UXsim、TVT-MP、FCFS、即時Uターン禁止、2000台

## 20. 2,000台・即時Uターン禁止の予備検証（2026-12-17）

本節は、実装単位11準備として実施した **2,000台・即時Uターン禁止**の予備検証記録である。研究**標準は 3,000台**（§14）。本節の結果を正式な 3,000台・3方式全体効率比較へ混入させない。

**最新状態.** FCFS・TVT-MP・signalized UXsim について、DUO 更新 **600秒**と **50秒**の **6ケース**がすべて完走し、正式監査・出力に成功した（§20.2〜§20.8）。DUO 更新 **600秒**と**50秒**の**正式採用判断は未確定**のままである。即時Uターン禁止の採用は 50秒不採用を意味しない。単一 seed・単一需要条件の結果から、一般的な方式間の優劣を断定しない。

### 20.1 共通監査と関連ファイル

共通監査モジュール: `research_scripts/audit_immediate_u_turn_common.py`

- World の実 Link 通過履歴を監査する
- 保存 CSV（`network_wide_waiting_time_vehicles.csv`）の経路履歴を監査する
- World と CSV の件数・事象一致を比較する
- 禁止シナリオでは内部即時Uターン車両数 0、事象数 0、逆方向隣接 Link 対 0、`zero_check_passed=True` を要求する
- runner 側で `immediate_u_turn_audit.json` を保存し、SHA-256 を manifest へ記録する
- 監査不合格時は正式成功にしない

関連 test（本メモ更新では実行していない）:

- `tests/test_immediate_u_turn_common_audit.py`
- `tests/test_fcfs_2000_immediate_u_turn_audit_output.py`

**2,000台禁止版 runner（DUO 600秒）:**

- FCFS: `research_scripts/run_fcfs_6x6_grid_2000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn.py`
- signalized UXsim: `research_scripts/run_signalized_uxsim_6x6_grid_2000_vehicle_common_seed_rng_prohibit_immediate_u_turn.py`
- TVT-MP: `research_scripts/run_tvt_mp_6x6_grid_2000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn.py`

**2,000台禁止版 runner（DUO 50秒）:**

- FCFS: `research_scripts/run_fcfs_6x6_grid_2000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn_duo_update_50s.py`
- signalized UXsim: `research_scripts/run_signalized_uxsim_6x6_grid_2000_vehicle_common_seed_rng_prohibit_immediate_u_turn_duo_update_50s.py`
- TVT-MP: `research_scripts/run_tvt_mp_6x6_grid_2000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn_duo_update_50s.py`

**共通条件（6ケース）:**

- 6×6 grid、2000台
- TVT-MP: 参加1600台、非参加400台
- traffic seed 0、demand seed 42、VOT seed 1、cohort／nonparticipation seed 3
- departure T=0〜999
- 内部36 Node: `prohibit_immediate_u_turn=True`（即時Uターン禁止）
- 外部24 OD Node: `False`（禁止対象外）
- 既存正式 output と衝突しない独立 `SCENARIO_NAME`
- 出力先が既にある場合は上書きせず停止する

**DUO 更新間隔の違い:**

- **600秒:** 実 World で `duo_update_time` を明示指定しない（既定 600秒）
- **50秒:** 実 World のみ `duo_update_time=50`
- TVT-MP の baseline／Candidate **局所 World の既存処理は変更していない**

**Git基準（利用者指定。本メモ更新では Git 操作なし）:**

- branch: `feature/common-seed-rng-foundation`
- 最新 push 済みコミット: **`e8e9059`**
- 当該コミットに含まれるもの: 2,000台・DUO 600秒の3方式禁止版 runner、共通監査モジュール、関連 test、前回までの研究メモ
- **DUO 50秒禁止版 runner 3本**は、Git 保存対象として**未確認**

### 20.2 FCFS 2000台・即時Uターン禁止・DUO 600秒（検証済み）

条件: clearance=1。上記共通条件。DUO 既定 600秒。

**検証済み事実（利用者 Terminal）:**

- 全2000台完走、交通解消
- World 監査と CSV 監査で内部即時Uターン 0件
- 内部即時Uターン車両数 0、事象数 0、逆方向隣接 Link 対 0
- World・CSV 一致
- 監査 JSON の SHA-256 が manifest と一致
- 正式出力成功

**主要結果:**

| 指標 | 値 |
|------|-----|
| AWT | 134.324秒 |
| AWWT | 130.72002755463814 |
| Route-Conditional AWT | 132.176秒 |
| Route-Conditional AWWT | 128.12617679201603 |
| 平均迂回時間 | 2.148秒 |

**禁止前後比較（同一 2,000台・DUO 600秒条件の禁止前結果との比較）:**

- 禁止前 AWT 139.563秒 → 禁止後 134.324秒
- 禁止前 AWWT 133.9430985887522 → 禁止後 130.72002755463814
- 禁止前の即時Uターン: 118台・249件
- 経路変更 599台
- 旅行時間: 改善 652台、不変 852台、悪化 496台
- 120秒超悪化 49台、180秒超悪化 25台
- 最大悪化 344秒
- 120秒超悪化 49台のうち、禁止前Uターンあり 6台、なし 43台
- 49台全員で**待ち時間増加が主因**
- 49台の平均旅行時間増加 204.408秒
- 平均経路自由流所要時間増加 1.469秒
- 平均待ち時間増加 202.939秒
- 全2000台の経路自由流所要時間変化は平均 −1.896秒
- 経路自由流所要時間の最大増加 48秒、60秒超増加 0台
- 出発 600〜799秒に大幅悪化 25台

**解釈上の注意.** 平均指標は改善したが、一部車両は大幅悪化する。大幅悪化の主因は経路自由流所要時間ではなく待ち時間である。利用者は、追加の原因調査を**現時点で打ち切る**と決定した。

### 20.3 signalized UXsim 2000台・即時Uターン禁止・DUO 600秒（検証済み）

runner: `research_scripts/run_signalized_uxsim_6x6_grid_2000_vehicle_common_seed_rng_prohibit_immediate_u_turn.py`

条件: signal=`(59, 0, 59, 0)`、signal_group 0／2、既存 offset、order control なし、最大 12000秒・全車完走後の早期終了。上記共通の車両・seed・DUO 600秒・禁止設定。

**検証済み事実（利用者 Terminal）:**

- `py_compile` PASS
- static validation PASS
- signal timing validation PASS
- 全車完走、交通解消
- 最終 World.T = 1458
- World・CSV の即時Uターン監査 0件、一致
- 監査 JSON の SHA-256 一致
- 正式出力成功
- FCFS 2000台禁止版と `vehicle_plan_sha256` 一致
- `vehicle_plan_sha256` = `3020411bae1555199a3fc7976329a58689742854b7161dac17f59c1f98702b02`

**主要結果:**

| 指標 | 値 |
|------|-----|
| AWT | 149.472秒 |
| AWWT | 150.83780611603908 |
| Route-Conditional AWT | 144.144秒 |
| Route-Conditional AWWT | 146.00457928911408 |
| 平均迂回時間 | 5.328秒 |

**FCFS 2000台禁止版との比較（同一 seed・車両計画・DUO 600秒）:**

- FCFS AWT 134.324秒、signalized AWT 149.472秒
- FCFS の方が 15.148秒短い
- 以前の **3,000台**比較では signalized の方が FCFS より効率的だった、という記録がある
- **今回は 2,000台・seed 0 の予備検証であり、一般化しない**

本 runner は後日の正式な 3方式全体効率比較入力として扱わない（`later_..._overall_efficiency_comparison_input=False`）。

### 20.4 TVT-MP 2000台・即時Uターン禁止・DUO 600秒

runner: `research_scripts/run_tvt_mp_6x6_grid_2000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn.py`

条件: clearance=1、baseline horizon=30、Candidate Visit 数上限 10。上記共通の車両・seed・DUO 600秒・禁止設定。既存 TVT-MP 取引仕様・経済評価・診断出力は省略しない。完走保証は 3,000台禁止版と同じ `run_until_full_completion` 方式。

**実装（検証済み事実）:**

- 既存 TVT-MP 取引アルゴリズムは変更していない
- World・CSV 即時Uターン正式監査を追加
- 監査 JSON と SHA-256 を manifest へ記録する契約
- 既存出力を保護（上書き拒否）
- 予備検証用の独立 runner
- `py_compile` PASS
- static validation PASS
- 出力先未使用を実行前に確認済み

**歴史（2026-12-17 追記時点の実行状態）:**

- Mac 標準 Terminal で実走行を**開始済み**
- 当時、完走・交通解消・即時Uターン監査・正式出力成功は**未確認**と記録した
- 当時、AWT／AWWT 等の数値は**未確定**とし、推測して記載しないと書いた
- 当時「結果確認後に本節と進捗第5巻へ追記する」と書いた

**追記（最新）・完走・監査結果（検証済み）:**

- 全2000台完走
- traffic clearance 完了
- 最終 World.T: **1271**
- 取引成立: **2112件**
- transaction 監査行: 2112
- Visit 監査行: 5408
- FIFO 違反: **0件**
- 内部即時Uターン: **0件**
- World／CSV 監査: **一致**
- 監査 JSON SHA-256: **一致**
- 正式出力: **成功**

**主要結果（DUO 600秒）:**

| 指標 | 値 |
|------|-----|
| AWT | 113.2935秒 |
| AWWT | 105.50067948918266 |
| Route-Conditional AWT | 110.8695秒 |
| Route-Conditional AWWT | 102.8950185503947 |
| 平均迂回時間 | 2.424秒 |
| 取引成立数 | 2112件 |

### 20.5 FCFS 2000台・即時Uターン禁止・DUO 50秒（検証済み）

runner: `research_scripts/run_fcfs_6x6_grid_2000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn_duo_update_50s.py`

条件: clearance=1。共通の車両・seed・禁止設定。実 World の `duo_update_time=50`。

**検証済み事実:**

- 全2000台完走、交通解消
- 内部即時Uターン: **0件**
- World／CSV 監査: **一致**
- 正式出力: **成功**

**主要結果:**

| 指標 | 値 |
|------|-----|
| AWT | 70.821秒 |
| AWWT | 73.2040444485532 |
| Route-Conditional AWT | 62.373秒 |
| Route-Conditional AWWT | 64.85661036692919 |
| 平均迂回時間 | 8.448秒 |

### 20.6 TVT-MP 2000台・即時Uターン禁止・DUO 50秒（検証済み）

runner: `research_scripts/run_tvt_mp_6x6_grid_2000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn_duo_update_50s.py`

条件: clearance=1、baseline horizon=30、Candidate Visit 数上限 10。共通の車両・seed・禁止設定。実 World の `duo_update_time=50`。baseline／Candidate 局所 World の既存処理は変更していない。

**検証済み事実:**

- 全2000台完走
- traffic clearance 完了
- 最終 World.T: **1193**
- 取引成立: **2513件**
- transaction 監査行: 2513
- Visit 監査行: 6479
- buyer 監査行: 2878
- seller 監査行: 3282
- nonparticipating 監査行: 319
- actual arrival 保存行: 6479
- FIFO 違反: **0件**
- 内部即時Uターン: **0件**
- World／CSV 監査: **一致**
- 監査 JSON SHA-256: **一致**
- 正式出力: **成功**
- 利用者 Terminal による独立監査: **10項目すべて PASS**
- 実行時間: `exec_simulation` **8535.692秒**、script total **8582.003秒**

**主要結果:**

| 指標 | 値 |
|------|-----|
| AWT | 55.4795秒 |
| AWWT | 54.2507586040667 |
| Route-Conditional AWT | 47.0315秒 |
| Route-Conditional AWWT | 45.72033630385337 |
| 平均迂回時間 | 8.448秒 |
| 取引成立数 | 2513件 |

**取引成立数（600秒対50秒）:**

- DUO 600秒: 2112件（§20.4）
- DUO 50秒: 2513件
- 増加: **401件**（約 **19.0%**）
- 取引成立数が増えた事実を記録する
- ただし、取引成立数の増加だけで取引制度の優劣や正常性を**断定しない**
- 候補形成数や成立率との詳細比較は**今回実施していない**

### 20.7 signalized UXsim 2000台・即時Uターン禁止・DUO 50秒（検証済み）

runner: `research_scripts/run_signalized_uxsim_6x6_grid_2000_vehicle_common_seed_rng_prohibit_immediate_u_turn_duo_update_50s.py`

条件: signal=`(59, 0, 59, 0)`、signal_group 0／2、既存 offset 維持。共通の車両・seed・禁止設定。実 World の `duo_update_time=50`。

**検証済み事実:**

- 全2000台完走、交通解消
- 最終 World.T: **1653**
- 内部即時Uターン: **0件**
- World／CSV 監査: **一致**
- 監査 JSON SHA-256: **一致**
- 正式出力: **成功**
- 利用者 Terminal による独立監査: **全項目 PASS**

**主要結果:**

| 指標 | 値 |
|------|-----|
| AWT | 219.9755秒 |
| AWWT | 231.58464512692444 |
| Route-Conditional AWT | 186.6875秒 |
| Route-Conditional AWWT | 194.16797264240944 |
| 平均迂回時間 | 33.288秒 |

### 20.8 6ケース比較（観測結果）

本小節は **2,000台・即時Uターン禁止・seed 0** の観測結果である。正式な 3,000台比較ではない。単一 seed・単一需要条件から一般的な方式間優劣を断定しない。

**AWT（秒）:**

| 方式 | DUO 600秒 | DUO 50秒 |
|------|-----------|----------|
| FCFS | 134.324 | 70.821 |
| TVT-MP | 113.2935 | 55.4795 |
| signalized UXsim | 149.472 | 219.9755 |

**AWWT:**

| 方式 | DUO 600秒 | DUO 50秒 |
|------|-----------|----------|
| FCFS | 130.72002755463814 | 73.2040444485532 |
| TVT-MP | 105.50067948918266 | 54.2507586040667 |
| signalized UXsim | 150.83780611603908 | 231.58464512692444 |

**Route-Conditional AWT（秒）:**

| 方式 | DUO 600秒 | DUO 50秒 |
|------|-----------|----------|
| FCFS | 132.176 | 62.373 |
| TVT-MP | 110.8695 | 47.0315 |
| signalized UXsim | 144.144 | 186.6875 |

**Route-Conditional AWWT:**

| 方式 | DUO 600秒 | DUO 50秒 |
|------|-----------|----------|
| FCFS | 128.12617679201603 | 64.85661036692919 |
| TVT-MP | 102.8950185503947 | 45.72033630385337 |
| signalized UXsim | 146.00457928911408 | 194.16797264240944 |

**平均迂回時間（秒）:**

| 方式 | DUO 600秒 | DUO 50秒 |
|------|-----------|----------|
| FCFS | 2.148 | 8.448 |
| TVT-MP | 2.424 | 8.448 |
| signalized UXsim | 5.328 | 33.288 |

**DUO 600秒 → 50秒の AWT 変化（観測）:**

- FCFS: 約 **47.3% 改善**
- TVT-MP: 約 **51.0% 改善**
- signalized UXsim: 約 **47.2% 悪化**

**その他の観測:**

- 今回の 2,000台・seed 0 では、TVT-MP が DUO 600秒・50秒の**両条件で3方式中最も AWT が短い**
- signalized UXsim では、50秒化に伴って**平均迂回時間が大きく増加**した（5.328秒 → 33.288秒）
- 経路選択の変化や混雑集中が原因であると**確定したようには書かない**（原因は未確定）
- 以前の **3,000台**比較では signalized UXsim が最も効率的だった、という記録がある。今回の 2,000台結果と**区別する**
- TVT-MP 取引成立数は 2112件 → 2513件（+401件、約19.0%）。増加事実は記録するが、成立数だけで制度の優劣・正常性を断定しない（§20.6）

### 20.9 本節の未確定事項

次を**未確定**として維持する。

- DUO 更新 600秒と50秒の**正式採用判断**
- 50秒化による方式間の差の**詳しい原因**（経路選択変化・混雑集中等への断定はしない）
- **3,000台**標準シナリオの禁止版正式再実験（実装単位11）
- 複数 seed での結果の安定性
- BATCH 本体の今後の改修
- TVT-MP 取引成立率・候補形成数等の追加分析
- 今回の 2,000台結果を 3,000台の正式比較結果として扱わないこと（再確認）
- DUO 50秒禁止版 runner 3本の Git 保存対象確認（push 済み基準は `e8e9059`）
