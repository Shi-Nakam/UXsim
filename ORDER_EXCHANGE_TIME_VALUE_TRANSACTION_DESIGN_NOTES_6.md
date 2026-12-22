# TVT-MP 時間価値取引型交差点管理 詳細設計メモ 第6巻

作成日: 2026-12-14

本書は、内部交差点の**即時Uターン禁止**について、詳細設計第5巻 **§32.41** の実装前確定設計に対する**実装単位1〜10の実装記録**と、**読み取り専用反証レビュー・追加検証**の記録である。実装単位10は新規 runner 作成と軽量検証までで、3,000台 simulation の実走行完了とは区別する。

**2026-12-17 追記。** 2,000台・即時Uターン禁止の**予備検証**は本書 **§20** に記録する。当時の追記では、FCFS・TVT-MP・signalized UXsim の **DUO 更新 600秒／50秒**あわせて **6ケース**がすべて完走・監査済みである、と記録した（§20.2〜§20.8）。**§20 は当時の6ケース予備検証の記録として維持する。**

**歴史（2026-12-19 追記時点）。** DUO 600秒／50秒の追加検証、signalized UXsim における循環経路・交通効率悪化の原因調査、および今後の比較方針は本書 **§21** に記録する。当時は **実装単位11**の 3,000台正式監査・再実験を**未完了**と記録した。**§21 は当時の2,000台追加検証と方針の記録として維持する。**

**歴史（2026-12-21 追記時点）。** 3,000台・即時Uターン禁止・DUO 600秒／50秒の **10ケース正式実験**と横断監査は本書 **§22** に記録する。研究**標準は 3,000 台**のままである。2,000台結果を正式な 3,000台比較へ混入させない。10ケースの完走・監査は完了した。当時、実装単位11に当初列挙した遅延分位、120秒／180秒超、VOT 上位層などの追加比較は、本追記では未記録・未確認であると記録した。DUO 50秒の正式標準採用、signalized 参考比較条件、BATCH 本格改修、指数分布投入仕様は未確定・未着手のままである。

**2026-12-23 追記（最新）。** 10ケース横断監査のあとに実施した、3,000台・即時Uターン禁止・DUO 50秒の FCFS／TVT-MP 追加検証は本書 **§23** に記録する。§22 の10ケース横断監査は再実行していない。遅延分位 p90／p95／p99／最大、および 120秒超・180秒超の FCFS 比遅延は、§23 でも未記録・未確認のまま残す。VOT 上位1%・5%・10% と下位10% の FCFS 対 TVT-MP 比較、最大当事者数取引の独立経済計算、正式取引・Visit 整合は §23 である。DUO 50秒の正式標準採用、signalized 参考比較条件、BATCH 本格改修、指数分布投入仕様は未確定・未着手のままである。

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
- DUO 600秒／50秒の追加検証、signalized UXsim の循環経路・効率悪化の原因調査、今後の比較方針（§21）
- 3,000台・即時Uターン禁止の10ケース正式実験、横断監査、研究上の解釈（§22）
- 同10ケースのうち DUO 50秒 FCFS／TVT-MP に対する追加検証（最大当事者数取引、VOT 階層比較、Buyer／Seller 役割選別、取引・Visit 整合。§23）

適用範囲は即時Uターン禁止改修である。TVT-MP の経済評価、支払い、順位台帳、600秒・50秒の既存実験結果そのものは変更しない。

新しいフェーズ名称は置かない。実装単位の番号は第5巻 **§32.41.14** の1〜11をそのまま使う。

## 2. 第5巻との関係

| 文書 | 役割 |
|------|------|
| `ORDER_EXCHANGE_TIME_VALUE_TRANSACTION_DESIGN_NOTES_5.md` **§32.40** | 即時Uターンの発見、600秒／50秒の件数、採用方針。歴史として維持 |
| 同 **§32.41.2〜§32.41.16** | 実装前の確定設計。契約の正本。本文は書き換えない |
| 同 **§32.41.15** | 当時は実装未着手。最新状態ではない |
| 本書 | 実装単位1〜10の実装・修正・検証、反証レビュー、2,000台予備検証（§20）、追加検証と方針（§21）の記録。**追記（2026-12-21）:** 3,000台・即時Uターン禁止の10ケース正式実験は §22。**追記（2026-12-23）:** 同実験の DUO 50秒 FCFS／TVT-MP 追加検証は §23 |
| `ORDER_EXCHANGE_PROGRESS_4.md` **§21.9.42** | 実装着手前の進捗。歴史として維持 |
| `ORDER_EXCHANGE_PROGRESS_5.md` | 実装単位1〜10、追加 test、2,000台予備検証の進捗。**追記（2026-12-21）:** 3,000台10ケースの進捗要約は同書 §12。**追記（2026-12-23）:** 追加検証の進捗要約は同書 §13 |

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

第5巻 §32.41.14 の順序に従う。実装単位10は本書 §13.1・§14。**歴史:** 実装単位11の 3,000台正式再実験は、2026-12-19 時点では未完了と記録した（本書 §13.2）。**追記（2026-12-21）:** 3,000台・即時Uターン禁止の10ケース正式実験と横断監査は §22。2,000台予備検証は §20。追加検証と方針は §21。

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

**表の履歴。** 上記単位10の「未着手」は、本書 **2026-12-14 初版**時点の記録であった。§13.1 に当時の文言を残す。**追記（2026-12-21）:** 単位10の「3,000台 simulation 未実行」および単位11の「未着手」は歴史である。3,000台・即時Uターン禁止の10ケース正式実験と横断監査は §22。単位11に当初列挙した遅延分位・VOT 層別などの追加比較は未記録・未確認のまま残す。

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
- **実装単位11**の標準 3,000台正式監査（新規 output 上の `route_audit_identity` 等）は未実施である。**追記（2026-12-17）:** 2,000台 FCFS・signalized 禁止版では共通監査モジュールによる World／CSV 0件監査まで完了している（§20）。**歴史（同追記時点）:** TVT-MP 2,000台は実行中・未確認と記録した。**歴史（2,000台6ケース完了時点の最新）:** TVT-MP を含む DUO 600秒／50秒の6ケースすべてで World／CSV 即時Uターン 0 を確認済み（§20.2〜§20.7）。**追記（2026-12-21）:** 3,000台禁止版の10ケースでも World／CSV 即時Uターン 0 を確認した（§22.3）。上記「未実施」は当時の記録である。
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
- **実装単位11**の正式監査・再実験・比較（**標準 3,000台**）。2,000台予備検証は §20（6ケース完走済み）。**追記（2026-12-19）:** 追加の 2,000台検証は §21。2,000台結果を 3,000台正式比較へ混入させない
- **baseline と Candidate の到着時刻差**を、実際の交通トレースで発生確認した記録（§17 の可能性と混同しない）
- DUO 更新 **50 秒**の最終評価（第5巻 §32.40）。**歴史（2026-12-17）:** 2,000台禁止版で DUO 600秒対50秒の6ケース比較を実施した（§20.8）。**追記（2026-12-19）:** FCFS・TVT-MP では 2,000台・seed 0 で 50秒化による効率改善を確認し、主要3方式の共通 DUO 更新条件として 50秒を**基本案**とする方針を記録した（§21.9）。正式な標準採用は**未確定**のまま。BATCH の 50秒条件での性能は未確認
- Git add、commit、push：本メモ更新では Git を操作していない。**歴史（2026-12-16）:** 当時の未コミットは研究メモ2巻と `tests/test_tvt_mp_candidate_local_transfer_identity_audit.py` の3ファイル、push 済み HEAD は **`32fa619`** と記録した。**歴史（2026-12-17 の Git 基準）:** push 済みコミット **`e8e9059`**。**歴史（利用者指定・2026-12-19）:** branch `feature/common-seed-rng-foundation`、確認済みの push 済みコミット **`de7aadc`**。2,000台・DUO 50秒禁止版 runner 3本は **`de7aadc`** で保存・push 済み（§21.13）。**追記（独立レビュー反映）:** 本チャットの Terminal 原典で push 成功済みコミット **`a7093d2`**（同上 branch、push 後ローカル HEAD とリモート HEAD 一致）を確認した。**現在の HEAD が `a7093d2` のままであるとは断定しない。** 診断スクリプト、複数 traffic seed runner、信号周期変更 runner、3,000台正式監査 runner 10本、本メモ2巻の §22／進捗 §12 追記などの Git 保存状態は**未確認**である（§21.13・§22.9）。`de7aadc` および `a7093d2` に含まれると推測しない。
- **追記（2026-12-19）:** signalized UXsim の DUO 50秒悪化の原因は未確定（§21.8）。BATCH の本格改修は未着手。指数分布による車両投入の詳細仕様は未固定。signalized UXsim の参考比較条件は最終確定ではない（§21.10・§21.12）
- **追記（2026-12-21）:** 3,000台禁止版の10ケース正式実験と横断監査は実施済み（§22）。上記の「3,000 台禁止版 runner の simulation 実走行」「即時 Uターン 0 件の正式監査（3,000台禁止版の新規 output）」「実装単位11の正式監査・再実験・比較」のうち、当時未実施と書いた文言は**歴史**である。実装単位11に当初列挙した遅延分位・VOT 層別などの追加比較は、§22 では未記録・未確認のまま残す。DUO 50秒の正式標準採用、signalized 参考比較条件、BATCH 本格改修、指数分布投入仕様は引き続き未確定・未着手である
- **追記（2026-12-23）:** VOT 上位1%・5%・10% および下位10% の FCFS 対 TVT-MP 比較は §23。遅延分位 p90／p95／p99／最大、120秒超・180秒超は引き続き未記録・未確認である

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

**追記（2026-12-21）。** 上記「未実施」は実装単位10の完了範囲外という当時の記録である。3,000台 simulation と内部即時Uターン 0 件の正式監査は、実装単位11の10ケースとして実施済みである（§22）。本小節の単位10記録は削除しない。

### 13.2 実装単位11（歴史: 3,000台正式は未完了。最新は §22）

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

**歴史（2026-12-17 追記時点の最新）。** TVT-MP 2,000台・DUO 600秒禁止版は完走・監査済みである。さらに FCFS／TVT-MP／signalized の **DUO 50秒禁止版**も完走・監査済みであり、**6ケースすべて終了**した（§20.2〜§20.8）。これらは**短時間の予備検証**であり、**実装単位11の 3,000台正式監査・3方式全体効率比較の完了ではない**。2,000台結果を正式な 3,000台比較へ混入させない。

**追記（2026-12-19）。** 6ケースのあとに、signalized UXsim の複数 traffic seed、信号周期短縮、循環経路、専用診断 trial を実施した（§21）。これらも 2,000台の予備検証であり、実装単位11の完了ではない。従来メモにあった「signalized UXsim を含む3方式の全体効率比較」は、当時の比較対象の記録である。最新の比較方針では、主要比較は FCFS・BATCH・TVT-MP とし、signalized UXsim は異なる DUO 更新条件を明示した参考比較とする（§21.9・§21.10）。

**追記（2026-12-21）。** 本小節の「3,000台正式は未完了」「3,000台標準シナリオの即時Uターン禁止版正式実験は未実行」は、2026-12-19 までの歴史である。3,000台・即時Uターン禁止・DUO 600秒／50秒の10ケース正式実験と横断監査の最新記録は **§22** である。実装単位11に当初列挙した FCFS 比遅延の p90／p95／p99／最大、120秒超・180秒超、VOT 上位10%と1% は、§22 では未記録・未確認である。既存の600秒・50秒 output と既存非禁止版 output は変更していない。

**追記（2026-12-23）。** VOT 上位10%と1% の FCFS 対 TVT-MP 比較（DUO 50秒、あわせて上位5%と下位10%）は **§23**。FCFS 比遅延の p90／p95／p99／最大、120秒超・180秒超は、§23 でも未記録・未確認である。

## 14. 研究標準シナリオと DUO 更新間隔の位置付け

**標準シナリオは 3,000 台**である。2,000 台は、計算時間を短縮して結果をレビューするための**補助シナリオ**である。

TVT-MP の標準**参加率は 80%**、非参加率は **20%** である。

DUO 更新間隔は従来 **600 秒**を基本としていたが、**50 秒**の方が適切かを検討している途中で、即時 Uターンの問題を発見した。**今回の禁止改修は、DUO 更新 50 秒を不採用とするものではない**（第5巻 §32.40 の 50 秒最終評価保留は維持）。即時Uターン禁止の採用は、600秒と50秒の比較・採用判断を閉じない。

**BATCH** も即時 Uターン禁止の対象である。ただし BATCH 本体は今後改修予定であり、**今回の標準 3 方式 runner（FCFS／TVT-MP／signalized UXsim）には含めていない**。

**追記（2026-12-17）。** §20 の 2,000台・即時Uターン禁止は、当初 DUO **既定 600 秒**の予備検証として開始した。**歴史（同日の追記時点）:** 同一禁止条件で DUO **50 秒**版も実施し、600秒／50秒の3方式比較を記録した（§20.5〜§20.8）。600秒と50秒の違いは**実 World の DUO 経路情報更新間隔**である。TVT-MP の baseline／Candidate 局所 World の既存処理は変更していない。2,000台・seed 0 の一条件であり、以前の 3,000台比較（signalized が最も効率的だった記録）を覆す一般結論にはしない。

**追記（2026-12-19）。** 主要比較対象は FCFS・BATCH・TVT-MP とし、この3方式の共通 DUO 更新条件として **50秒を基本案**とする。DUO 50秒の**正式な標準採用は未確定**である。BATCH の 50秒条件での性能は未確認である。signalized UXsim の参考比較では、暫定的に DUO **600秒**と信号 **(29, 0, 29, 0)** を基本候補とする（§21.9・§21.10）。この暫定条件は最終確定ではない。

**追記（2026-12-21）。** 3,000台・即時Uターン禁止では、FCFS、TVT-MP、signalized UXsim の3信号設定の全5組で、DUO 50秒化により AWT が改善した（§22.5）。これは観測事実である。2,000台では signalized の3信号設定すべてで DUO 50秒化により AWT が悪化した（§21.3）。この逆転も観測事実である。DUO 50秒の正式標準採用は、この 3,000台単一 seed の結果だけからは確定しない。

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

**歴史（2026-12-17 時点の次の作業として、直前まで「最新」と記載していたもの）。** 当時は (1) 実装単位11の標準 3,000台禁止版、(2) DUO 600秒対50秒の正式採用判断の保留、(3) 必要なら取引分析または複数 seed 確認、(4) Git 保存の利用者判断、と記録した。push 済み基準は当時 **`e8e9059`** であった。

**歴史（2026-12-19 時点の次の作業として、直前まで「最新」と記載していたもの）。** 当時は signalized 原因調査の一区切り、主要比較 FCFS・BATCH・TVT-MP、指数分布投入予定、3,000台正式実験未実行、DUO 50秒基本案、signalized 参考比較、Git 利用者判断、と記録した。

**歴史（2026-12-21 時点の次の作業として、直前まで「最新」と記載していたもの）。** 当時は 10ケース横断監査完了、遅延分位・VOT 層別は未記録・未確認、BATCH 本格改修未着手、と記録した。

**最新の次の作業（2026-12-23）:**

1. signalized UXsim の DUO 50秒悪化について、今回の原因調査は**一区切り**とする。追加診断を直近の必須作業にしない（§21.8）。
2. 今後の主要比較は **FCFS・BATCH・TVT-MP** とする。今回の個別取引・VOT 階層別分析は一区切りとし、今後は BATCH 改修・比較研究へ進む（§23.10）。BATCH の本格改修は**未着手**である（§21.9・§21.11）。
3. 車両投入時刻を指数分布に基づく方式へ変更する予定である。詳細仕様は、既存の確定設計を確認するまで固定しない（§21.12）。
4. **3,000台**・即時Uターン禁止の10ケース正式実験と横断監査は完了した（§22）。2,000台結果を正式比較へ混入させない。**追記（2026-12-23）:** DUO 50秒の FCFS／TVT-MP 追加検証は §23。実装単位11に当初列挙した遅延分位 p90／p95／p99／最大、120秒超・180秒超は未記録・未確認のままである。
5. DUO 50秒は主要3方式の共通更新条件の**基本案**であり、正式な標準採用は未確定である。3,000台で全5組の AWT が改善した観測は、採用判断の材料にはなるが、採用確定ではない。BATCH の 50秒性能は未確認である。
6. signalized UXsim は廃止せず、参考比較として維持する。2,000台時点の暫定候補は DUO 600秒・信号 (29, 0, 29, 0) であった（§21.10）。3,000台では同じ信号の DUO 50秒 AWT がさらに短く、参考比較条件の最終確定は未了である。
7. Git 保存は利用者が別途判断する。本メモ更新では Git を操作していない。**歴史:** 2026-12-19 時点の確認済み push 済みコミットは **`de7aadc`** であった。**追記（独立レビュー反映）:** 本チャットの Terminal 原典で push 成功済みコミット **`a7093d2`**（branch `feature/common-seed-rng-foundation`、push 後ローカル HEAD とリモート HEAD 一致）を確認した。**現在の HEAD が `a7093d2` のままであるとは断定しない。** 3,000台正式監査 runner 10本、診断スクリプト、複数 traffic seed runner、信号周期変更 runner、本メモ2巻の追記などの Git 保存状態は未確認。別件 `research_scripts/route_choice_rng_diagnostic.py` は含めない。
8. BATCH の本格改修は未着手。指数分布投入の詳細仕様は未確定。単一 traffic seed・従来の車両投入条件から一般化しない。T=919 取引の Seller 通過順位入れ替わりと veh_2315:2 の予測外1秒遅延は未解明である（§23.7）。

**歴史（本節初版）。** 当時の次作業は、上記 identity 直接監査 test の検討・実装であった。

第5巻 §32.41 の確定設計は変更しない。§12 の「全通過先網羅監査」は、必要なら単位11と独立に拡張する。

## 19. 検索語

即時Uターン、Uターン禁止、`prohibit_immediate_u_turn`、`is_immediate_u_turn`、Node identity、self-loop、平行Link、保存済み進路、仮進路、fail-fast、最終transfer防御、`_require_final_transfer_not_prohibited_immediate_u_turn`、FCFS no-clearance、FCFS clearance、BATCH service queue、Candidate local transfer、BATCH Level 2、星型 mimic、`_mimic_up_`、`_mimic_sink_`、Case E、`mimic_to_real_link`、`real_to_mimic_link`、`_is_prohibited_immediate_u_turn_in_level_2`、kind A、kind B、`head_arrival_wait`、`transfer_batch`、`test_level_2_api_contract_kind_b_excludes_prohibited_u_turn`、signal `(59, 0, 59, 0)`、signal_group 0、signal_group 2、offset 0、29.5、59、88.5、内部36 Node、外部24 OD Node、実装単位9、実装単位10、実装単位11、81 passed、4 passed、1 passed、`RANK_LEDGER_FORMAL_ROUTE`、formal route fallback、`test_tvt_mp_candidate_formal_route_fallback_u_turn`、`_transfer_one_vehicle_like_uxsim`、`test_tvt_mp_candidate_local_transfer_identity_audit`、Link object identity、transfer wrap、monkeypatch、反証レビュー、baseline 未到着、Candidate 到着時刻差、3000台、2000台、_prohibit_immediate_u_turn、`audit_immediate_u_turn_common`、`immediate_u_turn_audit.json`、zero_check_passed、world_csv_counts_agree、vehicle_plan_sha256、予備検証、全test未実施、3,000台実走行未実施、DUO 600秒、DUO 50秒、`duo_update_time`、取引成立数、FIFO、World／CSV監査、Route-Conditional AWT、Route-Conditional AWWT、平均迂回時間、e8e9059

関連語: 折返し、逆方向Link、即時折返し、u-turn、immediate U-turn、星型局所ネットワーク、mimic World、正式推定入口、API内部契約、通常形成到達、binding partition 1、DUO 50秒、600秒、AWT、AWWT、Route-Conditional、迂回時間、signalized UXsim、TVT-MP、FCFS、即時Uターン禁止、2000台

**追記（2026-12-19）の検索語:** 循環経路、内部交差点再訪、g_3_4、g_3_3、g_4_1、g_5_5、診断trial、`diagnose_signalized_duo_update_link_cost_and_route_preference`、PARITY CHECK、link_state_timeseries、duo_update_link_cost、duo_update_route_preference、traveltime_instant、自由流の約100倍、選択確率変化、信号 (44, 0, 44, 0)、信号 (29, 0, 29, 0)、実効現示、traffic seed 1〜4、BATCH、指数分布投入、参考比較、de7aadc

**追記（2026-12-21）の検索語:** 3,000台10ケース、正式監査、横断監査、78ファイル、SHA-256再計算、DUO 50秒化による AWT 改善、2,000台 signalized 悪化との逆転、即時Uターン禁止前後、AWT 544.1856666666666、AWT 453.51166666666666、AWT 353.78833333333336、取引4049、取引5886、Visit監査11145、Visit監査17155、Candidate通過未観測0、formal_audit、duo_update_50s_formal_audit

**追記（2026-12-23）の検索語:** 最大当事者数取引、T=919、g_1_5、veh_1582:7、veh_2263:3、veh_2315:2、BUYER ECONOMIC CALCULATION、SELLER ECONOMIC CALCULATION、VOT上位1%、VOT上位5%、VOT上位10%、VOT下位10%、同一車両改善幅の中央値、veh_1503、veh_1408、Buyer優勢、Seller優勢、tvt_mp_transactions.csv、tvt_mp_visits.csv、FORMAL TRANSACTION-VISIT CONSISTENCY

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

**Git基準（§20.1 追記時点の記録。当時の状態であり、現在の Git 状態の全文ではない）:**

- branch: `feature/common-seed-rng-foundation`
- 当時の最新 push 済みコミット: **`e8e9059`**
- 当該コミットに含まれるもの: 2,000台・DUO 600秒の3方式禁止版 runner、共通監査モジュール、関連 test、前回までの研究メモ
- **歴史（§20.1 追記時点）:** **DUO 50秒禁止版 runner 3本**は、Git 保存対象として**未確認**と記録した。**現在の未保存を意味しない。** 後日、3本は **`de7aadc`** で保存・push 済みである（§21.13）。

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
- **追記（2026-12-21）:** 本小節の「3,000台標準シナリオの禁止版正式再実験」は §20 時点の未確定事項である。10ケース正式実験と横断監査の最新記録は **§22**。§20.9 の歴史リストは削除しない。
- 複数 seed での結果の安定性
- BATCH 本体の今後の改修
- TVT-MP 取引成立率・候補形成数等の追加分析
- 今回の 2,000台結果を 3,000台の正式比較結果として扱わないこと（再確認）
- **歴史（§20.9 時点）:** DUO 50秒禁止版 runner 3本の Git 保存対象確認（push 済み基準は `e8e9059`）。**追記（2026-12-19）:** 3本は **`de7aadc`** で保存・push 済みである（§21.13）。上記は当時の未確定項目であり、現在の未保存を意味しない。

**追記（2026-12-19）。** 本小節は §20 時点の未確定事項である。その後の追加検証、原因調査、比較方針の変更、および現在も未完了の事項は **§21** を参照する。§20.9 の歴史的な未確定リストは削除しない。

**追記（2026-12-21）。** 3,000台禁止版の10ケース正式実験は **§22**。§20.9 の「3,000台標準シナリオの禁止版正式再実験」は歴史である。

## 21. DUO 600秒／50秒の追加検証、signalized UXsim の原因調査、今後の比較方針（2026-12-19）

本節は、§20 の6ケース予備検証のあとに実施した追加検証と、利用者と Copilot が合意した今後の比較方針の記録である。**§20 は当時の6ケース記録として維持する。** 研究**標準は 3,000台**である。本節の 2,000台結果は予備検証であり、正式な 3,000台比較ではない。

進捗要約は `ORDER_EXCHANGE_PROGRESS_5.md` **§11** である。

### 21.0 記録の区別

本節では、次の5種類を区別する。

1. **実験で検証済みの事実。** 保存済みの正式 output、診断 CSV、一致検証結果から確認した観測。
2. **UXsim 原典から確認した実装上の事実。** `uxsim/uxsim.py` の処理。
3. **原因についての有力な仮説。** 観測と整合するが、原因としては未確定。
4. **利用者と Copilot が合意した研究の方向性。** 今後の比較対象と、signalized UXsim の位置付け。
5. **今後の実験結果によって変更し得る暫定条件。** DUO 50秒の基本案、signalized の参考比較条件など。

原因仮説を、検証済み事実として書かない。単一の需要条件や 2,000台結果から、一般的な方式間優劣を断定しない。

### 21.1 DUO 更新 600秒／50秒の基本検証

**位置付け:** 実験で検証済みの事実。条件は §20.1 と同じ 2,000台予備検証である。

共通条件:

- 6×6 grid
- 2,000台
- traffic seed 0
- demand seed 42
- VOT seed 1
- cohort／nonparticipation seed 3
- departure T=0〜999
- 内部36 Node で即時Uターン禁止
- 外部24 OD Node は即時Uターン禁止の対象外

**待ち時間指標の定義（§20.8 と同じ評価系。いずれも保存済み集計値）。**

- **AWT:** OD 最短自由流所要時間を基準とした待ち時間
- **Route-Conditional AWT:** 実際に選択された経路の自由流所要時間を基準とした待ち時間
- **平均迂回時間:** 実際の経路の自由流所要時間と OD 最短自由流所要時間との差

両者の関係は次のとおりである。

**AWT = Route-Conditional AWT + 平均迂回時間**

上式は、§20.8 の各方式・各 DUO 条件の保存値で成り立つ。例として FCFS・DUO 600秒では 134.324 = 132.176 + 2.148、DUO 50秒では 70.821 = 62.373 + 8.448 である。

**DUO 600秒 → 50秒の実測値（秒）。** 数値は §20.8 から変更しない。

| 方式 | 指標 | DUO 600秒 | DUO 50秒 |
|------|------|-----------|----------|
| FCFS | Route-Conditional AWT | 132.176 | 62.373 |
| FCFS | 平均迂回時間 | 2.148 | 8.448 |
| FCFS | AWT | 134.324 | 70.821 |
| TVT-MP | Route-Conditional AWT | 110.8695 | 47.0315 |
| TVT-MP | 平均迂回時間 | 2.424 | 8.448 |
| TVT-MP | AWT | 113.2935 | 55.4795 |
| signalized UXsim | Route-Conditional AWT | 144.144 | 186.6875 |
| signalized UXsim | 平均迂回時間 | 5.328 | 33.288 |
| signalized UXsim | AWT | 149.472 | 219.9755 |

DUO 50秒化による **AWT** の変化:

- FCFS: 約 **47.3% 改善**（134.324 → 70.821）
- TVT-MP: 約 **51.0% 改善**（113.2935 → 55.4795）
- signalized UXsim: 約 **47.2% 悪化**（149.472 → 219.9755）

3方式とも、**平均迂回時間**は増加した（FCFS 2.148 → 8.448、TVT-MP 2.424 → 8.448、signalized 5.328 → 33.288）。

**600秒 → 50秒で AWT がどう変わったか（上式に沿った整理）。**

- **FCFS:** Route-Conditional AWT は 132.176秒 → 62.373秒と **減少**した。平均迂回時間は 2.148秒 → 8.448秒と増加したが、その増加分を上回って Route-Conditional AWT が下がったため、AWT は改善した。
- **TVT-MP:** Route-Conditional AWT は 110.8695秒 → 47.0315秒と **減少**した。平均迂回時間は 2.424秒 → 8.448秒と増加したが、その増加分を上回って Route-Conditional AWT が下がったため、AWT は改善した。
- **signalized UXsim:** Route-Conditional AWT は 144.144秒 → 186.6875秒と **増加**した。平均迂回時間も 5.328秒 → 33.288秒と増加した。したがって AWT も悪化した。

この 2,000台・seed 0 では、TVT-MP が DUO 600秒・50秒の両条件で、§20 の3方式中もっとも AWT が短い。この観測を、3,000台や他の需要条件へ一般化しない。

### 21.2 signalized UXsim の複数 traffic seed 検証

**位置付け:** 実験で検証済みの事実。信号は `(59, 0, 59, 0)`。traffic seed 0〜4 で、DUO 600秒と 50秒を比較した。AWT は各正式 `run_summary.txt` の保存値である。

| seed | DUO 600秒 AWT | DUO 50秒 AWT |
|------|---------------|--------------|
| 0 | 149.472 | 219.9755 |
| 1 | 146.7075 | 200.8975 |
| 2 | 149.5285 | 214.0835 |
| 3 | 152.255 | 214.3375 |
| 4 | 159.0595 | 200.804 |

5 seed すべてで、DUO 50秒化による AWT 悪化が発生した。

5 seed 平均:

- DUO 600秒: 約 **151.405秒**
- DUO 50秒: 約 **210.020秒**
- 平均悪化: 約 **58.6秒**、約 **38.7%**

ただし、5 seed すべてで **demand seed 42** を共有している。異なる需要条件への一般化はできない。

### 21.3 信号周期短縮実験

**位置付け:** 実験で検証済みの事実。traffic seed 0。AWT は各正式 `run_summary.txt` の保存値である。

| 信号設定 | DUO 600秒 AWT | DUO 50秒 AWT |
|----------|---------------|--------------|
| (59, 0, 59, 0) | 149.472 | 219.9755 |
| (44, 0, 44, 0) | 110.8715 | 151.4385 |
| (29, 0, 29, 0) | 91.4275 | 125.3035 |

実効現示時間（API 設定そのものではない。正の設定は実効時間が 1 timestep 長く、0 の現示は 1 timestep 続く）:

- (59, 0, 59, 0): **60, 1, 60, 1**
- (44, 0, 44, 0): **45, 1, 45, 1**
- (29, 0, 29, 0): **30, 1, 30, 1**

信号周期の短縮によって、600秒版・50秒版とも AWT が改善した。

しかし、実効青時間 30秒でも、50秒化による悪化は残った。

したがって、青時間が DUO 更新 50秒を超えることは、悪化の**必要条件ではない**。

(29, 0, 29, 0) は、今回検証した3設定の中で最良だった。信号制御全体の最適設定と証明されたわけではない。

### 21.4 循環経路の比較

**位置付け:** 実験で検証済みの事実。即時Uターン禁止のあとでも、複数 Link を経由して同じ内部交差点へ再訪することは可能である。即時Uターン禁止は、2本以上の Link による循環を禁止しない。

内部交差点再訪は、正式 CSV の `route_audit_identity` から、内部36 Node への再訪を集計した。外部 OD Node を含む全60 Node 再訪の集計ではない。

| 方式 | DUO 600秒 | DUO 50秒 |
|------|-----------|----------|
| FCFS | 0台／0回 | 17台／44回 |
| TVT-MP | 0台／0回 | 9台／13回 |
| signalized UXsim | 11台／22回 | 343台／1040回 |

signalized UXsim の 50秒版では、再訪車両 343台が、600秒版に対する総旅行時間増加の **58.54%** を占めた。

再訪あり 343台（600秒版との車両別差の平均）:

- 平均旅行時間増加: **240.653秒**
- 平均経路自由流所要時間増加: **96.980秒**
- 平均 Route-Conditional 待ち時間増加: **143.673秒**

ここでいう待ち時間増加 143.673秒は、旅行時間増加から経路自由流所要時間増加を引いた Route-Conditional 待ち時間の差である。OD 基準待ち時間の増加は、旅行時間増加と同じ 240.653秒である。OD 最短自由流時間はこの比較で変わらないためである。

再訪なし 1657台:

- 平均旅行時間増加: **35.282秒**
- 平均経路自由流所要時間増加: **13.673秒**
- 平均 Route-Conditional 待ち時間増加: **21.610秒**

再訪なし 1657台のうち、旅行時間が悪化した車両は 1083台、改善した車両は 532台、同じ車両は 42台であった。循環しなかった車両でも、旅行時間の悪化は発生している。

循環経路の増加は重要な観測事実である。ただし、循環がすべての効率悪化を引き起こしたと断定しない。

### 21.5 UXsim 原典から確認した DUO 更新の仕組み

**位置付け:** UXsim 原典から確認した実装上の事実。原典は `uxsim/uxsim.py`。

- DUO の既定更新間隔は **600秒**（`World.__init__`、`duo_update_time=600`）。
- `duo_update_weight=0.5`
- `duo_noise=0.01`
- `route_choice_principle` の既定は `homogeneous_DUO`
- `route_choice_update_gradual=False`
- Link の瞬間旅行時間は、基本的に **5 timestep ごと**に更新する（`instantaneous_TT_timestep_interval=5`）。今回の 50秒・600秒はどちらも 5 の倍数なので、DUO 更新 timestep では直前に保持した値ではなく、その timestep で計算し直した瞬間旅行時間が使われる。
- DUO 更新では、その時点の Link 瞬間旅行時間 `traveltime_instant[-1]` を最短経路探索へ使う。実際の経験旅行時間 `traveltime_actual` は経路探索の費用ではない。
- 車両がいない Link、および平均速度が正の Link の扱いは `Link.set_traveltime_instant` と `Link.speed` による。車両がいないときは自由流速度を使う。車両がいるときは平均速度から瞬間旅行時間を推定する。
- 平均速度が 0 の場合、`length / (u/100)` となり、自由流所要時間の **100倍**に相当する費用が適用され得る。
- DUO 600秒は、600秒間の平均旅行時間を使う方式ではない。
- DUO 50秒は、瞬間旅行時間をより頻繁に経路探索へ反映する方式である。
- 非 gradual の正式 runner では、`T % DELTAT_ROUTE == 0` のときだけ `route_search_all`、`homogeneous_DUO_update`、生存車両の `route_pref_update` をこの順で実行する。
- 経路選択は確率的である。全車両が必ず同じ経路を選ぶわけではない。候補が1本のときはその Link を選ぶ。
- 実際の車両の経験旅行時間と、DUO が使う瞬間旅行時間を混同しない。

1 timestep の処理順序も原典で確認した。

1. `Link.update` が、前 timestep の車両速度から `traveltime_instant` を確定する。
2. `Node.update` が `signal_control` で信号現示を進める。
3. `Node.transfer` と車両更新が走る。
4. DUO 更新 timestep では、そのあとで経路探索と選好更新が走る。

したがって、DUO が読む費用に対応する信号現示は、その timestep の `signal_control` より前の現示である。DUO 更新呼び出し時点の現示と同一とは限らない。

`homogeneous_DUO_update` は、目的地の選好行の合計が 0 のとき更新重みを 1 にし、それ以外は `DUO_UPDATE_WEIGHT`（0.5）を使う。`RouteChoice` 生成時の `route_pref` は 0 で初期化される。

**T=0 の初期更新:** 計算開始前の初期状態と、T=0 で実行される更新処理を区別する。診断 CSV では、T=0 の更新前選好は 0 であり、合法候補が複数ある行の更新前選択確率は等確率として記録されている。これは保存 CSV の観測である。T=0 以外の初回更新重みや、初期選好のすべての細部について、本節で追加確認していない事項は断定しない。

### 21.6 専用診断 trial と非干渉検証

**位置付け:** 実験で検証済みの事実。診断スクリプトは `research_scripts/diagnose_signalized_duo_update_link_cost_and_route_preference.py`。

対象 Node:

- `g_3_4`
- `g_3_3`
- `g_4_1`
- `g_5_5`

`g_5_5` は格子端にあり、境界コネクタも進入 Link に含まれる。厳密な対照群ではない。

診断 CSV:

- `link_state_timeseries.csv`
- `duo_update_link_cost.csv`
- `duo_update_route_preference.csv`

一致検証付きの診断出力:

- DUO 600秒: `research_outputs/diagnostic/..._diagnose_link_cost_route_preference_parity_duo_600s/`
- DUO 50秒: `research_outputs/diagnostic/..._diagnose_link_cost_route_preference_parity_duo_50s/`

先行して実行した DUO 600秒診断ディレクトリ `..._diagnose_link_cost_route_preference_duo_600s/` は、一致検証前の診断出力である。本節の費用・選好集計は、一致検証付きの parity 出力を正本とする。先行 600秒診断の費用観測数・約100倍件数・選択確率変化件数は、parity 600秒と一致した。

診断なしの正式 runner との一致検証:

- 比較対象は、正式 output の `network_wide_waiting_time_vehicles.csv`
- 診断 World の Vehicle 履歴から、Vehicle 名、出発時刻、到着時刻、実旅行時間、通過 Link 順を取得して比較した
- 正式 runner の値を診断履歴へコピーしてはいない

| 条件 | 評価車両数 | 経路一致 | 出発時刻一致 | 到着時刻一致 | 実旅行時間一致 | 不一致車両 | 結果 |
|------|------------|----------|--------------|--------------|----------------|------------|------|
| DUO 600秒 | 2000 | 2000 | 2000 | 2000 | 2000 | 0 | PARITY CHECK: PASS |
| DUO 50秒 | 2000 | 2000 | 2000 | 2000 | 2000 | 0 | PARITY CHECK: PASS |

今回比較した車両別交通結果について、診断による変化は検出されなかった。

ただし、あらゆる内部状態について非干渉が数学的に証明されたとは記載しない。

### 21.7 DUO 更新時の道路費用と経路選好

**位置付け:** 実験で検証済みの事実。対象は §21.6 の4 Node への進入 Link 16本。条件は signalized UXsim、2,000台、traffic seed 0、信号 `(59, 0, 59, 0)`。

対象 Link の DUO 更新時観測:

| 指標 | DUO 600秒 | DUO 50秒 |
|------|-----------|----------|
| Link 費用観測数 | 48 | 544 |
| 自由流時間の約100倍 | 4 | 54 |
| 10倍以上 | 4 | 65 |
| 選択確率変化 0.25以上 | 1433 | 10137 |
| 選択確率変化 0.50以上 | 603 | 2619 |

観測数の内訳:

- 進入 Link は 16本。DUO 600秒の更新 timestep は 0、600、1200 の **3回**。16×3=48。
- DUO 50秒の更新 timestep は 0 から 1650 まで 50刻みの **34回**。16×34=544。
- 「約100倍」は、ノイズ適用前の `instant_cost_ratio_to_free_flow` が **99以上**の観測である。600秒は 4件すべてが比率 99.999... であった。50秒の 54件のうち 53件は比率 99.999... であり、1件は T=700 の `right_5_to_g_5_5` で比率が約 `5.86×10^14` であった。この1件は平均速度が厳密な 0 ではなく、`mean_vehicle_speed_is_zero=no` である。100倍ちょうどを必要条件にした件数ではない。
- 600秒では、10倍以上の 4件は約100倍の 4件と同じである。50秒では、10倍以上 65件のうち約100倍側が 54件である。
- 選択確率変化の件数は、`duo_update_route_preference.csv` の行単位である。1行は、更新 timestep、対象 Node、目的地、進入 Link、合法 outlink の組である。更新前後の選択確率の絶対差で数えた。
- この件数には T=0 の初期更新が含まれる。T=0 を除くと、0.25以上は 600秒 569件、50秒 9273件、0.50以上は 600秒 315件、50秒 2331件である。

約100倍費用の観測割合:

- 600秒: **4/48**
- 50秒: **54/544**

割合は大きく異ならない。

50秒版では更新回数が多いため、高費用状態を経路探索へ取り込む機会が増える。ただし、観測回数が異なるため、件数だけで因果関係を判断しない。

**赤信号時の費用。** 通行可否は、費用計算時点の信号現示で判定した。DUO 更新時点の現示とは別である。

DUO 600秒、更新時点の対象 Link 48観測:

- 費用計算時に通行不可: 24件。うち平均速度 0 は 4件。比率が 1 のままの観測は 15件。比率が 1 より大きい観測は 9件。約100倍は 4件で、4件とも通行不可かつ平均速度 0 であった。
- 費用計算時に通行可: 24件。平均速度 0 は 0件。10倍以上は 0件。
- この 48観測では、費用計算時の現示と DUO 更新時点の現示はすべて一致した。

DUO 50秒、更新時点の対象 Link 544観測:

- 費用計算時に通行不可: 272件。うち平均速度 0 は 52件。比率が 1 のままの観測は 91件。比率が 1 より大きい観測は 168件。10倍以上は 57件。中央値の費用倍率は 2。
- 費用計算時に通行可: 272件。うち平均速度 0 は 1件（T=850、`v_3_4_1`、比率約100）。10倍以上は 8件。中央値の費用倍率は 1。
- 費用計算時の現示と DUO 更新時点の現示が異なった観測は 8件で、すべて T=1250 であった。

赤信号で必ず平均速度 0 になるわけではない。通行可でも、速度低下や約100倍費用は観測された。

**同一 Node・同一更新時刻での照合。** 対象4 Node について、その更新時刻に進入 Link のいずれかが費用倍率 10以上か、同じ Node・同じ timestep の選好行に選択確率変化 0.25以上があるかを見た。

- DUO 600秒: Node・更新時刻の組は 12。12組すべてで 0.25以上の選択確率変化があった。費用倍率 10以上の進入 Link があった組は 3。その 3組でも選択確率変化はあった。費用倍率 10以上がなくても選択確率変化があった組は 9。
- DUO 50秒: Node・更新時刻の組は 136。0.25以上の選択確率変化があった組は 135。費用倍率 10以上の進入 Link があった組は 52。その 52組ではすべて選択確率変化もあった。費用倍率 10以上がなくても選択確率変化があった組は 83。選択確率変化がなかった組は 1。

高費用と選択確率変化が同じ Node・同じ更新時刻に並ぶことは観測された。同時に、高費用がなくても選択確率変化は多く観測された。時間的な一致だけでは、因果関係の証明にならない。

対象 Link の経路探索費用は、今回の parity 出力では 48件・544件とも `adj_mat_time` から取得できた。平行 Link による未取得はなかった。

原因は未確定である。

### 21.8 原因についての有力な仮説

**位置付け:** 原因についての有力な仮説。検証済みの原因ではない。

信号待ちによる一時的な道路速度低下が、DUO 経路探索で高い Link 旅行時間として評価される。

DUO 更新 50秒では、この短期的な変動が頻繁に経路選好へ反映される。

その結果、遠回りや循環経路が増加し、交通効率を悪化させた可能性がある。

注意:

- 赤信号で必ず平均速度 0 になるわけではない。
- 100倍費用だけが原因とは断定しない。
- 信号現示と DUO 更新時刻の相互作用は有力な仮説である。
- 費用変動と選好変化の時間的な一致だけでは、因果関係の証明にならない。
- 循環しなかった車両でも旅行時間の悪化が発生している。
- 青時間が DUO 更新 50秒を超えることは、悪化の必要条件ではない（§21.3）。

利用者は、今回の原因調査を現段階で**一区切り**とする方針である。追加診断を直近の必須作業にしない。

### 21.9 今後の主要比較方針

**位置付け:** 利用者と Copilot が合意した研究の方向性。

主要比較対象:

1. FCFS
2. BATCH
3. TVT-MP

この3方式はいずれも先着順を基礎とする。

TVT-MP 研究では、FCFS・BATCH との比較を優先する。

主要3方式の共通 DUO 更新条件として、**50秒を基本案**とする。これは暫定条件であり、今後の実験結果によって変更し得る。

区別して維持する事項:

- FCFS・TVT-MP では、2,000台・traffic seed 0 で 50秒化による効率改善を確認済み
- BATCH の本格改修は未着手
- BATCH の 50秒条件での性能は未確認
- DUO 50秒の正式な標準採用は未確定

signalized UXsim は、主要3方式との完全同条件比較ではなく、交通効率の**参考比較対象**として位置付ける。

**方針変更の明示。** 従来の研究記録では、FCFS・TVT-MP・signalized UXsim を3方式として全体効率を比較する位置付けがあった。§20 もその3方式の予備比較である。今回、その必須の全体効率比較という位置付けを変更し、signalized UXsim を参考比較へ移す。

変更理由は、DUO 50秒で signalized UXsim に大幅な効率悪化が再現され、方式ごとに適切な経路情報更新条件が異なる可能性が判明したためである。signalized UXsim との比較を完全に廃止しない。

### 21.10 signalized UXsim の参考比較の暫定条件

**位置付け:** 今後の実験結果によって変更し得る暫定条件。最終確定ではない。

- DUO 更新間隔: **600秒**
- 信号設定の基本候補: **(29, 0, 29, 0)**

この条件は、今回の 2,000台・traffic seed 0 で検証した3設定の中で、最も AWT が短かった組み合わせである。DUO 600秒では 91.4275秒、同じ信号の DUO 50秒では 125.3035秒であった。

ただし:

- 3,000台での最適性は未確認
- 指数分布による車両投入条件での性能は未確認
- 他の信号設定を含めた最適化は未実施
- 参考比較条件の最終確定ではない

異なる DUO 更新条件を明示した参考比較として維持する。主要3方式の DUO 50秒基本案と、signalized の DUO 600秒暫定条件を、同じ更新間隔であるかのように比較しない。

### 21.11 BATCH の理論的位置付け

**位置付け:** 利用者と Copilot が合意した研究上の注意。理論上の保証ではない。

「十分に最適化された BATCH は、信号制御に決して劣らない」という主張は採用しない。

最大バッチサイズ N の制限をなくしても、信号制御を完全に包含できるとは限らない。

特に、次が関係する。

- 同時通過
- 通過時刻
- 信号制御が実現可能な通過パターン
- バッチ形成に伴う制約
- 局所最適化とネットワーク全体最適化の違い

BATCH が信号制御の実行可能集合を包含することは証明されていない。

BATCH の優位性は理論上の保証ではなく、今後の実験で評価する。

BATCH の最大バッチサイズ N の扱いは、既存設計を維持する。

### 21.12 今後の研究条件と未完了事項

- BATCH の本格改修は未着手。
- 車両投入時刻の生成を、指数分布に基づく方式へ変更する予定。
- 指数分布投入の詳細仕様は、既存の確定設計を確認するまで固定しない。
- 現在の 2,000台結果は、従来の車両投入条件による予備検証。
- 将来の指数分布投入条件へ、現在の結果を一般化しない。
- 3,000台標準シナリオの即時Uターン禁止版正式実験は未実行。
- 複数 seed のうち、signalized UXsim・信号 `(59, 0, 59, 0)` の traffic seed 0〜4 は §21.2 で比較済み。ただし demand seed 42 を共有する。異なる需要条件での安定性確認は今後の課題。
- BATCH の最大バッチサイズ N の扱いは既存設計を維持する。
- TVT-MP の取引、金銭補償、VOT 選別、外部便益の評価方針は維持する。
- DUO 50秒の正式な標準採用は未確定。
- signalized UXsim 悪化の原因は未確定。追加診断は直近の必須作業にしない。
- signalized 参考比較条件は最終確定ではない。

**追記（2026-12-21）。** 本小節の「3,000台標準シナリオの即時Uターン禁止版正式実験は未実行」は **2026-12-19 時点の記録**である。最新の10ケース正式実験と横断監査は **§22**。§21.12 の歴史リストは削除しない。DUO 50秒の正式標準採用、signalized 参考比較条件、BATCH 本格改修、指数分布投入仕様は引き続き未確定・未着手である。

### 21.13 Git 状態

本メモ更新では Git を操作していない。Git 状態を推測して記載しない。

- branch: `feature/common-seed-rng-foundation`
- **歴史（利用者指定・2026-12-19）:** 確認済みの push 済みコミット **`de7aadc`**
- 過去の **`e8e9059`** は歴史的なコミットとして扱う。§20.1 の「最新 push 済み `e8e9059`」および「DUO 50秒禁止版 runner 未確認」は **2026-12-17 時点の記録**であり、現在の未保存を意味しない。

**`de7aadc` で保存・push 済みと確認した 2,000台・DUO 50秒禁止版 runner 3本:**

- `research_scripts/run_fcfs_6x6_grid_2000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn_duo_update_50s.py`
- `research_scripts/run_signalized_uxsim_6x6_grid_2000_vehicle_common_seed_rng_prohibit_immediate_u_turn_duo_update_50s.py`
- `research_scripts/run_tvt_mp_6x6_grid_2000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn_duo_update_50s.py`

次の Git 保存状態は、別途確認するまで**未確認**として扱う。`de7aadc` に含まれると推測しない。

- `research_scripts/diagnose_signalized_duo_update_link_cost_and_route_preference.py`
- 複数 traffic seed の signalized 禁止版 runner
- 信号周期変更 `(44, 0, 44, 0)` / `(29, 0, 29, 0)` の禁止版 runner
- 本メモ2巻の §21 追記（2026-12-19）および本回の訂正

**追記（独立レビュー反映、2026-12-21）。** Terminal 原典により、branch `feature/common-seed-rng-foundation` で push 成功済みコミット **`a7093d2`** を確認した。push 後、ローカル HEAD とリモート HEAD は **`a7093d2`** で一致した。**現在の HEAD が `a7093d2` のままであるとは断定しない。** 上記の未確認項目に加え、3,000台正式監査 runner 10本、本メモ2巻の §22 追記、進捗第5巻 §12 追記の Git 保存状態も**未確認**のままとする。`a7093d2` に含まれると推測しない。

別件の `research_scripts/route_choice_rng_diagnostic.py` には触れない。

本節の追記では、production、runner、test、診断スクリプト、研究 output を変更していない。simulation、pytest、py_compile、static validation は実行していない。診断 CSV と正式 `run_summary.txt`、正式車両 CSV の読み取りだけを行った。

## 22. 3,000台・即時Uターン禁止・DUO 600秒／50秒の10ケース正式実験（2026-12-21）

本節は、標準 **3,000台**・内部36 Node 即時Uターン禁止のもとで実施した正式実験と横断監査の記録である。§13.2・§20.9・§21.12 に残る「3,000台正式は未完了／未実行」は当時の歴史であり、削除しない。最新の数値・条件・監査の正本は本節である。2,000台の予備検証（§20・§21）を、本節の 3,000台結果へ混入させない。新しい作業フェーズ名は置かない。

本節の追記では、production、runner、test、研究 output を変更していない。simulation、pytest、py_compile、static validation は実行していない。保存済み `manifest.json`、`network_wide_waiting_time_summary.json`、`run_summary.txt`、TVT-MP 監査 CSV、禁止前 common-seed RNG 保存原典の読み取り、および正式出力 78 ファイルの SHA-256 再計算だけを行った。本メモ更新では Git を操作していない。

### 22.0 記録の区別と参照原典

**位置付け:** 実験で検証済みの事実と、研究上の解釈を分けて記録する。観測事実、原因仮説、未確定事項を混同しない。

参照した保存原典:

- 10ケース各ディレクトリの `manifest.json`、`network_wide_waiting_time_summary.json`、`run_summary.txt`
- 10ケース各ディレクトリの `immediate_u_turn_audit.json`
- TVT-MP 2ケースの `tvt_mp_transaction_audit.csv`、`tvt_mp_visit_audit.csv`、および run_summary 上の Visit／FIFO 集計
- 禁止前 common-seed RNG の FCFS／TVT-MP／signalized 信号59 保存原典（第5巻 §32.32.2〜§32.32.3、§32.33.3〜§32.33.4、および対応 output）
- 2,000台 DUO 比較・原因診断は本書 §20.8、§21.1〜§21.3、§21.8

数値の転記では、`manifest.json` と `network_wide_waiting_time_summary.json` の保存値を正本とし、`run_summary.txt` と一致することを確認した。AWT は OD 基準、Route-Conditional AWT は実経路基準である。恒等関係は **AWT = Route-Conditional AWT + 平均迂回時間** である（§20.8 と同じ区別）。

### 22.1 実験条件

**位置付け:** 実験条件の記録。

共通条件:

- ネットワーク: 6×6 grid
- 車両数: **3,000**
- traffic seed: **0**
- demand seed: **42**
- VOT seed: **1**
- cohort／nonparticipation seed: **3**
- departure: **T=0〜999**
- 比較用参加コホート 2,400／非参加コホート 600。signalized UXsim の 2,400／600 は比較用であり、TVT 参加制度差ではない
- common-seed RNG production active: True
- 内部 **36** Node: 即時Uターン禁止
- 外部 **24** OD Node: 禁止対象外

比較した10ケース:

| 方式 | DUO | 追加条件 |
|------|-----|----------|
| FCFS | 600秒 | clearance=1 |
| FCFS | 50秒 | clearance=1 |
| TVT-MP | 600秒 | 参加80%／非参加20%、clearance=1、baseline horizon=30、Candidate Visit 上限10 |
| TVT-MP | 50秒 | 同上。実 World の DUO 更新間隔だけ 50秒 |
| signalized UXsim | 600秒 | 信号 `(59, 0, 59, 0)` |
| signalized UXsim | 50秒 | 信号 `(59, 0, 59, 0)` |
| signalized UXsim | 600秒 | 信号 `(44, 0, 44, 0)` |
| signalized UXsim | 50秒 | 信号 `(44, 0, 44, 0)` |
| signalized UXsim | 600秒 | 信号 `(29, 0, 29, 0)` |
| signalized UXsim | 50秒 | 信号 `(29, 0, 29, 0)` |

DUO 600秒と50秒の違いは、実 World の経路情報更新間隔である。TVT-MP の baseline／Candidate 局所 World の既存処理は変更していない。signalized の東西 group 0、南北 group 2、offset 式 `((row + column) % 4) * (sum(SIGNAL_SETTING) / 4)` は維持した。実効現示は、設定そのものではなく次である。

- `(59, 0, 59, 0)`: 60, 1, 60, 1。API cycle 118。offset 0, 29.5, 59, 88.5
- `(44, 0, 44, 0)`: 45, 1, 45, 1。API cycle 88。offset 0, 22, 44, 66
- `(29, 0, 29, 0)`: 30, 1, 30, 1。API cycle 58。offset 0, 14.5, 29, 43.5

正式監査 runner（既存正式 runner／既存禁止版 runner を上書きしない独立コピー）:

- `research_scripts/run_fcfs_6x6_grid_3000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn_formal_audit.py`
- `research_scripts/run_fcfs_6x6_grid_3000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn_duo_update_50s_formal_audit.py`
- `research_scripts/run_tvt_mp_6x6_grid_3000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn_formal_audit.py`
- `research_scripts/run_tvt_mp_6x6_grid_3000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn_duo_update_50s_formal_audit.py`
- `research_scripts/run_signalized_uxsim_6x6_grid_3000_vehicle_common_seed_rng_prohibit_immediate_u_turn_formal_audit.py`
- `research_scripts/run_signalized_uxsim_6x6_grid_3000_vehicle_common_seed_rng_prohibit_immediate_u_turn_duo_update_50s_formal_audit.py`
- `research_scripts/run_signalized_uxsim_6x6_grid_3000_vehicle_common_seed_rng_prohibit_immediate_u_turn_signal_44_0_44_0_formal_audit.py`
- `research_scripts/run_signalized_uxsim_6x6_grid_3000_vehicle_common_seed_rng_prohibit_immediate_u_turn_signal_44_0_44_0_duo_update_50s_formal_audit.py`
- `research_scripts/run_signalized_uxsim_6x6_grid_3000_vehicle_common_seed_rng_prohibit_immediate_u_turn_signal_29_0_29_0_formal_audit.py`
- `research_scripts/run_signalized_uxsim_6x6_grid_3000_vehicle_common_seed_rng_prohibit_immediate_u_turn_signal_29_0_29_0_duo_update_50s_formal_audit.py`

保存先は `research_outputs/trial/` の対応 `*_prohibit_immediate_u_turn_formal_audit` および `*_prohibit_immediate_u_turn_duo_update_50s_formal_audit` ディレクトリである。既存の禁止前 output と、実装単位10時点の禁止版 output は変更していない。

10ケースで一致したハッシュ:

- `vehicle_plan_sha256`: `0b1fc2d2b084c3c5ce94d0ec0c476de4b2c60d40543f58f789dd644d1e3d71d9`
- 参加割当／コホート割当: `240948f02de649c69963f54ae6be0cfc387295517a0c01ea5c0a616cf1fe727c`。FCFS・TVT-MP は `participation_assignment_sha256`、signalized UXsim は `cohort_assignment_sha256`。値は同一
- `nonparticipating_name_sha256`: `d03652284a7e07af117c0c60b77b627a52d2185c4cd316a7506710f0680d2529`
- `participating_name_sha256`: `79866a40a53f065634d7766b6c944a3083e19cad5558f0b1c4a1306bbabb9481`

禁止前 common-seed RNG の車両計画ハッシュも同じ `0b1fc2d2...71d9` である。したがって、禁止前後の DUO 600秒比較は、同一計画・同一 seed の common-seed RNG 再実行同士の比較である。

### 22.2 10ケースの交通効率結果

**位置付け:** 実験で検証済みの事実。§20.8・§21.1 と同じ評価系の保存済み集計値である。

- **AWT**（秒）: OD 最短自由流所要時間を基準とした待ち時間
- **Route-Conditional AWT**（秒）: 実際に選択された経路の自由流所要時間を基準とした待ち時間
- **AWWT**（価値単位）: 各車両の true VOT と OD 基準待ち時間の積を合計し、車両数 \(N\) で割る（`average_weighted_waiting_time`。第5巻 §31.18.24.3・§31.18.25.2）。true VOT を金額／秒で表すとき、単位は金額である。単純平均 AWT とは区別する
- **Route-Conditional AWWT**（価値単位）: 同じ集計で、実経路基準待ち時間を用いる（保存要約の加重 Route-Conditional 待ち時間）
- **平均迂回時間**（秒）: 実際の経路の自由流所要時間と OD 最短自由流所要時間との差
- **加重平均迂回時間**（価値単位）: 各車両の true VOT と迂回時間の積を合計し、車両数 \(N\) で割る（`average_weighted_detour_time`）

将来は、同じ分子を VOT 総和で割る時間単位の指標も併用する予定である。関係は **価値単位の AWWT = 平均 VOT × 時間単位の VOT 加重平均待ち時間** である。時間単位指標は、下表の保存値の再計算ではない。現行の評価数値と計算方法は変更しない。

第5巻 §31.18.7 の **ACWWT** は、network 全体の累積 waiting time を true VOT で重み付けした指標であり、OD 基準の AWWT とは名称も評価対象も異なる。

AWT と Route-Conditional AWT については **AWT = Route-Conditional AWT + 平均迂回時間** が成り立つ（下表の数値は変更しない）。

| 方式・信号 | DUO | AWT | AWWT | Route-Conditional AWT | Route-Conditional AWWT | 平均迂回時間 | 加重平均迂回時間 |
|------------|-----|-----|------|------------------------|-------------------------|--------------|------------------|
| FCFS | 600 | 544.1856666666666 | 535.4524527982114 | 535.0096666666667 | 526.1544343280927 | 9.176 | 9.298018470119077 |
| FCFS | 50 | 453.105 | 430.3350267605229 | 432.177 | 410.12075656389027 | 20.928 | 20.214270196632665 |
| TVT-MP | 600 | 453.51166666666666 | 443.98822210974635 | 444.56766666666664 | 434.7245206254257 | 8.944 | 9.26370148432046 |
| TVT-MP | 50 | 373.4413333333333 | 363.5011798114713 | 350.76933333333335 | 341.67791802070377 | 22.672 | 21.82326179076831 |
| signalized `(59, 0, 59, 0)` | 600 | 353.78833333333336 | 350.8727400361715 | 343.93233333333336 | 341.3488380272559 | 9.856 | 9.523902008915824 |
| signalized `(59, 0, 59, 0)` | 50 | 294.2343333333333 | 296.93852737620006 | 254.45033333333333 | 255.64308034478586 | 39.784 | 41.29544703141415 |
| signalized `(44, 0, 44, 0)` | 600 | 281.836 | 280.5521278292779 | 273.508 | 271.73642959769217 | 8.328 | 8.815698231585344 |
| signalized `(44, 0, 44, 0)` | 50 | 218.851 | 212.89655902735626 | 186.451 | 182.90015001355002 | 32.4 | 29.996409013806186 |
| signalized `(29, 0, 29, 0)` | 600 | 232.038 | 236.2888062081382 | 225.382 | 228.66443207280994 | 6.656 | 7.624374135328226 |
| signalized `(29, 0, 29, 0)` | 50 | 205.00666666666666 | 204.89536781170412 | 171.55066666666667 | 171.4385103264531 | 33.456 | 33.45685748525099 |

補足（完走・停止時刻。FCFS の `final_world_t=5000` は tmax であり、TVT-MP／signalized の清空停止時刻と直接比較しない）:

| 方式・信号 | DUO | full completion | traffic clearance | final World.T |
|------------|-----|-----------------|-------------------|---------------|
| FCFS | 600 | True | True | 5000 |
| FCFS | 50 | True | True | 5000 |
| TVT-MP | 600 | True | True | 1972 |
| TVT-MP | 50 | True | True | 1805 |
| signalized `(59, 0, 59, 0)` | 600 | True | True | 2056 |
| signalized `(59, 0, 59, 0)` | 50 | True | True | 1842 |
| signalized `(44, 0, 44, 0)` | 600 | True | True | 2026 |
| signalized `(44, 0, 44, 0)` | 50 | True | True | 1542 |
| signalized `(29, 0, 29, 0)` | 600 | True | True | 1516 |
| signalized `(29, 0, 29, 0)` | 50 | True | True | 1595 |

FCFS と TVT-MP の保存要約では incomplete vehicle count は 0 である。signalized UXsim の 6ケースは `full_trip_completion=True` かつ `traffic_clearance_completed=True` である。FCFS の平均 OD 最小自由流時間は 105.576 秒で、禁止前と同じである。FCFS の run_summary は AWT identity passed および AWWT identity passed を記録する。全10ケースの保存値は、浮動小数の末尾差を除き **AWT = Route-Conditional AWT + 平均迂回時間** を満たす。

同一 DUO での AWT の大小関係（観測。一般化しない）:

- DUO 600秒: signalized 29（232.038）< signalized 44（281.836）< signalized 59（353.78833333333336）< TVT-MP（453.51166666666666）< FCFS（544.1856666666666）
- DUO 50秒: signalized 29（205.00666666666666）< signalized 44（218.851）< signalized 59（294.2343333333333）< TVT-MP（373.4413333333333）< FCFS（453.105）

TVT-MP は両 DUO 条件で FCFS より AWT が短い。一方、今回の signalized UXsim 3設定の AWT には及ばなかった。

### 22.3 横断監査

**位置付け:** 実験で検証済みの事実。

**車両計画・コホート。** 10ケースすべてで、§22.1 の vehicle plan／参加・コホート／非参加名／参加名ハッシュが一致した。FCFS の run_summary は `Vehicle plan hash matched` と `cohort hashes matched` を記録する。TVT-MP の run_summary は `Vehicle plan hash matched` と `participation hashes matched FCFS and signalized UXsim expected values` を記録する。

**全車完走・交通解消。** 10ケースすべてで `full_trip_completion=True`、`traffic_clearance_completed=True`。FCFS の incomplete vehicle count は 0。TVT-MP は final vehicle state `end=3000`、残存 Link 車両 0。signalized の run_summary も full completion True、traffic clearance True。

**即時Uターン監査。** 10ケースすべてで次を確認した。

- World 監査: 内部即時Uターン車両 0、事象 0、`route_audit_identity` 内部逆方向隣接対 0
- CSV 監査: 同じ 0 件
- `world_csv_counts_agree=True`
- `zero_check_passed=True`
- 監査対象内部 Node 数 36

**正式出力 SHA-256 再計算。** 各 `manifest.json` の `formal_output_sha256` に列挙されたデータファイルを再計算し、保存ハッシュと照合した。`manifest.json` と `run_summary.txt` はこの辞書の対象外である。各 run_summary は対応する manifest sha256 を記録する。

- FCFS 6ファイル × 2 DUO = 12
- TVT-MP 12ファイル × 2 DUO = 24
- signalized UXsim 7ファイル × 2 DUO × 3信号 = 42
- 合計 **78** ファイル。不一致 **0**

FCFS の対象ファイル: `immediate_u_turn_audit.json`、`network_wide_waiting_time_cohorts.csv`、`network_wide_waiting_time_summary.json`、`network_wide_waiting_time_vehicles.csv`、`vehicle_plan_audit.json`、`vehicle_vot_and_cohort.csv`

TVT-MP の対象ファイル: `immediate_u_turn_audit.json`、`network_wide_waiting_time_cohorts.csv`、`network_wide_waiting_time_summary.json`、`network_wide_waiting_time_vehicles.csv`、`tvt_mp_nodes.csv`、`tvt_mp_scenario.csv`、`tvt_mp_transaction_audit.csv`、`tvt_mp_transactions.csv`、`tvt_mp_vehicles.csv`、`tvt_mp_visit_audit.csv`、`tvt_mp_visits.csv`、`vehicle_vot.csv`

signalized UXsim の対象ファイル: `immediate_u_turn_audit.json`、`network_wide_waiting_time_cohorts.csv`、`network_wide_waiting_time_summary.json`、`network_wide_waiting_time_vehicles.csv`、`signal_control_summary.json`、`vehicle_plan_audit.json`、`vehicle_vot_and_cohort.csv`

**TVT-MP 取引・Visit・FIFO。** 詳細は §22.4。両 DUO で FIFO 違反 0、audit CSV validation passed。

### 22.4 TVT-MP 監査結果

**位置付け:** 実験で検証済みの事実。

**DUO 600秒**

- 取引 4049件。transaction audit rows 4049
- Visit 監査 11145行。buyer 4717、seller 5769、nonparticipating 659。actual arrival saved rows 11145
- FIFO 違反 0
- same-inlink max party 3、buyer 3、seller 2、nonparticipating 2
- Candidate 通過未観測 0。buyer／seller／nonparticipating／buyer-seller とも 0。`all formally accepted=True`
- 全車完走 True、交通解消 True
- final World.T 1972、evaluation end 1971、final actual passage 1844
- 参加コホート AWT 457.07166666666666、非参加コホート AWT 439.27166666666665
- 参加コホート AWWT 456.83633443420104、非参加コホート AWWT 392.5957728119272

**DUO 50秒**

- 取引 5886件。transaction audit rows 5886
- Visit 監査 17155行。buyer 7032、seller 8911、nonparticipating 1212。actual arrival saved rows 17155
- FIFO 違反 0
- same-inlink max party 5、buyer 5、seller 1、nonparticipating 1
- Candidate 通過未観測 0。buyer／seller／nonparticipating／buyer-seller とも 0。`all formally accepted=True`
- 全車完走 True、交通解消 True
- final World.T 1805、evaluation end 1804、final actual passage 1660
- 参加コホート AWT 373.30875、非参加コホート AWT 373.9716666666667
- 参加コホート AWWT 368.8779592754394、非参加コホート AWWT 341.99406195559874

取引件数の増加（4049 → 5886）は記録する。成立数だけで制度の優劣・正常性を断定しない。TVT-MP 固有の VOT 選別、金銭補償、外部便益の評価は、本節の AWT 比較では閉じていない。

### 22.5 DUO 更新頻度の効果

**位置付け:** 実験で検証済みの事実。2,000台の悪化と 3,000台の改善の逆転を、重要な観測事実として記録する。因果の確定ではない。

**3,000台・即時Uターン禁止。** FCFS、TVT-MP、signalized UXsim の3信号設定、あわせて **全5組**で、DUO 50秒化により AWT が改善した。

| 方式・信号 | DUO 600秒 AWT | DUO 50秒 AWT | AWT の変化 |
|------------|---------------|--------------|------------|
| FCFS | 544.1856666666666 | 453.105 | 改善 |
| TVT-MP | 453.51166666666666 | 373.4413333333333 | 改善 |
| signalized `(59, 0, 59, 0)` | 353.78833333333336 | 294.2343333333333 | 改善 |
| signalized `(44, 0, 44, 0)` | 281.836 | 218.851 | 改善 |
| signalized `(29, 0, 29, 0)` | 232.038 | 205.00666666666666 | 改善 |

同じ5組すべてで、次も同時に観測した。

- 平均迂回時間は増加した
- Route-Conditional AWT は減少した
- Route-Conditional AWT の減少幅が、平均迂回時間の増加幅を上回ったため、AWT は改善した

Route-Conditional AWT と平均迂回時間の 600秒 → 50秒:

| 方式・信号 | RC AWT 600 | RC AWT 50 | 平均迂回 600 | 平均迂回 50 |
|------------|------------|-----------|--------------|-------------|
| FCFS | 535.0096666666667 | 432.177 | 9.176 | 20.928 |
| TVT-MP | 444.56766666666664 | 350.76933333333335 | 8.944 | 22.672 |
| signalized 59 | 343.93233333333336 | 254.45033333333333 | 9.856 | 39.784 |
| signalized 44 | 273.508 | 186.451 | 8.328 | 32.4 |
| signalized 29 | 225.382 | 171.55066666666667 | 6.656 | 33.456 |

AWWT も同じ5組で、DUO 50秒化により減少した。

**2,000台・即時Uターン禁止（§20.8・§21.3 の既存記録。予備検証）。** FCFS と TVT-MP では DUO 50秒化により AWT が改善した。signalized UXsim では、信号 59・44・29 の **3設定すべて**で DUO 50秒化により AWT が悪化した。

| 信号設定 | 2,000台 DUO 600秒 AWT | 2,000台 DUO 50秒 AWT |
|----------|------------------------|------------------------|
| `(59, 0, 59, 0)` | 149.472 | 219.9755 |
| `(44, 0, 44, 0)` | 110.8715 | 151.4385 |
| `(29, 0, 29, 0)` | 91.4275 | 125.3035 |

2,000台では、signalized の Route-Conditional AWT も悪化した（信号59: 144.144 → 186.6875。§21.1）。3,000台では、同じ signalized の Route-Conditional AWT が減少した。この逆転を、方式・需要条件を固定しない一般結論へ広げない。単一 traffic seed 0、従来の車両投入条件、内部即時Uターン禁止後の観測である。

### 22.6 即時Uターン禁止前後の比較

**位置付け:** 実験で検証済みの事実。比較対象は、禁止前の 3,000台 common-seed RNG・DUO 600秒保存原典と、本節の禁止後 DUO 600秒である。禁止前 output は変更していない。禁止前の signalized 比較は、当時の標準設定 `(59, 0, 59, 0)` に限る。禁止前に信号 44／29 の 3,000台正式結果は、本比較では用いていない。

禁止前原典:

- FCFS: `research_outputs/trial/fcfs_6x6_grid_3000_vehicle_clearance_1_common_seed_rng_departure_999_seed_0_demand_seed_42_vot_seed_1_cohort_seed_3/`。第5巻 §32.32.3
- TVT-MP: `research_outputs/trial/tvt_mp_6x6_grid_3000_vehicle_clearance_1_common_seed_rng_departure_999_seed_0_demand_seed_42_vot_seed_1_nonparticipation_seed_3/`。第5巻 §32.32.2
- signalized 59: `research_outputs/trial/signalized_uxsim_6x6_grid_3000_vehicle_common_seed_rng_departure_999_seed_0_demand_seed_42_vot_seed_1_cohort_seed_3_signal_59_0_59_0/`。第5巻 §32.33.3〜§32.33.4

| 方式 | 指標 | 禁止前 | 禁止後 |
|------|------|--------|--------|
| FCFS | AWT | 574.9213333333333 | 544.1856666666666 |
| FCFS | AWWT | 570.6055096886787 | 535.4524527982114 |
| FCFS | Route-Conditional AWT | 560.1053333333333 | 535.0096666666667 |
| FCFS | Route-Conditional AWWT | 556.215696107889 | 526.1544343280927 |
| FCFS | 平均迂回時間 | 14.816 | 9.176 |
| FCFS | 加重平均迂回時間 | 14.389813580789948 | 9.298018470119077 |
| TVT-MP | AWT | 477.346 | 453.51166666666666 |
| TVT-MP | AWWT | 454.0903012017529 | 443.98822210974635 |
| TVT-MP | Route-Conditional AWT | 464.13 | 444.56766666666664 |
| TVT-MP | Route-Conditional AWWT | 441.49287823490187 | 434.7245206254257 |
| TVT-MP | 平均迂回時間 | 13.216 | 8.944 |
| TVT-MP | 加重平均迂回時間 | 12.597422966851605 | 9.26370148432046 |
| signalized 59 | AWT | 353.473 | 353.78833333333336 |
| signalized 59 | AWWT | 348.7114914206239 | 350.8727400361715 |
| signalized 59 | Route-Conditional AWT | 338.545 | 343.93233333333336 |
| signalized 59 | Route-Conditional AWWT | 333.62701197899923 | 341.3488380272559 |
| signalized 59 | 平均迂回時間 | 14.928 | 9.856 |
| signalized 59 | 加重平均迂回時間 | 15.084479441624135 | 9.523902008915824 |

観測した変化:

- FCFS: AWT、AWWT、Route-Conditional AWT、平均迂回時間がいずれも減少した
- TVT-MP: AWT、AWWT、Route-Conditional AWT、平均迂回時間がいずれも減少した。取引件数は 4233 → 4049、Visit 監査行は 11691 → 11145。どちらも FIFO 0
- signalized 59: 平均迂回時間は減少したが、Route-Conditional AWT が増加し、AWT は 353.473 → 353.78833333333336 とわずかに増加した。AWWT もわずかに増加した

禁止前後の差を、即時Uターン禁止だけの因果効果と断定しない。両側とも common-seed RNG の保存結果であり、禁止改修以外の実装状態差が残っていないことまでは、本追記で再証明していない。

### 22.7 研究上の解釈

**位置付け:** 観測事実と原因仮説を区別する。

**観測事実**

- 3,000台・即時Uターン禁止では、DUO 50秒化により全5組の AWT が改善した
- 同じ5組で、平均迂回時間は増加し、Route-Conditional AWT は減少した
- したがって、DUO 50秒化による**迂回の増加**と、**実経路上の待ち時間の減少**は別の観測である。AWT の改善は、後者の減少が前者の増加を上回った結果として読める
- 2,000台では、signalized の3信号設定すべてで DUO 50秒化により AWT が悪化した。この逆転は重要な観測である
- 禁止前後の DUO 600秒では、FCFS と TVT-MP の AWT は減少し、signalized 59 の AWT はわずかに増加した
- TVT-MP の AWT は FCFS より短い。今回の signalized UXsim の AWT には及ばない
- TVT-MP は取引・Visit・FIFO 監査を通過した。これは交通効率順位の証明ではない

**原因仮説（確定ではない）**

- 2,000台診断では、信号待ちによる瞬間 Link 費用の上昇と、それに伴う経路選好変化が、signalized UXsim の DUO 50秒悪化の**有力な原因仮説**として観測された（§21.7・§21.8）。因果関係の確定ではない。100倍費用だけが原因とも断定しない。追加診断は直近の必須作業にしない
- 3,000台で signalized の DUO 50秒 AWT が改善へ逆転したことについて、交通需要増加により混雑回避の利益が増えた、という仮説を置くにとどめる。この仮説は未検証である
- 禁止後に FCFS・TVT-MP の平均迂回時間が減ったこと、および signalized 59 で迂回減少と実経路待ち時間増加が同時に起きたことについても、禁止改修の単独効果としては断定しない

**TVT-MP 固有評価の維持**

TVT-MP の研究目的は、平均 AWT の最小化だけではない。VOT 選別、金銭補償、外部便益の評価方針は維持する。本節の AWT 比較で、TVT-MP が signalized に及ばなかった観測を、TVT-MP 固有評価の終了とは扱わない。FCFS 比遅延の分位、VOT 層別、補償・外部便益の再計算は、本追記では未実施である。

**追記（2026-12-23）。** DUO 50秒の FCFS／TVT-MP について、VOT 層別比較、最大当事者数取引の独立経済計算、Buyer／Seller 役割選別は **§23**。FCFS 比遅延の分位は §23 でも未実施である。

### 22.8 未確定事項と今後の方針

次を未確定・未着手として維持する。

- DUO 50秒の**正式な標準採用は未確定**である。3,000台で全5組の AWT が改善した観測は採用判断の材料になるが、採用確定ではない
- signalized UXsim の参考比較条件も未確定である。2,000台時点の暫定候補は DUO 600秒・信号 `(29, 0, 29, 0)` であった（§21.10）。3,000台では同じ信号の DUO 50秒 AWT 205.00666666666666 が、DUO 600秒 AWT 232.038 より短い。参考比較条件の最終確定は未了である
- BATCH の本格改修は未着手である
- 指数分布投入の仕様は未確定である
- 単一 traffic seed・従来の車両投入条件から一般化しない
- 実装単位11に当初列挙した FCFS 比遅延の p90／p95／p99／最大、120秒超・180秒超、VOT 上位10%と1% は、本節では未記録・未確認である。**追記（2026-12-23）:** VOT 上位10%と1%（あわせて上位5%・下位10%）の FCFS 対 TVT-MP 比較は §23。遅延分位と 120秒超・180秒超は引き続き未記録・未確認である
- 複数 traffic seed、異なる demand seed、指数分布投入での再現は未実施である
- signalized UXsim 悪化の原因は未確定のままである。3,000台での改善逆転は、その原因仮説を否定も確定もしない
- 3,000台正式比較用の監査 JSON キー最終確定、設定 API 名・例外文テンプレートの文書確定は、本追記では閉じていない

主要比較対象を FCFS・BATCH・TVT-MP とし、signalized UXsim を参考比較とする 2026-12-19 の方針（§21.9）は維持する。ただし、2,000台で観測した signalized の DUO 50秒悪化を、3,000台へそのまま外挿しない。

### 22.9 Git 状態

本メモ更新では Git を操作していない。Git 状態を推測して記載しない。

- branch: `feature/common-seed-rng-foundation`
- **本チャットの Terminal 原典で確認した push 成功済みコミット:** **`a7093d2`**（push 後、ローカル HEAD とリモート HEAD は一致）。**現在の HEAD が `a7093d2` のままであるとは断定しない**
- **歴史（利用者指定・2026-12-19）:** 確認済みの push 済みコミット **`de7aadc`**。2,000台・DUO 50秒禁止版 runner 3本は同コミットで保存・push 済み（§21.13）
- 3,000台正式監査 runner 10本、本節および進捗メモの追記の Git 保存状態は、別途確認するまで**未確認**として扱う。`de7aadc` および `a7093d2` に含まれると推測しない
- **追記（2026-12-23）:** §23 および進捗第5巻 §13 の追記の Git 保存状態も未確認である
- 別件の `research_scripts/route_choice_rng_diagnostic.py` には触れない

### 22.10 本節追記で変更しなかった範囲

production、runner、test、研究 output、既存の 2,000台出力、禁止前 3,000台出力は変更していない。§1〜§21 の歴史的本文は削除していない。既存記述と新結果が異なる箇所には、歴史であることと最新参照先（本節）を追記した。

**追記（2026-12-23）。** §22 の10ケース横断監査のあとに実施した追加検証の詳細は **§23** である。§22 本文は横断監査時点の記録として維持する。

## 23. 3,000台・即時Uターン禁止・DUO 50秒の FCFS／TVT-MP 追加検証（2026-12-23）

本節は、§22 の10ケース正式実験と横断監査の**あと**に実施した追加検証の記録である。§22 の横断監査、SHA-256 再計算、10ケース AWT 表は再実行していない。本節の対象は、同一車両計画・共通 seed の **FCFS 対 TVT-MP、DUO 50秒**に限る。2,000台結果を混入させない。新しい作業フェーズ名は置かない。

本節の追記では、production、runner、test、研究 output を変更していない。simulation、pytest、py_compile、static validation は実行していない。本メモ更新では Git を操作していない。

### 23.0 記録の区別と参照原典

**位置付け:** 確認済み事実、保存値からの計算結果、研究上の解釈、未確認事項を分けて記録する。観測事実、原因仮説、未解明事項を混同しない。

参照した保存原典（読み取り。正式出力は変更していない）:

- TVT-MP DUO 50秒: `research_outputs/trial/tvt_mp_6x6_grid_3000_vehicle_clearance_1_common_seed_rng_departure_999_seed_0_demand_seed_42_vot_seed_1_nonparticipation_seed_3_prohibit_immediate_u_turn_duo_update_50s_formal_audit/`
- FCFS DUO 50秒: `research_outputs/trial/fcfs_6x6_grid_3000_vehicle_clearance_1_common_seed_rng_departure_999_seed_0_demand_seed_42_vot_seed_1_cohort_seed_3_prohibit_immediate_u_turn_duo_update_50s_formal_audit/`
- 車両待ち時間: 両ディレクトリの `network_wide_waiting_time_vehicles.csv`
- TVT-MP の VOT・参加: `vehicle_vot.csv`。FCFS の対応は `vehicle_vot_and_cohort.csv`
- 正式取引台帳: `tvt_mp_transactions.csv`
- 正式 Visit 台帳: `tvt_mp_visits.csv`
- 取引監査: `tvt_mp_transaction_audit.csv`
- Visit 監査: `tvt_mp_visit_audit.csv`
- 取引件数などの集計: `tvt_mp_scenario.csv`（§22.4 の 5886件・Visit 17155行と同一）

10ケース共通条件、ハッシュ、完走、即時Uターン 0、78ファイル SHA-256 は §22.1〜§22.3 を正本とする。本節では繰り返さない。

### 23.1 共通実験条件

**位置付け:** 実験条件の記録。§22.1 と同じ。

- ネットワーク: 6×6 grid
- 車両数: **3,000**
- traffic seed: **0**
- demand seed: **42**
- VOT seed: **1**
- cohort／nonparticipation seed: **3**
- departure: **T=0〜999**
- 内部 **36** Node: 即時Uターン禁止
- DUO 更新間隔: **50秒**
- TVT-MP: clearance=**1**、baseline horizon=**30** timestep、Candidate Visit 上限 **N=10**
- TVT-MP 参加約 **80%**、非参加約 **20%**
- 比較対象: 同一車両計画・共通 seed の FCFS と TVT-MP

本条件では `physical_route_deltat=1.0` であり、通過 timestep 差は秒差と一致する。

### 23.2 最大当事者数 TVT 取引の個別検証

**位置付け:** 保存台帳で確認した事実と、保存 VOT 原値による独立再計算。経済計算の PASS と、物理的な順位変化の原因解明は別である。

対象:

- decision timestep **T=919**
- Node **g_1_5**
- Candidate Visit **6** 件
- Buyer **2** 件
- Seller **3** 件
- その他 **1** 件

これは今回抽出・検証した最大当事者数取引である。正式出力全体で当事者数が最大であることの抽出根拠は、§22 のメモおよび本追記時点の既存記録には残っていない。したがって本節では、この取引を**正式出力全体の最大値とは断定しない**。§22.4 の `same-inlink max party 5` は同一 inlink 上の別指標であり、本取引の Candidate Visit 6件とは混同しない。

抽出・再確認に使う保存列:

- `tvt_mp_transaction_audit.csv`: `decision_timestep`、`node_name`、`candidate_identity`、`trade_scope_count`、`buyer_count`、`seller_count`、`nonparticipating_count`、`buyer_visit_keys`、`seller_visit_keys`、`nonparticipating_visit_keys`、`right_of_entry_visit_key`、`right_of_entry_baseline_arrival_timestep`、`total_G`、`total_R`、`surplus`、`fifo_inspection_passed`、`fifo_violation_count`
- `tvt_mp_transactions.csv`: `tvt_decision_timestep`、`node_name`、`buyers_sorted`、`buyer_visit_count`、`seller_visit_count`、`nonparticipating_visit_count`、`trade_scope_visit_count`、`buyer_official_payment_total`、`seller_official_compensation_total`
- `tvt_mp_visit_audit.csv`: `decision_timestep`、`node_name`、`visit_key`、`role`、`inlink_name`、`baseline_arrival_timestep`、`baseline_passage_timestep`、`candidate_passage_timestep`、`actual_passage_timestep`、`declared_vot_per_second`、`true_vot_per_second`、`buyer_value_G_b`、`seller_required_compensation_R_s`、`payment_P_b`、`compensation_C_s`、`realized_gain`、`realized_delay_loss`、`satisfaction_status`、`assigned_rank`、`actual_node_passage_rank`、`same_inlink_fifo_preserved`
- `tvt_mp_visits.csv`: 上記に対応する正式 Visit 列。`visit_id` は Vehicle の Visit ID であり、取引回数ではない

保存監査上の Visit:

| Visit | role | inlink | baseline arrival | baseline passage | candidate passage | actual passage |
|-------|------|--------|------------------|------------------|-------------------|----------------|
| `veh_2315:2` | seller（先頭・right of entry） | `v_0_1_5` | 925 | 937 | 937 | 938 |
| `veh_1354:8` | seller | `v_2_1_5` | 927 | 933 | 939 | 936 |
| `veh_1582:7` | buyer | `h_1_4_5` | 929 | 935 | 934 | 933 |
| `veh_2643:1` | seller | `right_1_to_g_1_5` | 931 | 939 | 942 | 942 |
| `veh_2562:2` | nonparticipating（その他） | `v_2_1_5` | 933 | 941 | 940 | 940 |
| `veh_2263:3` | buyer | `h_1_4_5` | 935 | 943 | 935 | 934 |

`candidate_identity` は `g_1_5|veh_1582:7|veh_2263:3`。`buyers_sorted` は `veh_1582:7|veh_2263:3`。

Visit キーの末尾番号（`:7`、`:3`、`:2`、`:8`、`:1`）は、その Vehicle の **Visit ID** であり、取引回数ではない。

#### 23.2.1 候補形成

**位置付け:** 保存値と既存の Candidate 形成規則の照合。

意思決定窓は **6 timestep** である。

T=919 の意思決定窓内で先頭となる Visit は `veh_2315:2`、baseline 到着 **T=925**。この Visit の baseline 予測通過時刻は **T=937**。

候補母集団は、意思決定窓内の先頭 Visit が baseline で通過する時刻までに到着する Visit を基礎として形成する。ただし Candidate Visit 上限 **N=10** が適用される。成立取引は候補母集団の全体または部分集合で成立する。

**意思決定窓 6 timestep と、候補母集団の到着時刻範囲を混同しない。**

今回の 6 Visit の baseline 到着は **T=925〜935** であり、先頭 Visit の baseline 通過 **T=937** 以前に収まる。

#### 23.2.2 Buyer 独立経済計算

**位置付け:** 保存 CSV の VOT 原値からの独立再計算。保存値との一致を確認した。**BUYER ECONOMIC CALCULATION: PASS。**

計算式:

- \(G_b =\) declared VOT \(\times\) (baseline passage \(-\) candidate passage)
- 実際時間短縮価値 \(=\) true VOT \(\times\) (baseline passage \(-\) actual passage)
- Buyer 実現利益 \(=\) 実際時間短縮価値 \(-\) 支払 \(P\)

`veh_1582:7`:

- true VOT = declared VOT = `0.27562049185353066`
- baseline passage 935、candidate passage 934、actual passage 933
- 予測短縮 1秒、実際短縮 2秒
- \(G = 0.27562049185353066\)
- 支払 \(P = 0.12147454505283252\)
- 実現利益 = `0.4297664386542288`
- satisfied

`veh_2263:3`:

- true VOT = declared VOT = `0.16620685163185075`
- baseline passage 943、candidate passage 935、actual passage 934
- 予測短縮 8秒、実際短縮 9秒
- \(G = 1.329654813054806\)
- 支払 \(P = 0.5860203369021475\)
- 実現利益 = `0.9098413277845092`
- satisfied

- Buyer 総 \(G = 1.6052753049083366\)
- Buyer 総支払 = `0.70749488195498`

保存列との対応: `declared_vot_per_second`、`true_vot_per_second`、`baseline_passage_timestep`、`candidate_passage_timestep`、`actual_passage_timestep`、`buyer_value_G_b`、`payment_P_b`（正式 Visit では `official_payment`）、`realized_gain`、`satisfaction_status`。

#### 23.2.3 Seller 独立経済計算

**位置付け:** 保存 CSV の VOT 原値からの独立再計算。**SELLER ECONOMIC CALCULATION: PASS。**

計算式:

- \(R_s =\) declared VOT \(\times\) 予測遅延
- 予測遅延 = candidate passage \(-\) baseline passage
- 実際遅延損失 = true VOT \(\times\) 実際遅延
- 実際遅延 = actual passage \(-\) baseline passage

`veh_2315:2`:

- true VOT = declared VOT = `0.18162979898074538`
- 予測遅延 0秒、実際遅延 1秒
- 必要補償 \(R = 0\)
- 実際損失 = `0.18162979898074538`
- unsatisfied

`veh_1354:8`:

- true VOT = declared VOT = `0.04984648873186915`
- 予測遅延 6秒、実際遅延 3秒
- 必要補償 \(R = 0.2990789323912149\)
- 実際損失 = `0.14953946619560746`
- satisfied

`veh_2643:1`:

- true VOT = declared VOT = `0.13613864985458835`
- 予測遅延 3秒、実際遅延 3秒
- 必要補償 \(R = 0.40841594956376504\)
- 実際損失 = `0.40841594956376504`
- satisfied

- Seller 総必要補償 \(R = 0.70749488195498\)
- Buyer 総支払と Seller 総補償は一致する
- 予測余剰 \(G-R\) の保存監査値は `0.8977804229533566`（`tvt_mp_transaction_audit.csv` の `surplus`）

**検証手順の区別。** 最初に補償額から VOT を逆算した確認は、独立検証として不十分であった。その後、CSV 保存 VOT 原値から独立に再計算し PASS した。本節では、**最終的な独立検証を正式な根拠**とする。

#### 23.2.4 順位・FIFO

**位置付け:** 保存監査で確認した事実。原因追跡は未実施。

同一 inlink の組:

- `h_1_4_5`: `veh_1582:7`、`veh_2263:3`
- `v_2_1_5`: `veh_1354:8`、`veh_2562:2`

保存監査では同一 inlink FIFO 違反なし。6 Visit とも `same_inlink_fifo_preserved=True`。取引監査は `fifo_inspection_passed=True`、`fifo_violation_count=0`。

保存 Visit 監査の Node 通過順位:

- `veh_1354:8`: `assigned_rank=472`、`actual_node_passage_rank=471`
- `veh_2315:2`: `assigned_rank=471`、`actual_node_passage_rank=472`

一部 Seller の実際通過順位の入れ替わりについて、物理制約による許容変化かどうかの原因追跡は**未実施**である。`veh_2315:2` の予測外 1秒遅延の原因も**未確認**である。これらを解明済みと書かない。今回の経済計算 PASS と、物理的な順位変化の原因解明は別である。

### 23.3 VOT 上位・下位階層の AWT・AWWT 比較

**位置付け:** 保存車両 CSV からの計算結果。単一 seed の観測であり、一般化しない。

定義:

- **AWT** = OD 基準待ち時間の算術平均（秒）。車両列は `od_based_waiting_time_s`
- **AWWT** = true VOT \(\times\) OD 基準待ち時間の算術平均。車両列は `weighted_od_based_waiting_time`。単位は価値単位（§22.2）
- 改善幅 = FCFS \(-\) TVT-MP。正なら TVT-MP で改善
- 中央値: 偶数個の場合は中央 2 値の算術平均
- 次の 2 種類を区別する。(1) FCFS と TVT-MP **それぞれの中央値の差**。(2) **同一車両**の FCFS\(-\)TVT-MP 改善幅の中央値
- **VOT 加重待ち時間の中央値**は、各車両の true VOT \(\times\) OD 基準待ち時間の中央値であり、通常の平均 AWWT とは異なる統計量である

再計算手順:

1. 両方式の `network_wide_waiting_time_vehicles.csv` を `vehicle_name` で対応させる
2. `true_vot_per_second` で 3,000 台を順位付けし、百分率で上位 1% は 30 台、上位 5% は 150 台、上位 10% は 300 台、下位 10% は 300 台を選ぶ。**上位 1%・5%・10%:** true VOT の降順、同値なら `vehicle_name` 昇順。**下位 10%:** true VOT の昇順、同値なら `vehicle_name` 昇順
3. 参加／非参加は TVT-MP 側の `method_specific_participation_status`（または `vehicle_vot.csv` の `participates_in_order_exchange`）で分ける。FCFS の比較用コホートは `evaluation_cohort`
4. 同一車両の待ち時間差を取る

実経路基準待ち時間は `route_conditional_waiting_time_s`、迂回時間は `detour_time_s`。分解は **OD 基準待ち時間 = 実経路基準待ち時間 + 迂回時間**。

#### 23.3.1 上位 1%（全 30 台）

AWT 平均: FCFS 366.300、TVT-MP 359.433、改善 +6.867

AWWT 平均: FCFS 7213.151、TVT-MP 7063.925、改善 +149.226

AWT 中央値: FCFS 371.500、TVT-MP 359.500、中央値差 +12.000。同一車両改善中央値 \(-4.500\)

VOT 加重待ち時間中央値: FCFS 6568.137、TVT-MP 6109.970、中央値差 +458.168。同一車両加重改善中央値 \(-90.823\)

改善 14 台、悪化 16 台。

#### 23.3.2 上位 1%（参加 26 台）

AWT 平均 374.115→362.538、改善 +11.577

AWWT 平均 7067.210→7126.323、改善 \(-59.113\)

AWT 中央値 384.500→373.500、差 +11.000。同一車両改善中央値 \(-4.500\)

VOT 加重待ち時間中央値 6568.137→6109.970、差 +458.168。同一車両加重改善中央値 \(-90.823\)

改善 12 台、悪化 14 台。

悪化: 100秒超 7台、30〜100秒 3台、10〜30秒 2台、0〜10秒 2台

改善: 100秒超 5台、30〜100秒 5台、10〜30秒 2台、0〜10秒 0台

#### 23.3.3 上位 1%（非参加 4 台）

AWT 平均 315.500→339.250、改善 \(-23.750\)

AWWT 平均 8161.768→6658.339、改善 +1503.430

AWT 中央値 264.000→219.500、差 +44.500。同一車両改善中央値 +19.500

VOT 加重待ち時間中央値 7904.411→6110.101、差 +1794.310。同一車両加重改善中央値 +2532.411

#### 23.3.4 上位 5%（全 150 台）

AWT 平均 443.973→357.660、改善 +86.313

AWWT 平均 3547.681→3105.035、改善 +442.646

AWT 中央値 430.000→339.000、差 +91.000。同一車両改善中央値 +57.000

VOT 加重待ち時間中央値 2681.437→2028.372、差 +653.064。同一車両加重改善中央値 +429.179

改善 94 台、悪化 56 台。

#### 23.3.5 上位 5%（参加 126 台）

AWT 平均 436.119→349.286、改善 +86.833

AWWT 平均 3523.535→3102.590、改善 +420.945

AWT 中央値 420.000→339.000、差 +81.000。同一車両改善中央値 +57.000

VOT 加重待ち時間中央値 2633.767→2028.372、差 +605.395。同一車両加重改善中央値 +434.228

改善 80 台、悪化 46 台。

#### 23.3.6 上位 5%（非参加 24 台）

AWT 平均 485.208→401.625、改善 +83.583

AWWT 平均 3674.450→3117.871、改善 +556.579

AWT 中央値 535.500→327.000、差 +208.500。同一車両改善中央値 +48.000

VOT 加重待ち時間中央値 2766.926→2301.006、差 +465.921。同一車両加重改善中央値 +232.280

#### 23.3.7 上位 10%（全 300 台）

AWT 平均 462.433→381.727、改善 +80.707

AWWT 平均 2440.739→2120.503、改善 +320.236

AWT 中央値 460.000→356.000、差 +104.000。同一車両改善中央値 +64.500

VOT 加重待ち時間中央値 1739.941→1400.622、差 +339.319。同一車両加重改善中央値 +251.815

改善 188 台、悪化 111 台、不変 1 台。

#### 23.3.8 上位 10%（参加 247 台）

AWT 平均 457.429→372.113、改善 +85.316

AWWT 平均 2450.072→2129.211、改善 +320.860

AWT 中央値 448.000→347.000、差 +101.000。同一車両改善中央値 +68.000

VOT 加重待ち時間中央値 1727.185→1372.209、差 +354.976。同一車両加重改善中央値 +267.935

改善 157 台、悪化 89 台、不変 1 台。

#### 23.3.9 上位 10%（非参加 53 台）

AWT 平均 485.755→426.528、改善 +59.226

AWWT 平均 2397.244→2079.920、改善 +317.324

AWT 中央値 534.000→455.000、差 +79.000。同一車両改善中央値 +34.000

VOT 加重待ち時間中央値 1750.619→1445.232、差 +305.387。同一車両加重改善中央値 +85.984

#### 23.3.10 下位 10%（全 300 台）

平均 VOT 0.026091908409196486。VOT 範囲 0.0014497770595775922〜0.04459210527627246

AWT 平均 451.237→379.697、改善 +71.540

AWWT 平均 12.046→10.079、改善 +1.967

AWT 中央値 473.000→363.000、差 +110.000。同一車両改善中央値 +51.500

VOT 加重待ち時間中央値 9.623→7.883、差 +1.740。同一車両加重改善中央値 +0.965

改善 192 台、悪化 107 台、不変 1 台。

実経路基準平均改善 +73.460秒。迂回時間平均改善 \(-1.920\)秒。

#### 23.3.11 下位 10%（参加 237 台）

AWT 平均 439.498→374.713、改善 +64.785

AWWT 平均 11.697→9.896、改善 +1.801

AWT 中央値 461.000→363.000、差 +98.000。同一車両改善中央値 +54.000

VOT 加重待ち時間中央値 9.553→7.822、差 +1.731。同一車両加重改善中央値 +0.971

改善 151 台、悪化 85 台、不変 1 台。

実経路基準平均改善 +68.025秒。迂回時間平均改善 \(-3.241\)秒。

#### 23.3.12 下位 10%（非参加 63 台）

AWT 平均 495.397→398.444、改善 +96.952

AWWT 平均 13.360→10.768、改善 +2.592

AWT 中央値 493.000→358.000、差 +135.000。同一車両改善中央値 +33.000

VOT 加重待ち時間中央値 9.692→8.635、差 +1.057。同一車両加重改善中央値 +0.714

改善 41 台、悪化 22 台。

実経路基準平均改善 +93.905秒。迂回時間平均改善 +3.048秒。

### 23.4 高 VOT 車両の極端な改善・悪化

**位置付け:** 保存車両 CSV の個別値と分解。ネットワーク全体の経路・交通状態を含む差であり、TVT 取引単独の直接効果ではない。

`veh_1503`:

- VOT 23.848274387559716
- FCFS OD 待ち 481秒、TVT-MP OD 待ち 915秒
- 434秒悪化
- VOT 加重改善 \(-10350.151084200917\)
- 実経路基準待ち 457→843秒、386秒悪化
- 迂回時間 24→72秒、48秒悪化
- 434秒悪化のうち約 **88.9%** は実経路基準待ち時間の増加

`veh_1408`:

- VOT 39.77987346977433
- FCFS OD 待ち 491秒、TVT-MP OD 待ち 193秒
- 298秒改善
- VOT 加重改善 +11854.40229399275
- 実経路基準待ち 467→169秒、298秒改善
- 迂回時間 24→24秒、変化なし

両車両の分解式:

**OD 基準待ち時間 = 実経路基準待ち時間 + 迂回時間**

保存値からの分解検証 **PASS**。

### 23.5 VOT 上位 10%・下位 10% の Buyer／Seller 役割選別

**位置付け:** 正式台帳の集計。役割選別とネットワーク全体の交通効率は別々に評価する。

正式取引台帳: `tvt_mp_transactions.csv`  
正式 Visit 台帳: `tvt_mp_visits.csv`

- 正式取引 **5886** 件。Visit 側対応取引 **5886** 件
- Buyer Visit **7032** 件。Seller Visit **8911** 件。Buyer／Seller 合計 **15943** 件
- Visit 全行 **17155** 件。Visit 重複 **0** 件
- 取引集合が完全一致。取引ごとの Buyer／Seller 件数が完全一致

**FORMAL TRANSACTION-VISIT CONSISTENCY: PASS。**

整合確認の方法:

1. 取引キーは次の 4 列: `scenario_name`、`tvt_decision_timestep`、`node_name`、`buyers_sorted`。正式取引台帳 `tvt_mp_transactions.csv` と Visit 台帳 `tvt_mp_visits.csv` で同じ 4 列を使用する
2. 取引集合の差が空であること（取引集合の完全一致）
3. 各取引について、Visit 側の Buyer／Seller 件数が `buyer_visit_count`／`seller_visit_count` と一致すること
4. Visit 重複確認キーは、上記 4 列に `vehicle_name` と `visit_id` を加えた 6 列である。重複が 0 であること

役割選別の定義:

- Buyer 優勢 = Buyer 回数 \(>\) Seller 回数
- Seller 優勢 = Seller 回数 \(>\) Buyer 回数
- 均衡 = Buyer 回数と Seller 回数が同じで 1 回以上
- 取引なし = Buyer 回数と Seller 回数がともに 0
- 同一車両の異なる Node・時刻の Visit は別々に数える
- VOT 上位・下位の取引なし車両には、TVT-MP 非参加車両も含まれる

**上位 10%（300 台）**

- Buyer 延べ 1337 回。Seller 延べ 158 回
- Buyer 優勢 235 台。Seller 優勢 4 台。均衡 7 台。取引なし 54 台
- 取引経験 246 台。取引経験車両中 Buyer 優勢 **95.5%**

**下位 10%（300 台）**

- Buyer 延べ 95 回。Seller 延べ 1569 回
- Buyer 優勢 1 台。Seller 優勢 233 台。均衡 2 台。取引なし 64 台
- 取引経験 236 台。取引経験車両中 Seller 優勢 **98.7%**

### 23.6 研究上の解釈

**位置付け:** 観測と解釈上の留保を分ける。

**確認済みの観測**

1. 高 VOT 車両は Buyer 優勢、低 VOT 車両は Seller 優勢という明確な傾向がある
2. 上位 10% と下位 10% の平均 AWT 改善はそれぞれ 80.707秒、71.540秒。差は 9.167秒
3. 上位 1% では同一車両改善幅の中央値が負。上位 5%・10% では正
4. ネットワーク全体の AWT には、経路選択・通過タイミング・混雑状態が大きく関係する
5. 最大当事者数取引では、保存 VOT 原値による Buyer・Seller 経済計算が PASS した

**解釈上の留保**

- VOT 選別は局所取引上の役割に直接反映される
- ネットワーク全体の AWT 改善を各車両に保証するものではない
- 交差点ごとの数秒の順位調整が、複数交差点で 10〜30秒程度の差になるという説明は**概算仮説**である
- 上位 10% と下位 10% の AWT 改善差 9.167秒を、取引の直接効果と断定しない
- 経路選択と混雑状態は TVT-MP の導入によっても変わり得る
- 単一 traffic seed の結果を一般化しない
- Buyer／Seller の役割選別と、ネットワーク全体の交通効率を別々に評価する

### 23.7 未解明事項と今後の作業

次を未解明・未確定として維持する。解明済みと記録しない。

- T=919 最大当事者数取引における、Seller の実際通過順位入れ替わりの物理的原因
- `veh_2315:2` の予測外 1秒遅延の原因
- 個々の大幅な AWT 悪化に対する、経路選択・混雑状態・取引効果の厳密な因果分解
- 当該取引が正式出力全体で当事者数最大であることの抽出根拠
- DUO 50秒の正式標準採用
- signalized UXsim の参考比較条件の最終確定
- 実装単位11に当初列挙した FCFS 比遅延の p90／p95／p99／最大、120秒超・180秒超

今回の個別取引・VOT 階層別分析は一区切りとする。10ケース正式出力の横断監査は既存 **§22** で記録済みである。その結果と今回の追加検証を区別する。今後は BATCH 改修・比較研究へ進む方針を維持する。

### 23.8 Git 状態

本メモ更新では Git を操作していない。Git 状態を推測して記載しない。§22.9 と同じく、3,000台正式監査 runner 10本および本メモ2巻の追記の Git 保存状態は**未確認**である。現在の HEAD が `a7093d2` のままであるとは断定しない。別件の `research_scripts/route_choice_rng_diagnostic.py` には触れない。

### 23.9 本節追記で変更しなかった範囲

production、runner、test、研究 output、§22 の横断監査結果、既存の歴史的本文は変更していない。§22 の「VOT 層別は未記録」は横断監査時点の記録として残し、最新参照先を追記した。

