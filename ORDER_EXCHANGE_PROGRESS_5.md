# ORDER_EXCHANGE_PROGRESS_5

本ファイルは TVT-MP 研究の進捗記録 **第5巻** である。

作成日: 2026-12-14

第4巻 `ORDER_EXCHANGE_PROGRESS_4.md` は歴史的記録として維持する。本文は削除しない。即時Uターン禁止の実装着手前の記録は第4巻 **§21.9.42** である。実装単位1〜9の最新状態は本巻と、詳細設計 `ORDER_EXCHANGE_TIME_VALUE_TRANSACTION_DESIGN_NOTES_6.md` を参照する。

第5巻詳細設計 §32.41.15 の「実装未着手」は 2026-12-09 時点の記述である。現在の実装状態ではない。本巻 **2026-12-14 初版**の「実装単位10未着手」も、当時の記録として維持する（§2 表の脚注、第6巻 §13.1）。

## 1. 現在地

**歴史（2026-12-16〜2026-12-19）。** 即時Uターン禁止改修は、第5巻 §32.41.14 の11実装単位のうち **実装単位1〜10まで完了**（単位10は**3,000台禁止版 runner 作成・軽量検証**。当時は 3,000台 simulation **未実行**）と記録した。**実装単位11**の標準 **3,000台**正式監査・再実験は、当時**未完了**であった。

準備として実施した **2,000台・即時Uターン禁止**の予備検証は、FCFS／TVT-MP／signalized × DUO 600秒／50秒の **6ケースすべて完走・監査済み**である（第6巻 §13.2・§20）。**§10 は当時の6ケース記録として維持する。**

**歴史（2026-12-19 追記時点の最新）。** 6ケースのあとの追加検証、signalized UXsim の原因調査、今後の比較方針は本巻 **§11** と第6巻 **§21** に記録する。主要比較対象は FCFS・BATCH・TVT-MP とする。signalized UXsim は参考比較対象とする。原因調査は現段階で一区切りとし、追加診断を直近の必須作業にしない。**§11 は当時の追加検証と方針の記録として維持する。**

**歴史（2026-12-21 追記時点）。** 3,000台・即時Uターン禁止・DUO 600秒／50秒の **10ケース正式実験**と横断監査は本巻 **§12** と第6巻 **§22** に記録する。10ケースは完走・監査済みである。当時、実装単位11に当初列挙した遅延分位、120秒／180秒超、VOT 上位層などの追加比較は、本追記では未記録・未確認であると記録した。DUO 50秒の正式標準採用、signalized 参考比較条件、BATCH 本格改修、指数分布投入仕様は未確定・未着手のままである。

**歴史（2026-12-23 追記時点）。** 10ケース横断監査後の DUO 50秒 FCFS／TVT-MP 追加検証は本巻 **§13** と第6巻 **§23** に記録する。§12 の横断監査は再実行していない。VOT 上位1%・5%・10% と下位10% の比較、最大当事者数取引の独立経済計算、正式取引・Visit 整合は完了した。遅延分位、120秒／180秒超は引き続き未記録・未確認である。当時、DUO 50秒の正式標準採用、signalized 参考比較条件、BATCH 本格改修、指数分布投入仕様は未確定・未着手のままであると記録した。

**2026-12-25 追記（最新）。** 2026-12-23 までの新 BATCH 設計再検討は本巻 **§14**、詳細は BATCH メモ **§1H.30**、全体は第5巻 **§32.42** に記録する。形成契約の正本は BATCH メモ **§1H.28** のままである。新 BATCH は未実装である。現行 BATCH は変更せず保存する。最初の評価は全対象 Node を新 BATCH とする。到着前確定型、交差点別混合、混雑度切替、BATCH ベース TVT-MP は今回採用しない。DUO 50秒の正式標準採用、signalized 参考比較条件、指数分布投入仕様は未確定のままである。

**2,000台予備検証の最新状態:**

- **FCFS:** DUO 600秒 AWT 134.324秒、DUO 50秒 AWT 70.821秒。両ケース完走・内部即時Uターン 0・World／CSV 一致・正式出力成功
- **TVT-MP:** DUO 600秒 AWT 113.2935秒・取引成立 2112件、DUO 50秒 AWT 55.4795秒・取引成立 2513件。両ケース完走・FIFO 0・内部即時Uターン 0・監査一致・正式出力成功
- **signalized UXsim:** DUO 600秒 AWT 149.472秒、DUO 50秒 AWT 219.9755秒。両ケース完走・内部即時Uターン 0・監査一致・正式出力成功

**歴史（2026-12-17 追記時点）:** 当時は FCFS・signalized（DUO 600秒）完了、TVT-MP（DUO 600秒）を**実走行中・結果未確認**と記録した（§10.3 の歴史段落）。

研究**標準は 3,000台**。2,000台は短時間の予備検証である。2,000台結果を正式な 3,000台比較へ混入させない。DUO 600秒対50秒の**正式採用判断は未決**。即時Uターン禁止は50秒不採用を意味しない。単一 seed から一般的な方式間優劣を断定しない。

**3,000台・即時Uターン禁止の最新状態（2026-12-21）:** 10ケース完走・監査済み。主要 AWT は DUO 600秒で FCFS 544.1856666666666、TVT-MP 453.51166666666666、signalized 59 353.78833333333336。DUO 50秒では FCFS 453.105、TVT-MP 373.4413333333333、signalized 59 294.2343333333333。全方式・全信号で 50秒化により AWT が改善した。詳細は §12・第6巻 §22。

**追記（2026-12-23）:** DUO 50秒の FCFS／TVT-MP 追加検証の要約は §13、詳細は第6巻 §23。

**追記（2026-12-25）:** 新 BATCH 設計再検討の現在地は §14。形成規則は BATCH メモ §1H.28、今回の採否は §1H.30 と第5巻 §32.42。

**追記（2026-12-27、新BATCH）:** 新 BATCH 実装専用メモ `ORDER_EXCHANGE_NEW_BATCH_IMPLEMENTATION_NOTES.md` を新設した。現行 BATCH の同一 timestep 内再形成の小規模検証は本巻 **§17**、BATCH メモ **§1H.31**。新 BATCH は未実装である。文献調査の再開地点とは別である。

**追記（2027-01-02、新BATCH）:** 継続通過規則の test 専用試作による小規模実動作検証は本巻 **§21** に要約する。詳細は実装メモ **§14**、設計正本への最小追記は BATCH メモ **§1H.28.31**。新BATCH production は未実装である。

**追記（2026-12-25、文献）:** 先行研究の第二段階中間校正は本巻 **§15** に記録する。詳細正本は `ORDER_EXCHANGE_LITERATURE_FIRST_STAGE_SCORING_AND_POSITIONING.md` §25、要約は FRAMEWORK §5F。第三段階へは進まない。文献調査の再開地点と、実装・BATCH作業の再開地点は別である。

**追記（2026-12-26、文献）:** 先行研究の第1群精読完了および第1群節目（PDFなし横断整合）は本巻 **§16** に記録する。詳細正本は `ORDER_EXCHANGE_LITERATURE_FIRST_STAGE_SCORING_AND_POSITIONING.md` §26、要約は FRAMEWORK §5G。第三段階へは進まない。最終ポジショニングは確定しない。文献調査の再開地点と、実装・BATCH作業の再開地点は別である。

読み取り専用**反証レビュー**、baseline／Candidate **進路・到着時刻差**の記録、追加 test **A〜D**（4 passed）、Candidate 局所 **transfer の Link identity 小規模直接監査**（1 passed）まで実施済みである。詳細は第6巻 §6.6・§10.5・§15〜§17・§20。

最新の技術記録・詳細数値の正本は `ORDER_EXCHANGE_TIME_VALUE_TRANSACTION_DESIGN_NOTES_6.md` である。本巻は主要結果と再開地点の要約である。

**Git.** **歴史（2026-12-17）:** 当時の利用者指定の最新 push 済みコミットは **`e8e9059`** であった。当時、DUO 50秒禁止版 runner 3本は未確認と記録した。**歴史（2026-12-19、利用者指定）:** branch `feature/common-seed-rng-foundation`、確認済みの push 済みコミットは **`de7aadc`**。2,000台・DUO 50秒禁止版 runner 3本は同コミットで保存・push 済み（§4・第6巻 §21.13）。過去の **`e8e9059`** は歴史的なコミットとして扱う。診断スクリプト、複数 traffic seed runner、信号周期変更 runner などは未確認。**追記（独立レビュー反映、2026-12-21）:** 本メモ更新では Git を操作していない。本チャットの Terminal 原典で push 成功済みコミット **`a7093d2`**（同上 branch、push 後ローカル HEAD とリモート HEAD 一致）を確認した。**現在の HEAD が `a7093d2` のままであるとは断定しない。** 3,000台正式監査 runner 10本と本メモ2巻の追記の Git 保存状態は未確認。歴史記録の push 済み HEAD **`32fa619`** はそれ以前の状態である（§4・第6巻 §20.1・§21.13）。

次に行う作業は §7。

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
| 10 | 新規 runner、内部36 Node 禁止、外部24 OD は対象外 | **完了（3,000台 runner 3本・軽量検証）。3,000台 simulation 未実行**（第6巻 §13.1） |
| 11 | 新規 scenario での再実験と比較 | **3,000台正式は未完了。** 2,000台予備検証6ケース（FCFS／TVT-MP／signalized × DUO 600秒／50秒）は完走・監査済み（第6巻 §13.2・§20） |

**履歴.** 単位10「未着手」は本巻初版（2026-12-14）時点の表である。単位11「未着手」は 2026-12-16 までの表である。**追記（2026-12-21）:** 単位10の「3,000台 simulation 未実行」および単位11の「3,000台正式は未完了」は歴史である。10ケース正式実験と横断監査は §12・第6巻 §22。単位11に当初列挙した遅延分位・VOT 層別などの追加比較は未記録・未確認のまま残す。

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

**歴史（2026-12-16）。** branch `feature/common-seed-rng-foundation`、push 済み HEAD **`32fa619`**。このコミットには次が含まれる、と記録した。

- 3,000台標準3方式の即時Uターン禁止版 **runner 3本**（下記パス）
- `tests/test_tvt_mp_candidate_formal_route_fallback_u_turn.py`
- 研究メモ2巻の**前回更新**（詳細設計第6巻・進捗第5巻）

当時の未コミットは次の3ファイルのみ、と記録した。

- `ORDER_EXCHANGE_TIME_VALUE_TRANSACTION_DESIGN_NOTES_6.md`（§10.5 等）
- `ORDER_EXCHANGE_PROGRESS_5.md`
- `tests/test_tvt_mp_candidate_local_transfer_identity_audit.py`

**実装単位10の 3,000台 runner（`32fa619` に含まれる）。** production・既存 runner（非禁止版）・既存 output は変更していない。

- `research_scripts/run_fcfs_6x6_grid_3000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn.py`
- `research_scripts/run_tvt_mp_6x6_grid_3000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn.py`
- `research_scripts/run_signalized_uxsim_6x6_grid_3000_vehicle_common_seed_rng_prohibit_immediate_u_turn.py`

**追記（2026-12-17）。** 当時、本メモ更新では Git を確認・操作していないと記録した。上記以降に追加された主な作業ファイルは次である、と書いた（第6巻 §20.1）。

- `research_scripts/audit_immediate_u_turn_common.py`
- `research_scripts/run_fcfs_6x6_grid_2000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn.py`
- `research_scripts/run_signalized_uxsim_6x6_grid_2000_vehicle_common_seed_rng_prohibit_immediate_u_turn.py`
- `research_scripts/run_tvt_mp_6x6_grid_2000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn.py`
- `tests/test_immediate_u_turn_common_audit.py`
- `tests/test_fcfs_2000_immediate_u_turn_audit_output.py`
- 研究メモ2巻の当時の追記

**歴史（2026-12-17 の Git 基準）。** 当時の利用者指定では、branch `feature/common-seed-rng-foundation`、最新 push 済みコミット **`e8e9059`**。上記の DUO 600秒禁止版 runner・共通監査・関連 test・前回までの研究メモを含む、と記録した。

**Git基準（歴史・利用者指定、2026-12-19）。** branch `feature/common-seed-rng-foundation`、確認済みの push 済みコミット **`de7aadc`**。過去の **`e8e9059`** は歴史的なコミットとして扱う。

**追記（独立レビュー反映、2026-12-21）。** 本チャットの Terminal 原典で、branch `feature/common-seed-rng-foundation` の push 成功済みコミット **`a7093d2`** を確認した。push 後、ローカル HEAD とリモート HEAD は **`a7093d2`** で一致した。**現在の HEAD が `a7093d2` のままであるとは断定しない。** **本メモ更新では Git を操作していない。** Git 状態を推測して記載しない。

**2,000台・DUO 50秒禁止版 runner（`de7aadc` で保存・push 済み）:**

- `research_scripts/run_fcfs_6x6_grid_2000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn_duo_update_50s.py`
- `research_scripts/run_signalized_uxsim_6x6_grid_2000_vehicle_common_seed_rng_prohibit_immediate_u_turn_duo_update_50s.py`
- `research_scripts/run_tvt_mp_6x6_grid_2000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn_duo_update_50s.py`

**歴史（2026-12-17〜§4 直前まで）:** 上記3本は「Git 保存対象として未確認」と記録されていた。これは当時の状態であり、現在の未保存を意味しない。

**別途確認するまで未確認（`de7aadc` および `a7093d2` に含まれると推測しない）:** 診断スクリプト、複数 traffic seed runner、信号周期変更 runner、3,000台正式監査 runner 10本、本メモ2巻の §21 以降の追記。

別件の既存変更 `research_scripts/route_choice_rng_diagnostic.py` は、今回の即時Uターン禁止作業に含めない。進捗第4巻 §22.8 でも、先行研究メモとは別の tracked 変更として記録されている。

**歴史（本巻初版 §4）。** 当時は即時Uターン禁止の production 5ファイルと新規 test 9件を「未コミット」と記載した。実装単位1〜9の production・専用 test は **`1a978a6`** で保存・push 済み（第6巻 §4）。初版時点の HEAD 再確認は `aea2a95e…` までの記録である。

**歴史（本巻初版 §4 末尾／文書一覧）。** 初版で新規または末尾追記したファイルとして、詳細設計第6巻・本巻の新規、第5巻詳細設計・進捗第4巻の末尾参照案内を記録した。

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
- 実装単位10: 3,000台禁止版 runner 3本、内部36 True／外部24 False、py_compile・static validation PASS（第6巻 §13.1）。**歴史:** 単位10完了時点では「3,000台 simulation・即時Uターン0件監査は未実施」と記録した。**追記（2026-12-21）:** 10ケースの実走行と内部即時Uターン 0 件監査は §12・第6巻 §22。
- **2,000台・即時Uターン禁止予備検証（第6巻 §20）:** FCFS／TVT-MP／signalized × DUO 600秒／50秒の **6ケースすべて**完走・内部即時Uターン 0・World／CSV 一致・正式出力成功まで検証済み。詳細は §10・第6巻 §20.2〜§20.8。
- 反証レビュー: 標準3方式で silent bypass は未発見。全経路証明ではない（第6巻 §15）。
- baseline horizon 内未到着でも Candidate で同 horizon 内到着し得る可能性を撤回前結論から訂正（第6巻 §16）。実トレース確認は未実施。
- **追記（2026-12-19）:** signalized UXsim・信号 `(59, 0, 59, 0)` では、traffic seed 0〜4 のすべてで DUO 50秒化による AWT 悪化を確認した（第6巻 §21.2）。診断 trial の車両別交通結果は、正式 runner と全2000台で一致した（第6巻 §21.6）。主要比較対象は FCFS・BATCH・TVT-MP とし、signalized UXsim は参考比較とする方針に合意した（第6巻 §21.9）。これらは 2,000台の予備検証と研究方針であり、3,000台正式比較ではない。
- **追記（2026-12-21）:** 3,000台・即時Uターン禁止の10ケース正式実験は完走・監査済みである（§12・第6巻 §22）。車両計画・コホートハッシュは10ケースで一致。全車完走・交通解消。内部即時Uターン 0。正式出力 78 ファイルの SHA-256 再計算は一致。3,000台では全5組で DUO 50秒化により AWT が改善した。2,000台では signalized の3信号設定すべてで悪化しており、この逆転は観測事実である。TVT-MP は FCFS より AWT が短いが、今回の signalized UXsim には及ばなかった。

## 6. 未確認事項

- **Candidate 局所 World の網羅的直接監査は未完了。** **2026-12-16:** 小規模十字路で `_transfer_one_vehicle_like_uxsim` の成功 transfer を Link object identity で監査した（§3・第6巻 §10.5）。**歴史:** 初版から「直接監査は未実施」と記載していた。driver 統合 test（`test_tvt_mp_candidate_u_turn_integration`）は研究 visit の `candidate_passage_timestep` と予測進路名、および実 World の旅行ログまでである。
- kind B を通常 `transfer_batch` から Level 2 へ載せる統合 test は未実施。現行 test は API 内部契約である。
- 正式星型 mimic への self-loop 構築は、既存の Link 名再利用制約のため未解決。判定自体は実 Node の共通判定へ委譲済み。
- `diagnostics` の古い Level 2 複製は未変更。
- リポジトリ全 test は未実行。
- 監査 JSON キー（第5巻 §32.41.16）。**追記:** 2,000台禁止版では共通監査モジュールと `immediate_u_turn_audit.json`／manifest キーを実装・使用済み（第6巻 §12・§20.1）。3,000台正式比較での最終確定は未了。
- DUO 更新 **50秒**の最終評価・**正式採用判断**は保留のまま（第5巻 §32.40・第6巻 §20.8・§20.9）。**追記（2026-12-19）:** 主要3方式の共通更新条件として 50秒を基本案とするが、正式な標準採用は未確定。BATCH の 50秒性能は未確認（第6巻 §21.9）。
- 50秒化による方式間の差の**詳しい原因**（未確定）。**追記（2026-12-19）:** signalized UXsim 悪化の有力仮説は第6巻 §21.8。原因調査は一区切りとし、追加診断を直近の必須作業にしない。
- **3,000台禁止版 runner の simulation 実走行**。
- **即時 Uターン 0 件の正式監査**（3,000台禁止版の新規 output）。2,000台の6ケースでは確認済み。
- **実装単位11**の標準 3,000台正式監査・再実験・比較。
- **追記（2026-12-21）:** 上記3項目は当時の未確認事項である。10ケースの実走行、内部即時Uターン 0、横断監査は §12・第6巻 §22 で確認済み。歴史リストは削除しない。実装単位11に当初列挙した遅延分位・VOT 層別などの追加比較、複数 seed 安定性、BATCH 本格改修、指数分布投入仕様、DUO 50秒正式採用、signalized 参考比較条件の最終確定は、引き続き未確認・未確定である。
- **追記（2026-12-23）:** VOT 上位1%・5%・10% および下位10% の FCFS 対 TVT-MP 比較は §13・第6巻 §23。遅延分位、120秒／180秒超は引き続き未記録・未確認である。T=919 取引の Seller 通過順位入れ替わりと `veh_2315:2` の予測外1秒遅延は未解明である。
- 複数 seed での結果の安定性。**追記（2026-12-19）:** signalized UXsim・信号 `(59, 0, 59, 0)` の traffic seed 0〜4 は比較済み。ただし demand seed 42 を共有しており、異なる需要条件への一般化はできない（第6巻 §21.2）。
- BATCH 本体の今後の改修。本格改修は未着手。**追記（2026-12-25）:** 設計再検討は §14。実装は未着手のままである。
- TVT-MP 取引成立率・候補形成数等の追加分析。
- **baseline と Candidate の到着時刻差**の実交通トレースによる発生確認。
- **歴史（§6 当時）:** DUO 50秒禁止版 runner 3本の Git 保存対象確認（当時の push 済み基準は **`e8e9059`**）。**追記（2026-12-19）:** 3本は **`de7aadc`** で保存・push 済み（§4・第6巻 §21.13）。診断スクリプト、複数 traffic seed runner、信号周期変更 runner などは未確認。本メモ更新では Git 未操作。
- 指数分布による車両投入の詳細仕様。既存の確定設計を確認するまで固定しない。
- signalized UXsim 参考比較条件の最終確定。暫定候補は DUO 600秒・信号 `(29, 0, 29, 0)`（第6巻 §21.10）。

## 7. 次に行う作業

**歴史（2026-12-17 時点の次作業として、直前まで記載していたもの）。** 当時は実装単位11の 3,000台正式監査、DUO 採用判断の保留、必要なら追加分析、Git 保存の利用者判断、と記録した。

**歴史（2026-12-19 時点の次作業として、直前まで「最新」と記載していたもの）。** 当時は signalized 原因調査の一区切り、主要比較 FCFS・BATCH・TVT-MP、指数分布投入予定、3,000台正式実験未実行、DUO 50秒基本案、signalized 参考比較、Git 利用者判断、と記録した。

**歴史（2026-12-21 時点の次作業として、直前まで「最新」と記載していたもの）。** 当時は 10ケース横断監査完了、遅延分位・VOT 層別は未記録・未確認、BATCH 本格改修未着手、と記録した。

**歴史（2026-12-23 時点の次作業として、直前まで「最新」と記載していたもの）。** 当時は 10ケース横断監査と追加検証の完了、個別取引・VOT 階層分析の一区切り、今後は BATCH 改修・比較研究へ進む、と記録した。

**最新の次の作業（2026-12-25）:**

1. signalized UXsim の原因調査は一区切りとする。追加診断を直近の必須作業にしない（第6巻 §21.8）。3,000台での DUO 50秒改善への逆転は観測事実であり、2,000台悪化の原因確定ではない。
2. 今後の主要比較は FCFS・BATCH・TVT-MP とする。**追記（2026-12-25）:** 新 BATCH は §1H.28 の全 World 仮想計算型を、全対象 Node 新 BATCH 条件で実装・検証する。現行 BATCH は保存する。詳細は §14。BATCH の本格改修は未着手のままである（第6巻 §21.9・§21.11）。
3. 車両投入を指数分布に基づく方式へ変更する予定。詳細仕様は既存の確定設計を確認するまで固定しない。
4. **3,000台**・即時Uターン禁止の10ケース正式実験と横断監査は完了した（§12・第6巻 §22）。2,000台結果を正式比較へ混入させない。**追記（2026-12-23）:** DUO 50秒の追加検証は §13・第6巻 §23。個別取引・VOT 階層別分析は一区切りとする。遅延分位、120秒／180秒超は未記録・未確認のままである。今後は BATCH 改修・比較研究へ進む。
5. DUO 50秒は主要3方式の共通更新条件の基本案であり、正式な標準採用は未確定。3,000台で全5組の AWT が改善した観測は採用判断の材料になるが、採用確定ではない。
6. signalized UXsim は参考比較として維持する。2,000台時点の暫定候補は DUO 600秒・信号 `(29, 0, 29, 0)`。3,000台では同じ信号の DUO 50秒 AWT がさらに短い。参考比較条件の最終確定は未了である。
7. Git 保存は利用者が別途判断する。本メモ更新では Git を操作していない。**歴史:** 2026-12-19 時点の確認済み push 済みコミットは **`de7aadc`** であった。**追記（独立レビュー反映）:** 本チャットの Terminal 原典で push 成功済みコミット **`a7093d2`**（branch `feature/common-seed-rng-foundation`、push 後ローカル HEAD とリモート HEAD 一致）を確認した。**現在の HEAD が `a7093d2` のままであるとは断定しない。** 3,000台正式監査 runner 10本、診断スクリプト、複数 traffic seed runner、信号周期変更 runner、本メモ2巻の追記などは未確認。別件の `research_scripts/route_choice_rng_diagnostic.py` は**含めない**。
8. 単一 traffic seed・従来の車両投入条件から一般化しない。

**履歴（2026-12-17 §7）。** 当時の次作業は、TVT-MP 2,000台禁止版の実走行完了待ち → 必要なら予備比較整理 → 実装単位11、であった。TVT-MP 600秒完走と DUO 50秒3方式を含む6ケース比較は完了済み（§10・第6巻 §20）。

**履歴（本巻初版 §7）。** 当時の次作業は実装単位10の runner 作成であった（完了済み、第6巻 §13.1）。

**履歴（2026-12-16 直前の §7）。** その時点の次作業は、Candidate 局所 transfer の Link identity 直接監査 test の実装であった。**完了**（第6巻 §10.5）。初版の「単位11の前に局所 World 全通過先監査を必須ゲートにしない」方針は維持する（網羅監査は §6 に残す。kind B 通常形成到達 test 等も必須ゲートにしない）。

**履歴（2026-12-16 §7）。** 当時の次作業は、identity test 等3ファイルの Git 保存のあと実装単位11準備、であった。

## 8. 詳細設計第6巻への参照

実装の関数、Case E の経路、最終防御6経路、test の確認範囲、修正履歴の原因は `ORDER_EXCHANGE_TIME_VALUE_TRANSACTION_DESIGN_NOTES_6.md` を読む。2,000台・即時Uターン禁止の予備検証の詳細は同書 **§20** である。**追記（2026-12-19）:** 追加検証、原因調査、今後の比較方針の詳細は同書 **§21** である。§20 は6ケース時点の記録として維持する。**追記（2026-12-21）:** 3,000台・即時Uターン禁止の10ケース正式実験、横断監査、研究上の解釈の詳細は同書 **§22** である。§21 は 2026-12-19 時点の記録として維持する。**追記（2026-12-23）:** 同実験の DUO 50秒 FCFS／TVT-MP 追加検証の詳細は同書 **§23** である。§22 は横断監査時点の記録として維持する。**追記（2026-12-25）:** 新 BATCH の形成契約は BATCH メモ **§1H.28**、今回の設計判断は同メモ **§1H.30** と第5巻 **§32.42**。第6巻は BATCH 形成契約の正本ではない。

設計契約の原文は第5巻 §32.41 を読む。第6巻は第5巻の本文を置き換えない。

## 9. 旧進捗第4巻との関係

第4巻は、TVT-MP の実験・診断・文献メモ、および即時Uターン発見から実装着手前（§21.9.42）までの進捗である。

第4巻の「実装未着手」「次は実装単位1」は当時の再開地点である。本巻初版時点の再開地点は実装単位10であった。現在の再開地点は本巻 **§7** である。**歴史:** 2026-12-17 時点の再開地点は実装単位11の 3,000台正式監査であり、DUO 600秒対50秒の正式採用判断は未確定のままであった。**2026-12-19:** 原因調査は一区切りとし、主要比較は FCFS・BATCH・TVT-MP、signalized UXsim は参考比較とする（§11）。当時、3,000台正式実験は未実行のままであると記録した。**2026-12-21:** 10ケース正式実験と横断監査は完了した（§12）。DUO 50秒の正式採用、BATCH 本格改修、指数分布投入仕様、signalized 参考比較条件は未確定・未着手のままである。**2026-12-23:** 追加検証は §13。個別取引・VOT 階層別分析は一区切りとし、今後は BATCH 改修・比較研究へ進む。**2026-12-25:** 新 BATCH 設計再検討は §14。実装は未着手。現行 BATCH は保存する。

文献調査へ戻るときは第4巻 §22 と、対応する文献正本を読む。即時Uターンの実装へ戻るときは本巻と第6巻を読む。

## 10. 2,000台・即時Uターン禁止の予備検証（2026-12-17）

詳細数値・解釈は第6巻 **§20** を正本とする。本節は進捗要約である。

**位置付け.** 研究標準は 3,000台。2,000台は短時間の予備検証。内部36 Node 即時Uターン禁止・外部24 OD は対象外。seed 0／42／1／3、departure T=0〜999。TVT-MP 参加1600／非参加400。DUO 600秒と50秒の違いは実 World の経路情報更新間隔。baseline／Candidate 局所 World は未変更。DUO 600秒対50秒の**正式採用判断は未決**。即時Uターン禁止は50秒不採用を意味しない。2,000台結果を正式な 3,000台比較へ混入させない。単一 seed から一般的な方式間優劣を断定しない。

**最新状態.** 6ケースすべて完走・監査・正式出力成功（第6巻 §20.2〜§20.8）。

### 10.1 FCFS・DUO 600秒（検証済み）

- runner: `research_scripts/run_fcfs_6x6_grid_2000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn.py`
- 条件: 6×6、2000台、clearance=1、seed 0／42／1／3、departure T=0〜999、DUO 600秒、内部36禁止・外部24 False
- 全車完走・交通解消、World／CSV 即時Uターン 0、監査 JSON SHA 一致、正式出力成功
- AWT 134.324秒、AWWT 130.72002755463814、Route-Conditional AWT 132.176秒、Route-Conditional AWWT 128.12617679201603、平均迂回 2.148秒
- 禁止前比: AWT 139.563→134.324、AWWT 133.9430985887522→130.72002755463814。禁止前 Uターン 118台・249件。経路変更 599台。旅行時間改善 652／不変 852／悪化 496。120秒超悪化 49、180秒超悪化 25、最大悪化 344秒
- 120秒超悪化 49台は待ち時間増加が主因（禁止前Uターンあり 6／なし 43）。平均旅行時間増加 204.408秒、平均経路自由流増加 1.469秒、平均待ち増加 202.939秒。全2000台の経路自由流変化平均 −1.896秒。経路自由流最大増加 48秒、60秒超 0台。出発 600〜799秒に大幅悪化 25台
- 追加原因調査は利用者が現時点で打ち切りと決定

### 10.2 signalized UXsim・DUO 600秒（検証済み）

- runner: `research_scripts/run_signalized_uxsim_6x6_grid_2000_vehicle_common_seed_rng_prohibit_immediate_u_turn.py`
- 条件: signal `(59,0,59,0)`、group 0／2、既存 offset、order control なし、最大 12000秒・早期終了。車両・seed・DUO・禁止は FCFS と整合
- `py_compile`／static／signal timing PASS。全車完走・交通解消。最終 World.T=1458。即時Uターン監査 0・一致。正式出力成功
- `vehicle_plan_sha256` = `3020411bae1555199a3fc7976329a58689742854b7161dac17f59c1f98702b02`（FCFS 2000禁止版と一致）
- AWT 149.472秒、AWWT 150.83780611603908、Route-Conditional AWT 144.144秒、Route-Conditional AWWT 146.00457928911408、平均迂回 5.328秒
- FCFS AWT より 15.148秒長い。以前の 3,000台では signalized が FCFS より効率的だった記録あり。**2,000台・seed 0 の予備検証であり一般化しない**

### 10.3 TVT-MP・DUO 600秒

- runner: `research_scripts/run_tvt_mp_6x6_grid_2000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn.py`
- 条件: clearance=1、baseline horizon 30、Candidate Visit 上限 10。車両・seed・DUO 600秒・禁止は上記と整合。取引仕様維持。完走方式は 3,000台禁止版と同じ
- 実装・`py_compile`／static PASS・出力先未使用確認済み。World／CSV 正式監査と監査 JSON／SHA を接続

**歴史（2026-12-17 追記時点）:** Mac 標準 Terminal で実走行**開始済み**。当時、完走・監査・経済指標は**未確認**と記録し、推測しない・結果確認後に追記すると書いた。

**追記（最新）・完走・監査結果:**

- 全2000台完走、traffic clearance 完了、最終 World.T=1271
- 取引成立 **2112件**、transaction 監査行 2112、Visit 監査行 5408
- FIFO 違反 0、内部即時Uターン 0、World／CSV 一致、監査 JSON SHA 一致、正式出力成功
- AWT 113.2935秒、AWWT 105.50067948918266、Route-Conditional AWT 110.8695秒、Route-Conditional AWWT 102.8950185503947、平均迂回 2.424秒

### 10.4 FCFS・DUO 50秒（検証済み）

- runner: `research_scripts/run_fcfs_6x6_grid_2000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn_duo_update_50s.py`
- 全2000台完走・交通解消、内部即時Uターン 0、World／CSV 一致、正式出力成功
- AWT 70.821秒、AWWT 73.2040444485532、Route-Conditional AWT 62.373秒、Route-Conditional AWWT 64.85661036692919、平均迂回 8.448秒

### 10.5 TVT-MP・DUO 50秒（検証済み）

- runner: `research_scripts/run_tvt_mp_6x6_grid_2000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn_duo_update_50s.py`
- 全2000台完走、traffic clearance、最終 World.T=1193
- 取引成立 **2513件**（600秒比 +401件、約19.0%。成立数増加だけで制度の優劣・正常性は断定しない。候補形成数・成立率の詳細比較は未実施）
- transaction 2513、Visit 6479、buyer 2878、seller 3282、nonparticipating 319、actual arrival 6479
- FIFO 0、内部即時Uターン 0、World／CSV 一致、監査 JSON SHA 一致、正式出力成功
- 利用者 Terminal 独立監査 10項目すべて PASS
- exec_simulation 8535.692秒、script total 8582.003秒
- AWT 55.4795秒、AWWT 54.2507586040667、Route-Conditional AWT 47.0315秒、Route-Conditional AWWT 45.72033630385337、平均迂回 8.448秒

### 10.6 signalized UXsim・DUO 50秒（検証済み）

- runner: `research_scripts/run_signalized_uxsim_6x6_grid_2000_vehicle_common_seed_rng_prohibit_immediate_u_turn_duo_update_50s.py`
- signal `(59,0,59,0)`、group 0／2、既存 offset 維持
- 全2000台完走・交通解消、最終 World.T=1653
- 内部即時Uターン 0、World／CSV 一致、監査 JSON SHA 一致、正式出力成功
- 利用者 Terminal 独立監査 全項目 PASS
- AWT 219.9755秒、AWWT 231.58464512692444、Route-Conditional AWT 186.6875秒、Route-Conditional AWWT 194.16797264240944、平均迂回 33.288秒

### 10.7 6ケース比較要約（観測）

- DUO 600秒→50秒の AWT: FCFS 約47.3%改善、TVT-MP 約51.0%改善、signalized 約47.2%悪化
- 今回の 2,000台・seed 0 では TVT-MP が両 DUO 条件で3方式中最も AWT が短い
- signalized では50秒化に伴い平均迂回時間が大きく増加（5.328→33.288秒）。原因は未確定
- 以前の 3,000台では signalized が最も効率的だった記録あり。今回の2,000台と区別する
- 詳細表・解釈上の限界は第6巻 §20.8。未確定事項は第6巻 §20.9・本巻 §6
- **追記（2026-12-19）:** 本小節は6ケース時点の要約である。その後の複数 seed、信号周期短縮、循環経路、診断 trial、比較方針の変更は本巻 §11 と第6巻 §21 を参照する。

## 11. DUO 追加検証、signalized 原因調査、今後の比較方針（2026-12-19）

詳細の正本は第6巻 **§21** である。本節は進捗要約である。**§10 は6ケース時点の記録として維持する。**

研究標準は 3,000台。本節の 2,000台結果は予備検証であり、正式な 3,000台比較ではない。

記録は、実験で検証済みの事実、原典の実装事実、原因仮説、合意した研究方針、変更し得る暫定条件を区別する（第6巻 §21.0）。

### 11.1 DUO 600秒／50秒の基本検証

条件は 6×6、2,000台、traffic seed 0、demand seed 42、VOT seed 1、cohort／nonparticipation seed 3、departure T=0〜999、内部36 Node 即時Uターン禁止、外部24 OD Node は対象外。

待ち時間の定義は第6巻 §21.1 と同じ。**AWT** は OD 最短自由流基準、**Route-Conditional AWT** は実経路の自由流基準、**平均迂回時間** は実経路と OD 最短の差である。**AWT = Route-Conditional AWT + 平均迂回時間**。

DUO 600秒 → 50秒（秒）: FCFS は Route-Conditional AWT 132.176 → 62.373、平均迂回 2.148 → 8.448、AWT 134.324 → 70.821。TVT-MP は 110.8695 → 47.0315、2.424 → 8.448、113.2935 → 55.4795。signalized は 144.144 → 186.6875、5.328 → 33.288、149.472 → 219.9755。

AWTの変化: FCFS 約47.3%改善、TVT-MP 約51.0%改善、signalized 約47.2%悪化。3方式とも平均迂回時間は増加した。FCFS・TVT-MP では Route-Conditional AWT の減少が平均迂回の増加を上回り AWT が改善した。signalized では Route-Conditional AWT と平均迂回の双方が増加し AWT が悪化した。

### 11.2 signalized の複数 traffic seed

信号 `(59, 0, 59, 0)`。traffic seed 0〜4 のすべてで、DUO 50秒化による AWT 悪化が発生した。

| seed | DUO 600秒 AWT | DUO 50秒 AWT |
|------|---------------|--------------|
| 0 | 149.472 | 219.9755 |
| 1 | 146.7075 | 200.8975 |
| 2 | 149.5285 | 214.0835 |
| 3 | 152.255 | 214.3375 |
| 4 | 159.0595 | 200.804 |

5 seed 平均は、600秒 約151.405秒、50秒 約210.020秒、平均悪化 約58.6秒・約38.7%。5 seed は demand seed 42 を共有する。異なる需要条件へ一般化しない。

### 11.3 信号周期短縮

traffic seed 0。AWT（秒）は次のとおり。

| 信号設定 | DUO 600秒 | DUO 50秒 | 実効現示 |
|----------|-----------|----------|----------|
| (59, 0, 59, 0) | 149.472 | 219.9755 | 60, 1, 60, 1 |
| (44, 0, 44, 0) | 110.8715 | 151.4385 | 45, 1, 45, 1 |
| (29, 0, 29, 0) | 91.4275 | 125.3035 | 30, 1, 30, 1 |

周期短縮で 600秒版・50秒版とも AWT は改善した。実効青時間 30秒でも 50秒化の悪化は残った。青時間が DUO 更新 50秒を超えることは、悪化の必要条件ではない。(29, 0, 29, 0) は今回の3設定中で最良だったが、信号制御全体の最適設定とは証明されていない。

### 11.4 循環経路

内部36 Node への再訪。外部 OD を含む全60 Node の集計ではない。

| 方式 | DUO 600秒 | DUO 50秒 |
|------|-----------|----------|
| FCFS | 0台／0回 | 17台／44回 |
| TVT-MP | 0台／0回 | 9台／13回 |
| signalized UXsim | 11台／22回 | 343台／1040回 |

signalized 50秒版では、再訪 343台が総旅行時間増加の 58.54% を占めた。再訪ありの平均旅行時間増加は 240.653秒、経路自由流所要時間増加は 96.980秒、Route-Conditional 待ち時間増加は 143.673秒。再訪なし 1657台でも平均旅行時間は 35.282秒増加した。循環の増加は重要な観測事実だが、すべての効率悪化の原因とは断定しない。

### 11.5 原典上の DUO 更新

原典 `uxsim/uxsim.py`。既定更新間隔 600秒、`duo_update_weight=0.5`、`duo_noise=0.01`、`route_choice_update_gradual=False`。瞬間旅行時間は基本的に 5 timestep ごと。DUO 更新はその時点の瞬間旅行時間を使う。平均速度 0 では自由流所要時間の約100倍になり得る。600秒は 600秒平均ではない。50秒は瞬間旅行時間をより頻繁に反映する。経路選択は確率的。経験旅行時間と瞬間旅行時間を混同しない。T=0 の初期状態と T=0 の更新処理を区別する。未確認の初期選好事項は断定しない。

### 11.6 診断 trial と非干渉

スクリプト: `research_scripts/diagnose_signalized_duo_update_link_cost_and_route_preference.py`。対象 Node は `g_3_4`、`g_3_3`、`g_4_1`、`g_5_5`。`g_5_5` は格子端であり厳密な対照群ではない。

診断なしの正式 runner との一致検証は、DUO 600秒・50秒とも全2000台で Vehicle 名、出発時刻、到着時刻、実旅行時間、通過 Link 順が一致した。両方 `PARITY CHECK: PASS`、不一致 0台。今回比較した車両別交通結果について、診断による変化は検出されなかった。あらゆる内部状態の非干渉を数学的に証明したとは書かない。

### 11.7 DUO 更新時の費用と選好

対象進入 Link 16本。費用観測数は 600秒 48、50秒 544。自由流の約100倍は 4 と 54。10倍以上は 4 と 65。選択確率変化 0.25以上は 1433 と 10137、0.50以上は 603 と 2619。約100倍の割合は 4/48 と 54/544 で、大きく異ならない。50秒版は更新回数が多い。件数だけで因果を判断しない。

50秒の約100倍 54件のうち、比率がほぼ100の観測は 53件、残り1件は極端に大きい費用倍率であった。赤信号時に必ず平均速度 0 になるわけではない。同一 Node・同一更新時刻では、高費用と選択確率変化が並ぶ場合と、高費用なしで選択確率が変わる場合の両方を観測した。時間的一致だけでは因果の証明にならない。原因は未確定。

### 11.8 原因仮説と調査の区切り

有力仮説: 信号待ちによる一時的な速度低下が、DUO 経路探索で高い Link 旅行時間として評価され、50秒更新ではその短期変動が頻繁に選好へ反映され、遠回りや循環が増えて効率を悪化させた可能性がある。

100倍費用だけが原因とは断定しない。循環しなかった車両でも悪化している。利用者は今回の原因調査を現段階で一区切りとする。追加診断を直近の必須作業にしない。

### 11.9 今後の比較方針

主要比較対象は FCFS、BATCH、TVT-MP。3方式とも先着順を基礎とする。TVT-MP 研究では FCFS・BATCH との比較を優先する。主要3方式の共通 DUO 更新条件として 50秒を基本案とする。

維持する区別: FCFS・TVT-MP では 50秒化による効率改善を確認済み。BATCH の本格改修は未着手。BATCH の 50秒性能は未確認。DUO 50秒の正式な標準採用は未確定。

従来、signalized UXsim を含む全体効率比較を行う位置付けがあった。今回、signalized UXsim は主要3方式との完全同条件比較ではなく、交通効率の参考比較対象へ位置付けを変更する。変更理由は、DUO 50秒で signalized に大幅な効率悪化が再現され、方式ごとに適切な経路情報更新条件が異なる可能性が判明したためである。比較自体は廃止しない。

### 11.10 signalized 参考比較の暫定条件

暫定条件は DUO 600秒、信号の基本候補 `(29, 0, 29, 0)`。今回の 2,000台・traffic seed 0 で検証した3設定の中で、最も AWT が短かった組み合わせである。3,000台での最適性、指数分布投入での性能、他の信号設定を含む最適化は未確認。最終確定ではない。主要3方式の 50秒基本案と、signalized の 600秒暫定条件を、同じ更新間隔として比較しない。

### 11.11 BATCH

「十分に最適化された BATCH は信号制御に決して劣らない」という主張は採用しない。最大バッチサイズ N の制限をなくしても、信号制御を完全に包含できるとは限らない。BATCH が信号制御の実行可能集合を包含することは証明されていない。優位性は今後の実験で評価する。N の扱いは既存設計を維持する。

**追記（2026-12-25）:** 新 BATCH の実装方針と未採用構想は §14。理論的位置付けの本小節は 2026-12-19 時点の記録として維持する。

### 11.12 未完了事項

- BATCH の本格改修は未着手。
- 車両投入を指数分布に基づく方式へ変更する予定。詳細仕様は既存の確定設計を確認するまで固定しない。
- 現在の 2,000台結果を、将来の指数分布投入条件へ一般化しない。
- 3,000台標準シナリオの即時Uターン禁止版正式実験は未実行。
- 異なる需要条件での安定性確認は今後の課題。
- TVT-MP の取引、金銭補償、VOT 選別、外部便益の評価方針は維持する。

**追記（2026-12-21）。** 本小節の「3,000台標準シナリオの即時Uターン禁止版正式実験は未実行」は **2026-12-19 時点の記録**である。最新の10ケース正式実験と横断監査は **§12** と第6巻 **§22**。§11.12 の歴史リストは削除しない。

**追記（2026-12-23）。** 追加検証の進捗は **§13**、詳細は第6巻 **§23**。

**追記（2026-12-25）。** 新 BATCH 設計再検討は **§14**。本小節の「BATCH の本格改修は未着手」は実装未着手という意味で維持する。

### 11.13 Git

本メモ更新では Git を操作していない。branch は `feature/common-seed-rng-foundation`。**歴史（2026-12-19）:** 確認済みの push 済みコミットは **`de7aadc`**。2,000台・DUO 50秒禁止版 runner 3本は同コミットで保存・push 済み（§4・第6巻 §21.13）。過去の **`e8e9059`** は歴史的コミット。**追記（独立レビュー反映、2026-12-21）:** 本チャットの Terminal 原典で push 成功済みコミット **`a7093d2`** を確認した（push 後ローカル HEAD とリモート HEAD 一致）。**現在の HEAD が `a7093d2` のままであるとは断定しない。** 診断スクリプト、複数 traffic seed runner、信号周期変更 runner、3,000台正式監査 runner 10本、本メモ2巻 §22／本巻 §12 追記などは未確認（`de7aadc` および `a7093d2` に含まれると推測しない）。別件の `research_scripts/route_choice_rng_diagnostic.py` には触れない。

本節の追記では、メモ以外のファイルを変更していない。simulation、pytest、py_compile、static validation は実行していない。

## 12. 3,000台・即時Uターン禁止の10ケース正式実験（2026-12-21）

詳細数値・条件・監査方法・解釈の正本は第6巻 **§22** である。本節は進捗要約である。§10・§11 は 2,000台予備検証の記録として維持する。新しい作業フェーズ名は置かない。

**位置付け.** 研究標準は 3,000台。内部36 Node 即時Uターン禁止、外部24 OD は禁止対象外。seed 0／42／1／3、departure T=0〜999。FCFS／TVT-MP／signalized UXsim（信号 59・44・29）の DUO 600秒／50秒、あわせて10ケース。TVT-MP は参加80%／非参加20%、clearance=1、baseline horizon=30、Candidate Visit 上限10。2,000台結果を本節へ混入させない。単一 seed から一般化しない。

### 12.1 完了事項

- 10ケースの正式実験と横断監査を完了した
- 車両計画・コホートハッシュは10ケースで一致
- 全車完走・交通解消
- World／CSV 即時Uターン監査一致、内部即時Uターン 0
- 正式出力 78 ファイルの SHA-256 再計算一致
- TVT-MP の取引・Visit・FIFO 監査を通過

### 12.2 主要結果

単位は秒。AWT は OD 基準。

| 方式・信号 | DUO 600秒 AWT | DUO 50秒 AWT |
|------------|---------------|--------------|
| FCFS | 544.1856666666666 | 453.105 |
| TVT-MP | 453.51166666666666 | 373.4413333333333 |
| signalized `(59, 0, 59, 0)` | 353.78833333333336 | 294.2343333333333 |
| signalized `(44, 0, 44, 0)` | 281.836 | 218.851 |
| signalized `(29, 0, 29, 0)` | 232.038 | 205.00666666666666 |

AWWT、Route-Conditional AWT／AWWT、平均迂回時間、加重平均迂回時間の全値は第6巻 §22.2。

**DUO 更新頻度。** 3,000台では FCFS、TVT-MP、signalized の3信号設定、全5組で DUO 50秒化により AWT が改善した。同じ5組で平均迂回時間は増加し、Route-Conditional AWT は減少した。2,000台では signalized の3信号設定すべてで DUO 50秒化により AWT が悪化した（第6巻 §21.3）。この逆転を重要な観測事実として記録する。

**禁止前後（DUO 600秒・common-seed RNG）。**

- FCFS AWT: 禁止前 574.9213333333333 → 禁止後 544.1856666666666
- TVT-MP AWT: 禁止前 477.346 → 禁止後 453.51166666666666
- signalized 59 AWT: 禁止前 353.473 → 禁止後 353.78833333333336

Route-Conditional AWT、平均迂回時間、AWWT の禁止前後は第6巻 §22.6。

**方式間の観測（一般化しない）。** TVT-MP は FCFS より AWT が短い。今回の signalized UXsim には及ばなかった。TVT-MP 固有の VOT 選別、金銭補償、外部便益の評価は維持する。

### 12.3 監査結果

- ハッシュ: vehicle plan `0b1fc2d2...71d9`、参加／コホート `240948f0...727c`
- TVT-MP DUO 600秒: 取引 4049件、Visit 監査 11145行、FIFO 違反 0、Candidate 通過未観測 0
- TVT-MP DUO 50秒: 取引 5886件、Visit 監査 17155行、FIFO 違反 0、Candidate 通過未観測 0
- 両 DUO とも全車完走、交通解消

### 12.4 研究上の解釈（要約）

観測事実と原因仮説を区別する。DUO 50秒化による迂回増加と、実経路上の待ち時間減少は別である。2,000台診断で観測された、信号待ちによる瞬間 Link 費用上昇と経路選好変化は有力な原因仮説であり、因果関係の確定ではない。3,000台での改善への逆転も、交通需要増加による混雑回避利益の増大という仮説にとどめる。

### 12.5 残る研究課題

- DUO 50秒の正式標準採用は未確定
- signalized UXsim の参考比較条件も未確定
- BATCH 本格改修は未着手
- 指数分布投入の仕様は未確定
- 単一 traffic seed・従来の車両投入条件から一般化しない
- 実装単位11に当初列挙した遅延分位、120秒／180秒超、VOT 上位層の追加比較は未記録・未確認。**追記（2026-12-23）:** VOT 上位層の比較は §13・第6巻 §23。遅延分位、120秒／180秒超は引き続き未記録・未確認
- **歴史（2026-12-21 追記時点）:** Git 保存状態は未確認と記録した。**追記（独立レビュー反映）:** 本チャットの Terminal 原典で push 成功済みコミット **`a7093d2`**（branch `feature/common-seed-rng-foundation`）を確認した。**現在の HEAD が `a7093d2` のままであるとは断定しない。** 3,000台正式監査 runner 10本と研究メモ追記の Git 保存状態は引き続き未確認。本メモ更新では Git を操作していない

本節の追記では、メモ以外のファイルを変更していない。simulation、pytest、py_compile、static validation は実行していない。研究 output は変更していない。

## 13. 3,000台・即時Uターン禁止・DUO 50秒の追加検証（2026-12-23）

詳細数値・計算式・CSV 原典・検証方法・解釈・未解明事項の正本は第6巻 **§23** である。本節は進捗要約である。§12・第6巻 §22 の10ケース横断監査は再実行していない。新しい作業フェーズ名は置かない。

**位置付け.** 対象は同一車両計画・共通 seed の FCFS 対 TVT-MP、DUO 50秒。6×6 grid、3,000台、seed 0／42／1／3、departure T=0〜999、内部36 Node 即時Uターン禁止。TVT-MP は clearance=1、baseline horizon=30、Candidate Visit 上限10、参加約80%／非参加約20%。正式出力は `research_outputs/trial/` の対応 `*_prohibit_immediate_u_turn_duo_update_50s_formal_audit`。2,000台結果を混入させない。単一 seed から一般化しない。

### 13.1 完了事項

- 最大当事者数取引（T=919、Node `g_1_5`、Candidate Visit 6件）の個別検証を完了した。正式出力全体での最大値であることは、既存の抽出根拠が確認できないため断定しない
- 保存 VOT 原値による Buyer・Seller 独立経済計算が PASS した。最初の補償額からの VOT 逆算は独立検証として不十分であり、最終根拠は原値再計算である
- VOT 上位1%・5%・10%、下位10% の FCFS 対 TVT-MP 比較を完了した
- 正式取引台帳と Visit 台帳の独立整合確認が PASS した（取引 5886件、Visit 17155行）
- VOT 上位10%・下位10% の Buyer／Seller 役割選別を集計した

### 13.2 主要結果

**最大当事者数取引。** Buyer 総 G `1.6052753049083366`、Buyer 総支払と Seller 総補償はともに `0.70749488195498`。同一 inlink FIFO 違反なし。一部 Seller の実際通過順位入れ替わりと、`veh_2315:2` の予測外1秒遅延の原因は未確認。経済計算 PASS と物理原因の解明は別である。

**VOT 階層（平均 AWT 改善 = FCFS − TVT-MP）。**

- 上位1% 全30台: AWT 改善 +6.867秒。同一車両改善中央値 \(-4.500\)秒
- 上位5% 全150台: AWT 改善 +86.313秒。同一車両改善中央値 +57.000秒
- 上位10% 全300台: AWT 改善 +80.707秒。同一車両改善中央値 +64.500秒
- 下位10% 全300台: AWT 改善 +71.540秒。同一車両改善中央値 +51.500秒

上位10% と下位10% の平均 AWT 改善差は 9.167秒。この差を取引の直接効果と断定しない。

**役割選別。** 上位10% の取引経験車両中 Buyer 優勢 95.5%。下位10% の取引経験車両中 Seller 優勢 98.7%。

**高 VOT の極端例。** `veh_1503` は 434秒悪化（うち約88.9% は実経路基準待ち時間の増加）。`veh_1408` は 298秒改善（迂回時間は不変）。いずれもネットワーク全体の経路・交通状態を含む差であり、取引単独の直接効果ではない。

AWWT は価値単位。中央値差と同一車両改善幅の中央値は別統計量である。全値は第6巻 §23.3。

### 13.3 研究上の解釈（要約）

高 VOT は Buyer 優勢、低 VOT は Seller 優勢という傾向は、局所取引上の役割に直接反映される。ネットワーク全体の AWT 改善を各車両に保証するものではない。Buyer／Seller の役割選別と、ネットワーク全体の交通効率は別々に評価する。

### 13.4 未解明事項と次の作業

- T=919 取引における Seller 実際通過順位入れ替わりの物理的原因は未解明
- `veh_2315:2` の予測外1秒遅延の原因は未確認
- 個々の大幅な AWT 悪化の厳密な因果分解は未実施
- DUO 50秒の正式標準採用、signalized 参考比較条件は未確定
- 遅延分位、120秒／180秒超は未記録・未確認
- 今回の個別取引・VOT 階層別分析は一区切りとする。今後は BATCH 改修・比較研究へ進む。**追記（2026-12-25）:** 設計再検討の現在地は §14

本節の追記では、メモ以外のファイルを変更していない。simulation、pytest、py_compile、static validation は実行していない。研究 output は変更していない。本メモ更新では Git を操作していない。Git 保存状態は未確認である。

## 14. 新BATCH設計再検討（2026-12-23、進捗追記 2026-12-25）

詳細正本は BATCH メモ **§1H.30** と第5巻 **§32.42** である。形成契約の正本は BATCH メモ **§1H.28** である。本節は進捗要約である。§13 の追加検証記録は維持する。新しい作業フェーズ名は置かない。今回は新しい研究メモファイルを作成していない。将来の実装段階では専用実装メモを作る選択肢を残す。

**確定方針.** 現行 BATCH は変更せず保存する。新 BATCH は §1H.28 の全 World 仮想計算型を基本設計とする。最初の評価は全対象 Node を新 BATCH とする。Trigger は実時刻 T に到着済み・未割当の先頭 Vehicle。仮想計算は T の snapshot から開始し、horizon 30 等の既存契約を維持する。`max_batch_size=1` 対 FCFS 完全一致を要求する。新旧 BATCH は同一 commit・同一条件で選択実行して比較する。正確性・交通効率・計算負荷を見てから正式採用を判断する。比較前に現行 runtime を削除しない。branch 分離は実装開始直前に判断する。

**維持.** §1H.28 の全 World 仮想計算、Node 間相互作用、T-1 までの assignment／queue、T 以後の仮想内新規形成禁止、Level 1 fallback、Level 0 不使用、対象距離式、N=1 一致性、seed／RNG 改修後の正式状態利用。本追記で再定義しない。

**不採用（今回）.** 到着前確定型 BATCH。交差点別の新 BATCH・TVT-MP 混合。混雑度による全 Node 方式切替。BATCH ベース TVT-MP。混合時の仮想計算条件 A〜D。

**未検証の仮説.** BATCH 導入で TVT-MP の追加的効率改善を限定できれば、非参加車両のフリーライディング便益を抑えられる可能性。参加車両便益は時間短縮だけでなく、Buyer 支払・Seller 補償・実現利益で評価する。AWT 改善幅だけでは判断しない。

**コード確認の限界.** `Node.transfer()` の方式分岐、baseline fork、`transfer_batch()` から `form_order_control_batch()` への経路は確認済み。fork 内 BATCH の正しさ、queue 維持、新規形成の禁止条件、混合時の相互依存は未確認。コード検索だけで混合の正しさを証明したとはしない。

**次の実装準備.** §1H.28 に従い、全対象 Node 新 BATCH を実装・検証する。現行 BATCH 維持、N=1 一致性、既存 seed／RNG、新旧比較、全 World 計算時間の測定。branch 作成・切替はまだ行わない。その後に新 BATCH の採否、到着前確定型の再評価、混合・切替・BATCH ベース TVT-MP を再検討する。

**未解明・未確定.** 新 BATCH 実装、計算負荷、正式採用。混合運用の参照条件。到着前確定型の必要性。DUO 50秒の正式標準採用。signalized 参考比較条件。指数分布投入仕様。

本節の追記では、メモ以外のファイルを変更していない。production、runner、test、研究 output は変更していない。Git 操作は行っていない。Git 保存状態は未確認である。

**追記（2026-12-27）:** 本節は 2026-12-23〜25 時点の新 BATCH 設計再検討の進捗要約として維持する。その後、実装専用メモを新設し、現行 BATCH の同一 timestep 内再形成を小規模検証した。現在地の追記は本巻 **§17**、詳細は `ORDER_EXCHANGE_NEW_BATCH_IMPLEMENTATION_NOTES.md`、BATCH メモ要約は **§1H.31**。形成契約の正本は引き続き **§1H.28**。新 BATCH は未実装である。

## 15. 先行研究の第二段階中間校正（2026-12-25）

本節は文献調査の進捗要約である。§14の新BATCH設計再検討は変更しない。詳細正本は `ORDER_EXCHANGE_LITERATURE_FIRST_STAGE_SCORING_AND_POSITIONING.md` §25、要約は `ORDER_EXCHANGE_LITERATURE_POSITIONING_FRAMEWORK.md` §5F である。`ORDER_EXCHANGE_PROGRESS_4.md` §22 は歴史的記録として維持し、本作業では編集していない。

**対象と目的.** 詳細調査済みの Lin・Jabari、Schepperle・Böhm、PEXIC の3系列について、比較用語、評価粒度、横断比較軸、第一段階採点、残る第二段階候補への比較様式を揃えた。

**位置づけ.** 第二段階途中の中間校正である。3系列を第三段階の最重要競合として確定していない。第三段階へは進まない。第三段階の正式閾値、対象数、対象系列も確定していない。

**実施内容.** 12項目の横断整合を行った。制度・取引の単位、当事者対応、payment・compensation、formal economic properties、incentive compatibility、participation・nonparticipation、physical feasibility、network integration、predictionとactual、構造的前提、TVT-MPとの共通点・差別化、採点と概念位置である。

**主要結論.** 比較用語を揃えても制度構造は同一化しない。Lin・Jabariは group-level TU、TSEは1対1のbilateral exchange、PEXICはsignal planとprice vector、TVT-MPはbaseline順位からのmulti-party Candidateである。複数candidateの探索と、複数sellerの成立取引は別である。Budget balanceとIRは別である。金銭移転の存在だけをTVT-MPの独自性にしない。差別化候補は組合せであり、最終独自性としては未確定である。相手系列が強い軸と、TVT-MP側の弱点は §25.11 と FRAMEWORK §5F.3 に残した。

**採点.** Schepperle・Böhmは X を 2,2,1,1,1,1 から 2,2,1,2,1,2 へ更新した。X合計は8から10。Y合計3は維持。X3=1とX5=1は維持。X4はTSEの特定不利益Vehicleへの直接移転により1から2。X6はvoluntary exchange、拒否権、same-lane slot-order protectionにより1から2。概念ラベルは確認未了である。X合計10は点数帯ではHighに入るが、制度Highの追加実質条件はX3=1のため未充足であり、新しい閾値は作っていない。Lin・JabariはX合計10、Y合計6を維持。PEXICはX合計11、Y合計3を維持。§24.17は変更していない。

**未確認.** 主要残件は §25.14。追加資料の取得は行っていない。SB-P4全文は資料未入手のままである。TSEのpayment式とbudget更新式は原文の該当式未固定のままである。

**次の直接作業.** 当初の三段階調査計画と、第一段階・第二段階の候補移送実績を正本文書で再確認する。その後に、3系列以外の第二段階対象を特定し、残る第二段階候補の詳細調査へ進む。第三段階へは進まない。第一段階30〜50、第二段階10程度、第三段階1〜3は暫定記憶であり、正本確認前に確定しない。

**編集範囲.** 編集したのは文献詳細正本、FRAMEWORK、本PROGRESS_5だけである。BATCHメモ、NOTES_5、NOTES_6、PROGRESS_4、production、test、runner、研究スクリプト、実験出力は変更していない。Git操作は行っていない。

## 16. 先行研究の第1群精読完了および第1群節目（2026-12-26）

本節は文献調査の進捗要約である。§14の新BATCH設計再検討は変更しない。§15の第二段階中間校正は歴史的記録として維持する。詳細正本は `ORDER_EXCHANGE_LITERATURE_FIRST_STAGE_SCORING_AND_POSITIONING.md` §26、要約は `ORDER_EXCHANGE_LITERATURE_POSITIONING_FRAMEWORK.md` §5G である。

**2026-12-26 第1群精読完了および第1群節目（PDFなし横断整合）完了。**

- 残る7本のうち第1群2本（#1 Sayinら DOI `10.1109/TITS.2018.2838049` Fixed, X=11/Y=3、#2 Rey・Levin・Dixit DOI `10.1016/j.ejor.2020.12.030` Fixed, X=8/Y=2）の完全PDF精読完了（2/7完了）および第1群節目（完了5系列の採点整合確認・構造的トレードオフ整理）完了。
- 次工程：第2群 #3 `Urban Priority Pass` の完全PDF精読（スナップショットv4使用）。
- 段階管理：第二段階継続中（第2群3本・第2群節目・第3群2本・全7本節目完了まで第三段階は未開始）。

**5台帳・12項目。** 詳細正本の確認時点で、第1群#1・#2の5台帳・12項目比較様式は未追記であった。§26には確定要点（圧縮版）と第1群節目を記録した。詳細様式は別チャット出力からの転記待ちである。理由区分は、本文の該当箇所を未取得／差分未固定である。

**採点。** 5系列の採点は変更していない。SayinらはX合計11、Y合計3、制度High・network Lowを維持する。Rey・Levin・DixitはX合計8、Y合計2、制度Medium-High・network Lowを維持する。Lin・Jabari、Schepperle・Böhm、PEXICの採点も維持する。

**段階。** 第三段階へは進まない。最終ポジショニングおよび最重要競合は確定しない。

**編集範囲.** 編集したのは文献詳細正本、FRAMEWORK、本PROGRESS_5だけである。`route_choice_rng_diagnostic.py`、その他の未追跡ファイル、新BATCH伝達メモ、BATCHメモ、NOTES_5、NOTES_6、PROGRESS_4、production、test、runner、研究スクリプト、実験出力は変更していない。Git操作は行っていない。

## 17. 新BATCH実装専用メモの新設と現行BATCH再形成検証（2026-12-27）

本節は新 BATCH 実装準備の進捗要約である。§14 の設計再検討記録は維持する。§15・§16 の先行研究記録は変更しない。形成契約の正本は BATCH メモ **§1H.28** である。実装・検証の詳細正本は `ORDER_EXCHANGE_NEW_BATCH_IMPLEMENTATION_NOTES.md` である。BATCH メモへの要約追記は **§1H.31** である。第5巻詳細設計と第6巻は、今回の現行 BATCH 再形成検証では変更していない。

**実施内容.** 新 BATCH 実装専用メモを新設した。現行 BATCH の同一 timestep 内再形成について、production 原典と小規模実動作を確認した。検証ファイルは `tests/test_batch_same_timestep_reformation.py` である。

**検証結果.** pytest は 1 passed。同一 timestep 内の BATCH再形成が確認された。最初の形成は東方向 N=3 で終わり、E4・W1・W2 が未割当で残った。東方向の通過 0 台により `east_in` が blocked_inlinks へ入った。同じ T=11 で W1 を Trigger とする再形成が起きた。Trigger除外された東方向の E4 が、再形成時の全方向候補抽出で候補になり、正式な service unit として登録された。W1 のみが通過した。最終 service queue は batch_id=0 の E1〜E3、batch_id=1 の W2、batch_id=2 の E4 である。

**採用済み方針.** A案として、再形成ごとに全World仮想計算を実行する基本方針を採用した。各再形成時点の確定済み assignment と service queue を仮想 World へ反映する。具体的な実装構造は未確定である。

**未実装.** 新 BATCH は未実装である。今回の現行 BATCH 検証を、新 BATCH の実装完了や動作検証と混同しない。N=1対FCFS完全一致は新 BATCH の正確性契約として維持する。

**次の作業.** 既存の確定設計を維持したまま、実装構造を具体化する。新旧切替 API、全 World 仮想計算の呼出単位、同一 T 内 snapshot 位置、再形成時の assignment / service queue 反映が含まれる。production 実装にはまだ着手しない。

**編集範囲.** 新規作成したのは `ORDER_EXCHANGE_NEW_BATCH_IMPLEMENTATION_NOTES.md` である。追記した既存文書は BATCH 詳細メモと本 PROGRESS_5 である。NOTES_5、NOTES_6、先行研究文書、production、runner、test、研究 output は変更していない。Git 操作は行っていない。

**追記（2026-12-30）:** 本節は 2026-12-27 時点の記録として維持する。その後の実装構造検討と小規模検証は本巻 **§18** に記録した。

## 18. 新BATCHのコピーWorld方式検討と小規模検証（2026-12-30）

本節は §17 に続く新BATCH実装準備の中間進捗である。§14・§17 と §15・§16 の記録は維持する。詳細は `ORDER_EXCHANGE_NEW_BATCH_IMPLEMENTATION_NOTES.md` **§12** にある。形成契約の正本は引き続き BATCH メモ **§1H.28** である。

**実施内容.** TVT-MP 全World baseline の呼出タイミングを原典で確認し、新BATCHの同一timestep再形成を扱う実装構造としてコピーWorld方式を検討した。

**検証結果.** 次の小規模 pytest 2 件がそれぞれ 1 passed であった。

- `tests/test_batch_copy_world_replay_consistency.py`: コピーWorldの形成・登録・通過試行を実Worldで同じ順序で再現し、最終状態の一致を確認した。
- `tests/test_batch_confirmed_assignments_to_reference_world.py`: 通過試行用Worldの累積確定BATCHだけを参照Worldへ反映し、物理状態が T 開始時点のまま保たれることを確認した。

いずれも現行 BATCH を使った小規模検証であり、新BATCHの全World仮想計算は含まない。

**設計状態.** 実World、通過試行用World、形成情報収集用Worldを分けるコピーWorld方式と、累積確定BATCHのみを反映する案は有力候補だが未採用である。到達点の主観的な目安は概算 7 合目程度である。新BATCHは未実装である。

**最大の未解決事項.** 累積確定BATCHを反映した参照Worldから、将来 30 timestep の全World仮想計算へ接続する方法。

**次の直接作業.** 既存 TVT-MP 全World仮想計算基盤の再利用範囲を確認する。snapshot 位置、Link.update、Node.update、BATCH 形成禁止、既存 service queue 処理、未割当 FCFS 処理の接続条件を調べる。production 実装にはまだ着手しない。

**編集範囲.** 編集したのは `ORDER_EXCHANGE_NEW_BATCH_IMPLEMENTATION_NOTES.md` と本 PROGRESS_5 だけである。BATCH 詳細メモ、NOTES_5、NOTES_6、先行研究文書、production、runner、test、研究 output は変更していない。Git 操作は行っていない。

**追記（2026-12-30）:** 本節はコピーWorld方式検討と小規模検証の記録として維持する。同日、新BATCHの形成対象基準時点を正式採用した。詳細は本巻 **§19**、BATCH 詳細メモ **§1H.28.15**、実装メモ **§12.8**。

## 19. 新BATCHの形成対象をT開始時点に確定（2026-12-30）

本節は §18 に続く新BATCHの設計判断要約である。§14・§17・§18 と §15・§16 の記録は維持する。形成契約の正本追記は BATCH 詳細メモ **§1H.28.15**、技術詳細は実装メモ **§12.8** である。

**確定判断.** 新BATCHでは、T開始時点、すなわち実時刻 T の Link.update前、Node.generate前、Node.update前の実 World を、形成対象Vehicle集合と形成対象位置の基準とする。同一timestep T の新規発生Vehicleは、その T の形成対象外とする。同一timestep T の上流Node通過による新規流入 Vehicle も形成対象外とする。全World仮想計算では、これらの Vehicle を通常どおり生成・移動させ、全 Node・全 Link の交通相互作用を維持する。

**採用理由.** 交通効率を優先し、BATCH構成員数の最大化を目的としない。T開始時点を基準にすることで、同一T内に形成対象が後から増えることを防ぎ、全対象 Node で共通の基準時点を維持する。最適な BATCH 台数は確定していない。交通効率の改善は未実証であり、今後の比較で評価する。

**未採用.** 更新前 snapshot 方式は引き続き未採用である。コピーWorld方式と累積確定BATCHのみ反映する案も未採用のままである。新BATCHは未実装である。

**次の作業.** 更新前 snapshot 方式に残る技術的制約を確認する。production 実装にはまだ着手しない。

**検索語:** 新BATCH、T開始時点、Link.update前、Node.generate前、Node.update前、形成対象Vehicle集合、形成対象位置、同一timestep、新規発生Vehicle、上流Node通過、交通効率、BATCH構成員数、全World仮想計算

**編集範囲.** 編集したのは BATCH 詳細メモ、`ORDER_EXCHANGE_NEW_BATCH_IMPLEMENTATION_NOTES.md`、本 PROGRESS_5 だけである。NOTES_5、NOTES_6、先行研究文書、production、runner、test、研究 output は変更していない。§15・§16 は変更していない。Git 操作は行っていない。

**追記（2026-12-31）:** 本節は T開始時点の形成対象確定の記録として維持する。同日以降に合意した新BATCHの継続通過規則は、本巻 **§20** に要約する。

## 20. 新BATCHの継続通過規則を確定（2026-12-31）

本節は §19 に続く新BATCHの設計判断要約である。§14・§17・§18・§19 と §15・§16 の記録は維持する。研究契約の正本は BATCH 詳細メモ **§1H.28.30**、技術詳細は実装メモ **§13** である。

**背景.** 現行 BATCH では、優先順位 2 位の BATCH が通過を開始しても、次 timestep には残存 service queue の先頭から再評価される。現行 BATCH で期待した交通効率改善が得られなかった原因候補として、この BATCH 継続優先の欠如が新たに明らかになった。過去の効率低下の主因と実証されたわけではない。

**確定判断.** 新BATCHでは、ある BATCH から 1 台以上通過した場合、その BATCH を Node ごとの継続対象とする。次 timestep 以降は、継続対象を残存 queue の元の順序より先に評価する。他方向が通過可能になっただけでは解除しない。未到着待ち、clearance 未充足、継続通過の成功では維持する。未到着待ちの追加的な時間上限は設けない。全構成員通過、または先頭車両の通常物理制約による通過不能で終了する。通常物理制約による解除時は、同じ timestep 内で残存 queue を元の先頭から再評価し、解除した inlink をその timestep の `blocked_inlinks` とする。継続状態と clearance 履歴は別に管理する。同じ方向の継続では方向切替 clearance は不要である。queue の元の順序は変えない。

**現行BATCH.** 毎 timestep の先頭再評価は変更しない。現行 production も変更しない。

**実装.** 新BATCH production は未実装である。継続対象の識別は Node ごとの `batch_id`、想定フィールドは `order_control_batch_continuing_id` を第一候補とする。フィールド名、関数配置、具体的な実装構造は未確定である。形成情報収集用Worldでも継続通過規則を適用する。案Aは第一候補のまま正式採用前である。継続状態のコピー・初期化・再現方法は未確定である。コピーWorld方式、案A、更新前 snapshot 方式は正式採用前である。形成対象を T開始時点とする確定設計は維持する。

**効果.** 新BATCHでは、形成方法の改善に加えて通過継続規則の改善を検討する。効果は今後の同一条件比較で評価する。実証済みとは書かない。

**次の作業.** 継続状態のコピー・初期化・再現を含む実装構造の確認を続ける。production 実装にはまだ着手しない。

**検索語:** 新BATCH、BATCH継続通過、継続対象、order_control_batch_continuing_id、service queue再評価、blocked_inlinks、clearance履歴、未到着待ち、通常物理制約、現行BATCH保全、未実装

**編集範囲.** 編集したのは BATCH 詳細メモ、`ORDER_EXCHANGE_NEW_BATCH_IMPLEMENTATION_NOTES.md`、本 PROGRESS_5 だけである。NOTES_5、NOTES_6、先行研究文書、production、runner、test、研究 output は変更していない。§15・§16 は変更していない。Git 操作は行っていない。

**追記（2027-01-02）:** 本節は継続通過規則確定の記録として維持する。その後の test 専用試作による実動作検証は、本巻 **§21** に要約する。

## 21. 新BATCH継続通過の小規模試作と実動作検証（2027-01-02）

本節は §20 に続く新BATCHの検証要約である。§14・§17〜§20 と §15・§16 の記録は維持する。研究契約の正本は BATCH 詳細メモ **§1H.28.30**、設計正本への最小追記は **§1H.28.31**、技術詳細は実装メモ **§14** である。

**検証結果.** `tests/test_new_batch_continuation_transfer_prototype.py` の最終 pytest は **12 passed in 20.85s** である。この結果は利用者が Terminal で実行して確認済みである。Copilot は試作 serve、物理移動、Visit 管理、時間進行、複数 Node helper、主要 assert の原典を Terminal 出力から独立確認済みである。本追記作業では pytest を再実行していない。

**現在地.** 新BATCHで正式確定した複数 timestep 継続通過規則について、test 専用試作による小規模実動作検証が成功した。試作は現行 `transfer_batch()` と現行 BATCH serve を変更せず、既存の `_transfer_one_vehicle_between_links()` を再利用する。継続対象がある場合は queue の元の順序を変えずにその BATCH を先に評価する。未到着待ちでは継続を維持する。通常物理制約による解除時は同じ timestep 内で残存 queue を再評価する。複数 Node では、各 Node が独立した継続状態を持ち、一方の通過が他方の継続状態を変えなかった。この 2 Node は交通流が直接接続されていない。現行 BATCH は次 timestep でも queue 先頭から再評価する対照を確認した。

**修正経緯.** 初回は 12 failed、次は 4 passed / 8 failed であった。原因は通過後 current visit が `None` になる正常動作の誤判定、Analyzer 初期化不足、手動配置 Vehicle の `VEHICLES_RUNNING` 未登録と `x_next` 不整合である。その後 12 passed となり、待機中 Node 通過処理の省略と、複数 Node で一方だけ先着した場合の処理省略を修正した。これらは test 側の準備・時間進行の修正であり、production の欠陥を示すものではない。

**未検証事項.** 新BATCH production への組込み、形成・再形成との統合、確定 BATCH 一括登録との統合、全World仮想計算との統合、未割当一時 FCFS との統合、上流 Node と下流 Node が直接接続する network、大規模 network、交通効率改善、計算負荷は未検証である。コピーWorld方式、案A、更新前 snapshot 方式、一括登録方式は正式採用前である。test 専用試作の成功を production 実装完了と混同しない。

**次の作業.** 今回確認した継続通過処理を、新BATCH production 実装構造へどう接続するかを確認する。production 実装にはまだ着手しない。

**検索語:** 新BATCH、継続通過試作、test専用serve、`_transfer_one_vehicle_between_links`、Visit管理、VEHICLES_RUNNING、複数Node独立継続、12 passed、production未実装

**編集範囲.** 編集したのは BATCH 詳細メモ、`ORDER_EXCHANGE_NEW_BATCH_IMPLEMENTATION_NOTES.md`、本 PROGRESS_5 だけである。NOTES_5、NOTES_6、先行研究文書、production、runner、test、研究 output は変更していない。§15・§16 は変更していない。Git 操作は行っていない。
