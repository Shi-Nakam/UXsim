# ORDER_EXCHANGE_PROGRESS_5

本ファイルは TVT-MP 研究の進捗記録 **第5巻** である。

作成日: 2026-12-14

第4巻 `ORDER_EXCHANGE_PROGRESS_4.md` は歴史的記録として維持する。本文は削除しない。即時Uターン禁止の実装着手前の記録は第4巻 **§21.9.42** である。実装単位1〜9の最新状態は本巻と、詳細設計 `ORDER_EXCHANGE_TIME_VALUE_TRANSACTION_DESIGN_NOTES_6.md` を参照する。

第5巻詳細設計 §32.41.15 の「実装未着手」は 2026-12-09 時点の記述である。現在の実装状態ではない。本巻 **2026-12-14 初版**の「実装単位10未着手」も、当時の記録として維持する（§2 表の脚注、第6巻 §13.1）。

## 1. 現在地

即時Uターン禁止改修は、第5巻 §32.41.14 の11実装単位のうち **実装単位1〜10まで完了**（単位10は**新規 runner 作成・軽量検証**。3,000台 simulation **未実行**）である。**実装単位11**（新規 scenario での再実験・正式監査）は未着手である。

読み取り専用**反証レビュー**、baseline／Candidate **進路・到着時刻差**の記録、追加 test **A〜D**（4 passed）まで実施した。詳細は第6巻 §6.6・§15〜§17。

最新の技術記録は `ORDER_EXCHANGE_TIME_VALUE_TRANSACTION_DESIGN_NOTES_6.md` である。

次に行う作業は §7。**実装単位11の前**に、Candidate 局所 World の対象 Node 全通過先を Link identity で直接監査する追加 test の検討・実装を置く。Git add、commit、push は本追記時点でも未実施の記録が残る場合がある（§4）。

## 2. 実装単位1〜9の状態

| 単位 | 内容 | 状態 |
|------|------|------|
| 1 | Node 属性と共通判定 `is_immediate_u_turn` | 完了 |
| 2 | `route_next_link_choice` | 完了 |
| 3 | 共通判定・選択・合法0件・RNG・copy の単体test | 完了 |
| 4 | Candidate 保存済み進路 | 完了 |
| 5 | Candidate unbound 仮進路 | 完了 |
| 6 | BATCH Level 2 固定進路（Case E 接続済み） | 完了 |
| 7 | BATCH Level 2 仮進路（Case E 接続済み） | 完了 |
| 8 | 最終 transfer 防御（6経路） | 完了 |
| 9 | 方式別小規模統合test | 完了。§6 の未確認が残る |
| 10 | 新規 runner、内部36 Node 禁止、外部24 OD は対象外 | **完了（runner 3本・軽量検証）。simulation 未実行**（第6巻 §13.1） |
| 11 | 新規 scenario での再実験と比較 | 未着手 |

**履歴.** 単位10「未着手」は本巻初版（2026-12-14）時点の表である。

確定した実装上の要点は次である。

- 共通判定は Node object identity。禁止 False は従来どおり Uターン可。self-loop は対象外。平行する逆方向 Link はすべて禁止。
- 保存済み進路の禁止 Uターンは差し替えず停止する。
- 仮進路は除外後の合法集合だけで選ぶ。合法0件は fail-fast。
- 最終防御は第二の進路選択ではない。
- BATCH Level 2 の正式 mimic は星型のままである。Uターン判定は Case E（`mimic_to_real_link` で実 Link へ戻し、実 Node の `is_immediate_u_turn` を呼ぶ）。

詳細、関数名、6経路の対応表、Case E の引継ぎ、kind B の区別は第6巻 §5〜§9 に書く。

## 3. 最新 test 結果

利用者 Terminal で、即時Uターン禁止の専用・統合 test（実装単位1〜9相当）は次である。

- **81 passed in 16.86s**
- `git diff --check` の exit code は 0

81件は、即時Uターン禁止の専用 test と方式別統合 test である。リポジトリ全 test は未実行である。**81件合格を全 production 経路の保証と扱わない**（第6巻 §15）。

**追加（formal route fallback と Uターン）。**

- ファイル: `tests/test_tvt_mp_candidate_formal_route_fallback_u_turn.py`
- **4 passed in 1.36s**（A: 合法 formal fallback 新規到着、B: 禁止 formal で停止・主要状態復元、C: passage 優先、D: live 進路が past formal に拘束されない）
- Copilot が test 原典を独立確認済み
- 限界: D は baseline fork 統合ではない。A／B は baseline／Candidate 到着時刻差の再現ではない（第6巻 §17）

新規 test ファイルは**10件**である。一覧は第6巻 §10。

特に区別する test:

``tests/test_batch_level_2_mimic_u_turn_setting.py`` の ``test_level_2_api_contract_kind_b_excludes_prohibited_u_turn``

これは未到着車両を service queue 先頭へ手動登録し、Level 2 推定 API を直接呼ぶ **API 内部契約** である。通常の `transfer_batch` は queue 先頭が未到着だと新規形成を止める。したがってこの test は、通常 BATCH 形成からその snapshot で Level 2 が起動することの検証ではない。

通常形成から kind B を Level 2 に載せる条件付き構成（到着済み先頭、後続の未到着、別 trigger、先行通過の clearance、`batch_size>=2`）は原典調査済みである。その統合 test は未作成・未実行である。

## 4. Git 状態

今回、Git status、diff の再取得、add、commit、push は行っていない。

利用者が指定した、即時Uターン禁止に属する未コミット production は次である。

- `uxsim/uxsim.py`
- `uxsim/order_control_tvt_mp_candidate_local_vehicle_advance.py`
- `uxsim/order_control_tvt_mp_candidate_unbound_fcfs_transfer.py`
- `uxsim/order_control_tvt_mp_candidate_binding_transfer.py`
- `uxsim/order_control_batch_level_2_reference.py`

未コミットの新規 test は次である。

- `tests/test_immediate_u_turn_prohibition.py`
- `tests/test_tvt_mp_candidate_saved_route_u_turn_prohibition.py`
- `tests/test_tvt_mp_candidate_unbound_route_u_turn_prohibition.py`
- `tests/test_batch_level_2_fixed_route_u_turn_prohibition.py`
- `tests/test_batch_level_2_provisional_route_u_turn_prohibition.py`
- `tests/test_batch_level_2_mimic_u_turn_setting.py`
- `tests/test_final_transfer_u_turn_defense.py`
- `tests/test_immediate_u_turn_integration.py`
- `tests/test_tvt_mp_candidate_u_turn_integration.py`
- `tests/test_tvt_mp_candidate_formal_route_fallback_u_turn.py`

**実装単位10の runner（未コミットの記録）。** production・既存 runner・既存 output は変更していない。

- `research_scripts/run_fcfs_6x6_grid_3000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn.py`
- `research_scripts/run_tvt_mp_6x6_grid_3000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn.py`
- `research_scripts/run_signalized_uxsim_6x6_grid_3000_vehicle_common_seed_rng_prohibit_immediate_u_turn.py`

別件の既存変更 `research_scripts/route_choice_rng_diagnostic.py` は、今回の即時Uターン禁止作業に含めない。進捗第4巻 §22.8 でも、先行研究メモとは別の tracked 変更として記録されている。

branch 名と HEAD は、今回再確認していない。最後に進捗第4巻 §22.8 へ書いた位置は branch `feature/common-seed-rng-foundation`、HEAD `aea2a95e91613ee7eef285bfc99d1a7fc86f38dc` である。それ以降に commit したかは、本巻作成時には見ていない。

文書として今回新規または末尾追記したファイルは次である。

- `ORDER_EXCHANGE_TIME_VALUE_TRANSACTION_DESIGN_NOTES_6.md`（新規）
- `ORDER_EXCHANGE_PROGRESS_5.md`（新規）
- `ORDER_EXCHANGE_TIME_VALUE_TRANSACTION_DESIGN_NOTES_5.md`（末尾の参照案内のみ）
- `ORDER_EXCHANGE_PROGRESS_4.md`（末尾の参照案内のみ）

## 5. 確定事項

- 即時Uターン禁止は修正必須である（第5巻 §32.40〜§32.41）。実装単位1〜10（runner まで）はそれに沿っている。Candidate binding の formal fallback 契約は第6巻 §6.6。
- 共通判定は `Node.is_immediate_u_turn`。禁止 False、self-loop 除外、平行 Link は第6巻 §5。
- 最終防御の6経路は第6巻 §8。
- BATCH Level 2 の星型 mimic では mimic Node identity では実 Uターンを判定できない。Case E を採用し、星型構造は維持した。第6巻 §7。
- 正式 mimic の対応表欠落は `RuntimeError`。手製 World 単体 test は optional 引数で互換を維持した。
- 方式別統合で、標準、signalized（offset 59 の赤待機後通過）、FCFS、BATCH service、TVT-MP 実 World、baseline fork、Candidate 局所（研究出力上の passage 時刻）、禁止 False の後方互換を確認した。
- 専用・統合 test 81件は合格。formal fallback 追加4件も合格。`git diff --check` は 0（81件実行時）。
- 研究**標準は 3,000 台**。2,000 台は補助。TVT-MP 標準参加率 80%。DUO 50秒検討と即時 Uターン発見は別問題であり、**禁止改修は 50秒不採用を意味しない**（第6巻 §14）。
- BATCH も禁止対象だが、標準 3 方式 runner には BATCH を含めていない（BATCH 本体は今後改修予定）。
- 実装単位10: 禁止版 runner 3本、内部36 True／外部24 False、py_compile・static validation PASS（第6巻 §13.1）。**simulation・即時Uターン0件監査は未実施**。
- 反証レビュー: 標準3方式で silent bypass は未発見。全経路証明ではない（第6巻 §15）。
- baseline horizon 内未到着でも Candidate で同 horizon 内到着し得る可能性を撤回前結論から訂正（第6巻 §16）。実トレース確認は未実施。

## 6. 未確認事項

- Candidate 局所 World 内の全 Link 通過先の直接監査は未実施。統合 test は研究 visit の `candidate_passage_timestep` と予測進路名、および実 World の旅行ログまでである。
- kind B を通常 `transfer_batch` から Level 2 へ載せる統合 test は未実施。現行 test は API 内部契約である。
- 正式星型 mimic への self-loop 構築は、既存の Link 名再利用制約のため未解決。判定自体は実 Node の共通判定へ委譲済み。
- `diagnostics` の古い Level 2 複製は未変更。
- リポジトリ全 test は未実行。
- 監査 JSON の正式キー名は未作成（第5巻 §32.41.16）。
- DUO 更新 **50秒**の最終評価は保留のまま（第5巻 §32.40）。
- **3,000台禁止版 runner の simulation 実走行**。
- **即時 Uターン 0 件の正式監査**（新規 output）。
- **実装単位11**の正式監査・再実験・比較。
- **baseline と Candidate の到着時刻差**の実交通トレースによる発生確認。
- Git の branch / HEAD は本巻作成時に再確認していない（commit 未実施の記録は §4）。

## 7. 次に行う作業

1. **Git 保存。** 今回の研究メモ2ファイル（本巻・詳細設計第6巻）、実装単位10の新規 runner 3本、追加 test 1本（`tests/test_tvt_mp_candidate_formal_route_fallback_u_turn.py`）を commit・push する。別件の `research_scripts/route_choice_rng_diagnostic.py` は**含めない**。
2. Candidate 局所 World で、対象 Node の**全 inlink→outlink 通過**を **Link object identity** で直接監査する追加 test を検討・実装する。**Node 通過**と **outlink 境界での車両除去**を区別する。
3. **実装単位11。** 新規 scenario の simulation を実行し新規 output を生成したうえで、第6巻 §13.2 の指標について正式監査・再実験・比較を行う。既存600秒・50秒 output は変更しない。禁止版 3,000台 runner の実走行はここで行う想定である。

**履歴（本巻初版 §7）。** 当時の次作業は実装単位10の runner 作成であった。それは完了した（§1・第6巻 §13.1）。初版の「単位10の前に局所 World 全通過先監査を必須ゲートにしない」方針は維持する（上記 2 と独立に、kind B 通常形成到達 test 等は §6 の未確認のとおり必須ゲートにしない）。

## 8. 詳細設計第6巻への参照

実装の関数、Case E の経路、最終防御6経路、test の確認範囲、修正履歴の原因は `ORDER_EXCHANGE_TIME_VALUE_TRANSACTION_DESIGN_NOTES_6.md` を読む。

設計契約の原文は第5巻 §32.41 を読む。第6巻は第5巻の本文を置き換えない。

## 9. 旧進捗第4巻との関係

第4巻は、TVT-MP の実験・診断・文献メモ、および即時Uターン発見から実装着手前（§21.9.42）までの進捗である。

第4巻の「実装未着手」「次は実装単位1」は当時の再開地点である。本巻初版時点の再開地点は実装単位10であった。現在の再開地点は本巻 **§7**（局所 World 通過先直接監査 test → **実装単位11**）である。

文献調査へ戻るときは第4巻 §22 と、対応する文献正本を読む。即時Uターンの実装へ戻るときは本巻と第6巻を読む。
