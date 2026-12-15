# ORDER_EXCHANGE_PROGRESS_5

本ファイルは TVT-MP 研究の進捗記録 **第5巻** である。

作成日: 2026-12-14

第4巻 `ORDER_EXCHANGE_PROGRESS_4.md` は歴史的記録として維持する。本文は削除しない。即時Uターン禁止の実装着手前の記録は第4巻 **§21.9.42** である。実装単位1〜9の最新状態は本巻と、詳細設計 `ORDER_EXCHANGE_TIME_VALUE_TRANSACTION_DESIGN_NOTES_6.md` を参照する。

第5巻詳細設計 §32.41.15 の「実装未着手」は 2026-12-09 時点の記述である。現在の実装状態ではない。本巻 **2026-12-14 初版**の「実装単位10未着手」も、当時の記録として維持する（§2 表の脚注、第6巻 §13.1）。

## 1. 現在地

即時Uターン禁止改修は、第5巻 §32.41.14 の11実装単位のうち **実装単位1〜10まで完了**（単位10は**新規 runner 作成・軽量検証**。3,000台 simulation **未実行**）である。**実装単位11**（新規 scenario での再実験・正式監査）は未着手である。

読み取り専用**反証レビュー**、baseline／Candidate **進路・到着時刻差**の記録、追加 test **A〜D**（4 passed）、Candidate 局所 **transfer の Link identity 小規模直接監査**（1 passed）まで実施した。詳細は第6巻 §6.6・§10.5・§15〜§17。

最新の技術記録は `ORDER_EXCHANGE_TIME_VALUE_TRANSACTION_DESIGN_NOTES_6.md` である。

**Git（2026-12-16）。** branch `feature/common-seed-rng-foundation`、push 済み HEAD **`32fa619`**（runner 3本・formal fallback test・研究メモ前回更新を含む）。**未コミット**は identity 監査 test と研究メモ**本追記**のみ（§4・§7、計3ファイル）。

次に行う作業は §7（Git 保存のあと実装単位11準備）。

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

**Candidate 局所 transfer の Link object identity 直接監査（小規模）。**

- ファイル: `tests/test_tvt_mp_candidate_local_transfer_identity_audit.py`
- 関数: `test_candidate_local_transfers_keep_link_identity_and_exclude_immediate_u_turn`
- **1 passed in 16.74s**、exit code 0。`py_compile` PASS。Copilot が test 原典を独立確認済み
- 成功 transfer: binding 2（buyer・seller）、unbound 1、合計 3。禁止即時 Uターンの成功 transfer 0
- wrap 件数は `timestep_results` の binding / unbound 成功記録件数と一致（第6巻 §10.5）
- **全 Candidate・全条件の保証ではない**。実装単位11の正式監査は未着手

新規 test ファイルは**11件**である。一覧は第6巻 §10。

特に区別する test:

``tests/test_batch_level_2_mimic_u_turn_setting.py`` の ``test_level_2_api_contract_kind_b_excludes_prohibited_u_turn``

これは未到着車両を service queue 先頭へ手動登録し、Level 2 推定 API を直接呼ぶ **API 内部契約** である。通常の `transfer_batch` は queue 先頭が未到着だと新規形成を止める。したがってこの test は、通常 BATCH 形成からその snapshot で Level 2 が起動することの検証ではない。

通常形成から kind B を Level 2 に載せる条件付き構成（到着済み先頭、後続の未到着、別 trigger、先行通過の clearance、`batch_size>=2`）は原典調査済みである。その統合 test は未作成・未実行である。

## 4. Git 状態

**現在（2026-12-16）。** branch `feature/common-seed-rng-foundation`、push 済み HEAD **`32fa619`**。このコミットには次が含まれる。

- 3,000台標準3方式の即時Uターン禁止版 **runner 3本**（下記パス）
- `tests/test_tvt_mp_candidate_formal_route_fallback_u_turn.py`
- 研究メモ2巻の**前回更新**（詳細設計第6巻・進捗第5巻）

**未コミット（§7 の Git 保存対象は次の3ファイルのみ）。**

- `ORDER_EXCHANGE_TIME_VALUE_TRANSACTION_DESIGN_NOTES_6.md`（§10.5 等の本追記）
- `ORDER_EXCHANGE_PROGRESS_5.md`（本追記）
- `tests/test_tvt_mp_candidate_local_transfer_identity_audit.py`

今回のメモ更新作業では、add、commit、push はまだ行っていない。

**実装単位10の runner（`32fa619` に含まれる）。** production・既存 runner（非禁止版）・既存 output は変更していない。

- `research_scripts/run_fcfs_6x6_grid_3000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn.py`
- `research_scripts/run_tvt_mp_6x6_grid_3000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn.py`
- `research_scripts/run_signalized_uxsim_6x6_grid_3000_vehicle_common_seed_rng_prohibit_immediate_u_turn.py`

**歴史（本巻初版 §4）。** 当時は即時Uターン禁止の production 5ファイルと新規 test 9件を「未コミット」と記載した。実装単位1〜9の production・専用 test は **`1a978a6`** で保存・push 済み（第6巻 §4）。初版時点の HEAD 再確認は `aea2a95e…` までの記録である。

別件の既存変更 `research_scripts/route_choice_rng_diagnostic.py` は、今回の即時Uターン禁止作業に含めない。進捗第4巻 §22.8 でも、先行研究メモとは別の tracked 変更として記録されている。

**歴史（本巻初版 §4 末尾）。** 当時「HEAD 再確認していない」と記載した。最新の push 済み HEAD は上記 **`32fa619`** である（初版時の `aea2a95e…` より後）。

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
- 専用・統合 test 81件は合格。formal fallback 4件、Candidate 局所 identity 直接監査 1件も合格（各ファイル単独実行時）。`git diff --check` は 0（81件実行時）。
- Candidate 局所 World について、小規模十字路1回の局所計算で **transfer 引数の Link identity** を直接監査した（binding 2・unbound 1・禁止Uターン成功0）。網羅的直接監査の完了ではない（第6巻 §10.5・§12）。
- 研究**標準は 3,000 台**。2,000 台は補助。TVT-MP 標準参加率 80%。DUO 50秒検討と即時 Uターン発見は別問題であり、**禁止改修は 50秒不採用を意味しない**（第6巻 §14）。
- BATCH も禁止対象だが、標準 3 方式 runner には BATCH を含めていない（BATCH 本体は今後改修予定）。
- 実装単位10: 禁止版 runner 3本、内部36 True／外部24 False、py_compile・static validation PASS（第6巻 §13.1）。**simulation・即時Uターン0件監査は未実施**。
- 反証レビュー: 標準3方式で silent bypass は未発見。全経路証明ではない（第6巻 §15）。
- baseline horizon 内未到着でも Candidate で同 horizon 内到着し得る可能性を撤回前結論から訂正（第6巻 §16）。実トレース確認は未実施。

## 6. 未確認事項

- **Candidate 局所 World の網羅的直接監査は未完了。** **2026-12-16:** 小規模十字路で `_transfer_one_vehicle_like_uxsim` の成功 transfer を Link object identity で監査した（§3・第6巻 §10.5）。**歴史:** 初版から「直接監査は未実施」と記載していた。driver 統合 test（`test_tvt_mp_candidate_u_turn_integration`）は研究 visit の `candidate_passage_timestep` と予測進路名、および実 World の旅行ログまでである。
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
- push 済み HEAD は **`32fa619`**（§4）。未コミットは研究メモ本追記と identity test の **3ファイル**のみ。commit は §7 待ち。

## 7. 次に行う作業

1. **Git 保存（3ファイルのみ）。** `ORDER_EXCHANGE_TIME_VALUE_TRANSACTION_DESIGN_NOTES_6.md`、`ORDER_EXCHANGE_PROGRESS_5.md`、`tests/test_tvt_mp_candidate_local_transfer_identity_audit.py` を commit・push する。runner 3本と formal fallback test は **`32fa619` push 済み**のため対象外。別件の `research_scripts/route_choice_rng_diagnostic.py` は**含めない**。
2. **実装単位11**の正式監査・再実験の準備へ進む。新規 scenario の simulation で新規 output を生成し、第6巻 §13.2 の指標を監査・比較する。既存600秒・50秒 output と既存3,000台 runner（非禁止版 output）は変更しない。禁止版 3,000台 runner の実走行は単位11で行う想定である。

**履歴（本巻初版 §7）。** 当時の次作業は実装単位10の runner 作成であった（完了済み、第6巻 §13.1）。

**履歴（2026-12-16 直前の §7）。** その時点の次作業は、Candidate 局所 transfer の Link identity 直接監査 test の実装であった。**完了**（第6巻 §10.5）。初版の「単位11の前に局所 World 全通過先監査を必須ゲートにしない」方針は維持する（網羅監査は §6 に残す。kind B 通常形成到達 test 等も必須ゲートにしない）。

## 8. 詳細設計第6巻への参照

実装の関数、Case E の経路、最終防御6経路、test の確認範囲、修正履歴の原因は `ORDER_EXCHANGE_TIME_VALUE_TRANSACTION_DESIGN_NOTES_6.md` を読む。

設計契約の原文は第5巻 §32.41 を読む。第6巻は第5巻の本文を置き換えない。

## 9. 旧進捗第4巻との関係

第4巻は、TVT-MP の実験・診断・文献メモ、および即時Uターン発見から実装着手前（§21.9.42）までの進捗である。

第4巻の「実装未着手」「次は実装単位1」は当時の再開地点である。本巻初版時点の再開地点は実装単位10であった。現在の再開地点は本巻 **§7**（Git 保存 → **実装単位11** 準備・正式監査）である。

文献調査へ戻るときは第4巻 §22 と、対応する文献正本を読む。即時Uターンの実装へ戻るときは本巻と第6巻を読む。
