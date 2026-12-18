# ORDER_EXCHANGE_PROGRESS_5

本ファイルは TVT-MP 研究の進捗記録 **第5巻** である。

作成日: 2026-12-14

第4巻 `ORDER_EXCHANGE_PROGRESS_4.md` は歴史的記録として維持する。本文は削除しない。即時Uターン禁止の実装着手前の記録は第4巻 **§21.9.42** である。実装単位1〜9の最新状態は本巻と、詳細設計 `ORDER_EXCHANGE_TIME_VALUE_TRANSACTION_DESIGN_NOTES_6.md` を参照する。

第5巻詳細設計 §32.41.15 の「実装未着手」は 2026-12-09 時点の記述である。現在の実装状態ではない。本巻 **2026-12-14 初版**の「実装単位10未着手」も、当時の記録として維持する（§2 表の脚注、第6巻 §13.1）。

## 1. 現在地

即時Uターン禁止改修は、第5巻 §32.41.14 の11実装単位のうち **実装単位1〜10まで完了**（単位10は**3,000台禁止版 runner 作成・軽量検証**。3,000台 simulation **未実行**）である。

**実装単位11**の標準 **3,000台**正式監査・再実験は**未完了**である。準備として実施した **2,000台・即時Uターン禁止**の予備検証は、FCFS／TVT-MP／signalized × DUO 600秒／50秒の **6ケースすべて完走・監査済み**である（第6巻 §13.2・§20）。

**2,000台予備検証の最新状態:**

- **FCFS:** DUO 600秒 AWT 134.324秒、DUO 50秒 AWT 70.821秒。両ケース完走・内部即時Uターン 0・World／CSV 一致・正式出力成功
- **TVT-MP:** DUO 600秒 AWT 113.2935秒・取引成立 2112件、DUO 50秒 AWT 55.4795秒・取引成立 2513件。両ケース完走・FIFO 0・内部即時Uターン 0・監査一致・正式出力成功
- **signalized UXsim:** DUO 600秒 AWT 149.472秒、DUO 50秒 AWT 219.9755秒。両ケース完走・内部即時Uターン 0・監査一致・正式出力成功

**歴史（2026-12-17 追記時点）:** 当時は FCFS・signalized（DUO 600秒）完了、TVT-MP（DUO 600秒）を**実走行中・結果未確認**と記録した（§10.3 の歴史段落）。

研究**標準は 3,000台**。2,000台は短時間の予備検証である。2,000台結果を正式な 3,000台比較へ混入させない。DUO 600秒対50秒の**正式採用判断は未決**。即時Uターン禁止は50秒不採用を意味しない。単一 seed から一般的な方式間優劣を断定しない。

読み取り専用**反証レビュー**、baseline／Candidate **進路・到着時刻差**の記録、追加 test **A〜D**（4 passed）、Candidate 局所 **transfer の Link identity 小規模直接監査**（1 passed）まで実施済みである。詳細は第6巻 §6.6・§10.5・§15〜§17・§20。

最新の技術記録・詳細数値の正本は `ORDER_EXCHANGE_TIME_VALUE_TRANSACTION_DESIGN_NOTES_6.md` である。本巻は主要結果と再開地点の要約である。

**Git.** 利用者指定の最新 push 済みコミットは **`e8e9059`**（branch `feature/common-seed-rng-foundation`）。DUO 600秒禁止版 runner 3本・共通監査・関連 test・前回メモを含む。**DUO 50秒禁止版 runner 3本**は Git 保存対象として未確認。**本メモ更新では Git を操作していない。** 歴史記録の push 済み HEAD **`32fa619`** はそれ以前の状態である（§4・第6巻 §20.1）。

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

**履歴.** 単位10「未着手」は本巻初版（2026-12-14）時点の表である。単位11「未着手」は 2026-12-16 までの表である。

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

**Git基準（利用者指定・最新）。** branch `feature/common-seed-rng-foundation`、最新 push 済みコミット **`e8e9059`**。上記の DUO 600秒禁止版 runner・共通監査・関連 test・前回までの研究メモを含む。**本メモ更新では Git を操作していない。**

**DUO 50秒禁止版 runner（Git 保存対象として未確認）:**

- `research_scripts/run_fcfs_6x6_grid_2000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn_duo_update_50s.py`
- `research_scripts/run_signalized_uxsim_6x6_grid_2000_vehicle_common_seed_rng_prohibit_immediate_u_turn_duo_update_50s.py`
- `research_scripts/run_tvt_mp_6x6_grid_2000_vehicle_clearance_1_common_seed_rng_prohibit_immediate_u_turn_duo_update_50s.py`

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
- 実装単位10: 3,000台禁止版 runner 3本、内部36 True／外部24 False、py_compile・static validation PASS（第6巻 §13.1）。**3,000台 simulation・即時Uターン0件監査は未実施**。
- **2,000台・即時Uターン禁止予備検証（第6巻 §20）:** FCFS／TVT-MP／signalized × DUO 600秒／50秒の **6ケースすべて**完走・内部即時Uターン 0・World／CSV 一致・正式出力成功まで検証済み。詳細は §10・第6巻 §20.2〜§20.8。
- 反証レビュー: 標準3方式で silent bypass は未発見。全経路証明ではない（第6巻 §15）。
- baseline horizon 内未到着でも Candidate で同 horizon 内到着し得る可能性を撤回前結論から訂正（第6巻 §16）。実トレース確認は未実施。

## 6. 未確認事項

- **Candidate 局所 World の網羅的直接監査は未完了。** **2026-12-16:** 小規模十字路で `_transfer_one_vehicle_like_uxsim` の成功 transfer を Link object identity で監査した（§3・第6巻 §10.5）。**歴史:** 初版から「直接監査は未実施」と記載していた。driver 統合 test（`test_tvt_mp_candidate_u_turn_integration`）は研究 visit の `candidate_passage_timestep` と予測進路名、および実 World の旅行ログまでである。
- kind B を通常 `transfer_batch` から Level 2 へ載せる統合 test は未実施。現行 test は API 内部契約である。
- 正式星型 mimic への self-loop 構築は、既存の Link 名再利用制約のため未解決。判定自体は実 Node の共通判定へ委譲済み。
- `diagnostics` の古い Level 2 複製は未変更。
- リポジトリ全 test は未実行。
- 監査 JSON キー（第5巻 §32.41.16）。**追記:** 2,000台禁止版では共通監査モジュールと `immediate_u_turn_audit.json`／manifest キーを実装・使用済み（第6巻 §12・§20.1）。3,000台正式比較での最終確定は未了。
- DUO 更新 **50秒**の最終評価・**正式採用判断**は保留のまま（第5巻 §32.40・第6巻 §20.8・§20.9）。2,000台禁止版での 600秒対50秒比較は実施済みだが、採用を断定しない。
- 50秒化による方式間の差の**詳しい原因**（未確定）。
- **3,000台禁止版 runner の simulation 実走行**。
- **即時 Uターン 0 件の正式監査**（3,000台禁止版の新規 output）。2,000台の6ケースでは確認済み。
- **実装単位11**の標準 3,000台正式監査・再実験・比較。
- 複数 seed での結果の安定性。
- BATCH 本体の今後の改修。
- TVT-MP 取引成立率・候補形成数等の追加分析。
- **baseline と Candidate の到着時刻差**の実交通トレースによる発生確認。
- DUO 50秒禁止版 runner 3本の Git 保存対象確認（push 済み基準は **`e8e9059`**。本メモ更新では Git 未操作）。

## 7. 次に行う作業

1. **実装単位11**の標準 **3,000台**禁止版 simulation・正式監査・比較へ進む。新規 output を生成し、第6巻 §13.2 の指標を監査・比較する。既存600秒・50秒 output と既存非禁止版 output は変更しない。
2. DUO 更新 600秒対50秒の**正式採用判断**は未確定のまま保留する。2,000台結果だけで採用を断定しない（第6巻 §20.8・§20.9）。
3. 必要なら、TVT-MP 取引成立率等の追加分析、または複数 seed での安定性確認を検討する。**正式な 3,000台・3方式全体効率比較入力にはしない。**
4. Git 保存は利用者が別途判断する。本メモ更新では Git を操作していない。別件の `research_scripts/route_choice_rng_diagnostic.py` は**含めない**。

**履歴（2026-12-17 §7）。** 当時の次作業は、TVT-MP 2,000台禁止版の実走行完了待ち → 必要なら予備比較整理 → 実装単位11、であった。TVT-MP 600秒完走と DUO 50秒3方式を含む6ケース比較は完了済み（§10・第6巻 §20）。

**履歴（本巻初版 §7）。** 当時の次作業は実装単位10の runner 作成であった（完了済み、第6巻 §13.1）。

**履歴（2026-12-16 直前の §7）。** その時点の次作業は、Candidate 局所 transfer の Link identity 直接監査 test の実装であった。**完了**（第6巻 §10.5）。初版の「単位11の前に局所 World 全通過先監査を必須ゲートにしない」方針は維持する（網羅監査は §6 に残す。kind B 通常形成到達 test 等も必須ゲートにしない）。

**履歴（2026-12-16 §7）。** 当時の次作業は、identity test 等3ファイルの Git 保存のあと実装単位11準備、であった。

## 8. 詳細設計第6巻への参照

実装の関数、Case E の経路、最終防御6経路、test の確認範囲、修正履歴の原因は `ORDER_EXCHANGE_TIME_VALUE_TRANSACTION_DESIGN_NOTES_6.md` を読む。2,000台・即時Uターン禁止の予備検証の詳細は同書 **§20** である。

設計契約の原文は第5巻 §32.41 を読む。第6巻は第5巻の本文を置き換えない。

## 9. 旧進捗第4巻との関係

第4巻は、TVT-MP の実験・診断・文献メモ、および即時Uターン発見から実装着手前（§21.9.42）までの進捗である。

第4巻の「実装未着手」「次は実装単位1」は当時の再開地点である。本巻初版時点の再開地点は実装単位10であった。現在の再開地点は本巻 **§7**（**実装単位11**の 3,000台正式監査。DUO 600秒対50秒の正式採用判断は未確定のまま）である。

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
