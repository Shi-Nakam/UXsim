# TVT-MP 時間価値取引型交差点管理 詳細設計メモ 第5巻

作成日: 2026-10-08

- **2026-11-14 最新参照:** TVT-MP **clearance=0** 正式実行、participating **VOT・取引role・Q5・Top 1%**、buyer局所効果とFCFS比旅行全体効果の分離、nonparticipating 600台のFCFS比較、**30反復** seed設計、**最初の経路分岐**乱数監査の **最新正本**は **§32**。進捗の最新再開地点は `ORDER_EXCHANGE_PROGRESS_4.md` **§21.9.19**。**§31.22** / **§21.9.18** は TVT-MP clearance=0 実行前の **歴史的記録**として維持する。旧節の「未実行」は現在の未実行を意味しない。**次の直接作業**は seed・経路選択乱数の **読取り専用原典監査**である。
- **2026-11-14 追記（route-choice乱数原典監査完了）:** FCFS対TVT-MP **route-choice乱数対応**の原典監査結果、全体判定 **NOT_GUARANTEED_BY_CURRENT_CODE**、仮想World判定 **NO_DIRECT_VIRTUAL_TO_REAL_RNG_CONTAMINATION_FOUND**、**4方式共通seed/RNG基盤**方針の **最新正本**は **§32.17〜§32.19**。進捗の最新再開地点は **§21.9.20**。**§32.1〜§32.16** / **§21.9.19** は原典監査前の **歴史**。keyed randomization は **暫定分類2・未採用・未実装**。診断の安全性・結果不変性・必要情報取得を検証後に確定する。
- **2026-11-14 追記（route-choice RNG診断の第一層・第二層反証完了）:** production変更なしの **route-choice RNG診断**を実装し、第一層と第二層の不変性反証が完了した。**最新正本**は **§32.20**。進捗の最新再開地点は `ORDER_EXCHANGE_PROGRESS_4.md` **§21.9.21**。**§32.17〜§32.19** と **§21.9.20** は診断実装前の **歴史的記録**。**production seed/RNG改修は未着手**。**seed改善は未完成**。keyed randomization は **暫定分類2・未採用・未実装**。**次の直接作業**は、3,000台へ全面適用せず、限定した FCFS対TVT-MP route-choice RNG監査を設計すること。
- **2026-12-01 最新参照:** clearance=1 の FCFS、TVT-MP nonparticipating 20%、50% Pattern A、50% Pattern B complement、80% complement-of-20 の確定設計、監査契約、横断結果、解釈規則の **最新正本**は **§32.35**。進捗の最新再開地点は `ORDER_EXCHANGE_PROGRESS_4.md` **§21.9.36**。**§32.34** の「Pattern A 実行中、Pattern B 未実行、80% 未着手」と **§21.9.35** の同旨は、2026-11-29 時点の **歴史**である。clearance=0 の三方式比較は **§32.34** のまま有効。transaction 2,465 は clearance=0 の値であり、clearance=1・20% の 4,233 と混同しない。
- **2026-12-02 最新参照:** 2,000 台・20% nonparticipating・clearance=1・traffic seed 0 の Top 1% 分析、3,000 台 Top 1% との方向性比較、局所正・最終悪化 6 台、`route_conditional_minimum_trip_time_s` 定義確認、traffic seed 0〜4 反復準備の **最新正本**は **§32.36**。進捗の最新再開地点は `ORDER_EXCHANGE_PROGRESS_4.md` **§21.9.37**。**§32.32.7〜§32.32.8** の 3,000 台 Top 1% は引き続き有効。
- **2026-12-03 追記（未コミット保留）:** `research_scripts/route_choice_rng_diagnostic.py` の作業ツリー差分の正体と保留判断の **正本**は **§32.37**。進捗は `ORDER_EXCHANGE_PROGRESS_4.md` **§21.9.38**。
- **2026-12-04 最新参照:** **2000 vehicle**／**2000台**・clearance=1・20% nonparticipating・**traffic seed** 0〜4 横断事後分析（network-wide、**participating Top1%**、常勝組／不安定組、**local positive final worsened**、**nonparticipating** Top4%／All400、**final saving**／**local saving** 分布、**freeriding**／**free riding**、**benefit retention**）の **正本**は **§32.38**。**§32.36**／**§21.9.37** は seed 0 中心・反復準備の記録として維持。**§32.37**／**§21.9.38** は未コミット保留のまま。
- **2026-12-06 当時の参照:** TVT-MP **実システム**想定を発端とする **UXsim 経路情報更新**見直し（`duo_update_time` **600秒→50秒**）の方針記録は **§32.39**。進捗の当時記録は **§21.9.40**。本文の「runner **未着手**」は **2026-12-06 時点**の状態であり、その後の trial 実行と即時Uターン発見の最新正本ではない。
- **2026-12-08 当時の参照:** 内部十字路の**即時Uターン**発見・600秒／50秒監査・採用方針・設計前状態の記録は **§32.40**。進捗の当時記録は **§21.9.41**。§32.40.10 の「詳細設計未着手」は **2026-12-08 時点**の状態である。
- **2026-12-09 最新参照:** 内部十字路**即時Uターン禁止**の**実装前確定設計**（共通判定、`route_next_link_choice` だけでは不足、**Candidate局所計算**・**BATCH Level 2**、**保存済み進路**／**仮進路**、**fail-fast**、**common-seed RNG**、test・監査）の **最新正本**は **§32.41**。進捗は `ORDER_EXCHANGE_PROGRESS_4.md` **§21.9.42**。発見・数値監査は **§32.40** を維持。production **未変更**、実装 **未着手**。§32.40 の 50秒最終評価保留は維持。既存 600秒・50秒 runner／output は変更しない。**文書の独立確認・コミット・push 完了まで実装へ進まない**（**§32.41.15**）。

## 1. 本文書の位置づけ

本書は、TVT-MPの内部実装設計に関する詳細設計メモ第5巻である。

第1巻から第4巻は、TVT-MPの設計、実装、検証、変更経緯を記録した歴史的設計文書として維持する。

第4巻までに確定した既存契約は、利用者による新しい設計判断または原典確認に基づく明示的な変更がない限り覆さない。

本書は、第4巻末尾の次の節から継続する。

- 「Vehicle summary tableの重複列整理と第5巻への移行（2026-10-08）」

本書は、初期小規模trial以後に発見された追加不具合、研究出力schema変更、正式実験前の実装改善、および今後の追加実装設計の正本とする。

過去の設計を変更する場合は、過去記述を削除または書換えず、次を新しい節へ明記する。

- 変更対象となる旧契約
- 変更が必要になった観察事実
- 原因
- 新しい正式契約
- 変更しない既存契約
- 実装影響
- テスト契約
- 過去記述の最新参照先

## 2. 他文書との役割分担

### 第1巻から第4巻

- 過去の詳細設計と実装経緯
- 当時の確定事項
- 歴史的記録
- 第4巻末尾までの最新契約

### 第5巻

- 初期小規模trial以後の新しい内部実装設計
- trialで発見された追加不具合
- 研究出力schemaの変更
- 正式実験前の追加設計
- 第4巻までの契約を変更する場合の最新正本

### TVT_MP_EXPERIMENT_DESIGN_NOTES.md

- 実験条件
- 研究ネットワーク
- 需要
- VOT
- seed
- trial条件
- 正式実験条件
- 実験結果と観察事実
- 実験出力の保存方針

### ORDER_EXCHANGE_PROGRESS_3.md

- 作業工程
- 現在地
- BLOCKER
- 正本の案内
- Git状態
- 次の再開地点

実験の結果から実装変更が必要になった場合は、実験設計メモに観察事実を記録し、第5巻に原因、正式契約、修正仕様、テスト契約を記録し、進捗第3巻へ現在地を記録する。

## 3. 第5巻開始時点の状態

第5巻開始時点では、初期小規模trialは次の状態まで到達している。

- 2流入1流出の単車線合流
- 車両10台
- participating 8台
- nonparticipating 2台
- 評価期間T=0からT=299
- internal TSIZE 330
- baseline horizon 30
- candidate Visit数上限10
- 全車両がtrip完了
- World.Tは300
- evaluation end検査はすべて成功
- 成立取引は2件
- 2件ともEX_POST_FEASIBLE
- buyer 2件はいずれも個人事後評価でSATISFIED
- 研究出力5表とtrial補助3ファイルを生成済み

trial実行過程で、次の追加不具合を発見し、修正または修正設計を行った。

### participation mapping母集団不足

- 意思決定窓内Visitだけをmappingしていた
- candidate集合が意思決定窓外Visitを含み得た
- mappingをalignment済みresolved undetermined Visit全件へ拡張した
- 意思決定窓、candidate集合、leading nonparticipating契約は変更していない

### binding transferのroute_next_link属性未作成

- binding Visitにはbaseline由来の正式進路が保存済みだった
- local Vehicleのroute_next_link属性が未作成で直接参照が失敗した
- 属性未作成をNone相当として扱うよう修正した
- 実際の通過先は引き続きbinding Visitの正式進路である
- route_next_link_choiceは呼ばない

### outlink boundaryの不要なroute_next_link保存

- outlink boundary処理はroute_next_linkを進路判断に使用しない
- Vehicle.end_tripもroute_next_linkを変更しない
- snapshotとrestoreから不要なroute_next_link保存・復元を削除した

### trial scriptのWorld.T表示

- シミュレーションと出力生成は成功していた
- 最後の画面表示へworld_tを渡していなかった
- verify_evaluation_endの返却値へworld_tを追加した

## 4. Vehicle summary tableの最新schema変更

第4巻末尾の最新契約に従い、次を実装予定とする。

- Vehicle表のtransaction_countを維持する
- Vehicle表のtrade_scope_visit_countを削除する
- Transaction表のtrade_scope_visit_countは維持する
- tvt_mp_vehicles.csvからtrade_scope_visit_count列を削除する
- 不成立候補を含む本来のtrade scope回数は、現時点では新設しない

この変更の詳細な理由、調査結果、実装対象、テスト契約は、第4巻末尾の次の節を正本とする。

- 「Vehicle summary tableの重複列整理と第5巻への移行（2026-10-08）」

## 5. 第5巻開始時点の次の直接作業

次の直接作業は、第5巻の新設確認後、進捗第3巻へ次を記録することである。

- 第4巻の主要設計追記を終了したこと
- 第5巻を新しい内部実装設計の正本として新設したこと
- Vehicle表schema変更の実装前設計が第4巻末尾にあること
- 現在の未コミット本番修正とテスト修正
- trial完走
- 次の実装対象
- 最新再開地点

その後、文書をTerminalで独立確認する。

CursorはGit操作を行わない。

diagnostics/order_control.zipには触れない。

# 初期小規模trial修正・Vehicle表schema変更の実装結果（2026-10-08）

## 1. participation mapping母集団修正

変更対象:

- `uxsim/order_control_tvt_mp_driver.py`
- private helper `_build_participation_mapping`

実装結果:

- 意思決定窓によるmapping除外を削除した
- alignment済み`resolved_undetermined_visits`全件をmappingへ登録するよう変更した
- 参加情報は引き続き`_read_participation`から取得する
- declared VOTを参加判定へ使用しない
- VOT 0を不参加扱いしない
- 欠落をTrueまたはFalseとして推測しない
- 意思決定窓、candidate集合、leading nonparticipating、right-of-entryの契約は変更していない

テスト:

- 既存driver mappingテストを新しい母集団へ更新した
- 意思決定時点TのVisitとT+7のVisitもmappingへ含むことを確認した
- driver専用テスト31件成功
- 関連するcandidate Visit set、leading nonparticipating、concrete buyerテスト117件成功

## 2. binding transferのroute_next_link属性未作成修正

変更対象:

- `uxsim/order_control_tvt_mp_candidate_binding_transfer.py`

原因:

- binding Visitにはbaseline由来の正式な`route_next_link_name`が存在した
- local Vehicleの`route_next_link`属性が未作成の場合、直接参照が`AttributeError`になった

実装結果:

- 直接参照を`getattr(local_vehicle, "route_next_link", None)`へ変更した
- 属性未作成と値Noneを、正式進路との不一致検査では同じ状態として扱う
- 実際の通過先は引き続きbinding Visitの正式進路である
- `route_next_link_choice()`は呼ばない
- local Vehicleが別outlinkを明示している場合の`RuntimeError`は維持した

回帰テスト:

- `test_missing_route_next_link_attribute_uses_formal_binding_route`
- 属性を明示的に削除したVehicleが、binding Visitの正式進路へ通過することを確認した
- binding transferテスト16件成功

## 3. outlink boundaryの不要なroute_next_link保存削除

変更対象:

- `uxsim/order_control_tvt_mp_candidate_outlink_boundary.py`

確認結果:

- outlink boundary処理は`route_next_link`を進路判断に使用しない
- `Vehicle.end_trip()`も`route_next_link`を変更しない
- したがって、処理前状態への保存と失敗時の復元は不要だった

実装結果:

- `_snapshot_outlink`から`route_next_link`保存を削除した
- `_restore_outlink_snapshot`から`route_next_link`代入を削除した
- 属性未作成をNoneとして保存する方法は採用しなかった
- 処理前に存在しなかった属性を復元時に新設しない

回帰テスト:

- `test_missing_route_next_link_attribute_does_not_block_outlink_boundary_processing`
- 属性未作成Vehicleでも観測流出処理が完了することを確認した
- 処理後も不要な`route_next_link`属性を新設しないことを確認した
- outlink boundaryテスト22件成功

## 4. Vehicle summary tableのschema変更

変更対象:

- `uxsim/order_control_tvt_mp_research_output.py`
- `tests_order_control_tvt_mp_research_output.py`

実装結果:

- `OrderControlTvtMpResearchOutputVehicleRow`から`trade_scope_visit_count`を削除した
- `_build_vehicle_rows`から同列の代入を削除した
- Vehicle表の`transaction_count`を維持した
- `_distinct_transaction_count_for_vehicle`を維持した
- Transaction表の`trade_scope_visit_count`を維持した
- 代替列は追加していない

CSV契約:

- 最新の`tvt_mp_vehicles.csv`には`trade_scope_visit_count`が存在しない
- `transaction_count`は存在する
- `tvt_mp_transactions.csv`には`trade_scope_visit_count`が存在する
- Vehicle表だけを変更し、Visit表、Transaction表、Node表、Scenario表は変更していない

テスト:

- Vehicle表の旧assertionを2件削除した
- `transaction_count == 2`の期待は維持した
- assigned-only Vehicleの`assigned_visit_count == 1`の期待は維持した
- 研究出力テスト37件成功
- actual passage、individual ex-post evaluation、research outputの関連テスト251件成功

## 5. trial scriptの修正

変更対象:

- `research_scripts/run_tvt_mp_small_scale_initial.py`

### World.T表示

- `verify_evaluation_end()`の返却辞書へ`"world_t": world.T`を追加した
- evaluation end検査内容は変更していない
- 最後のconsole summaryで`World.T = 300`を表示できるようになった

### 計時記録

問題:

- `manifest.json`と`run_summary.txt`を書いた後で、`trial_auxiliary_write`と`script_total`を確定していた
- そのため保存済みファイルでは両値が0になっていた

修正:

- 補助ファイルの初回保存後に計時値を確定する
- 確定後、`manifest.json`と`run_summary.txt`だけを再保存する
- `vehicle_vot.csv`と研究用CSVは再保存しない
- 追加の計時fieldは作成していない
- 最後のメタデータ再保存時間は、確定済み計時値へ再算入しない

確認結果:

- `trial_auxiliary_write = 0.0006`秒
- `script_total = 22.6735`秒
- 保存済み`run_summary.txt`へ非ゼロ値が記録された

## 6. 最新schemaでのtrial再実行

出力directory:

- `research_outputs/trial/tvt_mp_small_scale_initial_seed_1_vehicle_schema_v2`

結果:

- 全10台がtrip完了
- `World.T = 300`
- evaluation end検査はすべて成功
- TVT-MP driver呼出回数は設定上300回
- 成立取引2件
- T=14およびT=18
- 2件とも`EX_POST_FEASIBLE`
- buyer 2件はいずれも個人事後評価で`SATISFIED`
- 研究出力5表と補助3ファイルを生成した
- console summaryまで正常終了した

最新Vehicle CSV headerでは、

- `transaction_count`を確認した
- `trade_scope_visit_count`が存在しないことを確認した

最新Transaction CSV headerでは、

- `trade_scope_visit_count`が維持されていることを確認した

## 7. 最終回帰確認

次を実行した。

```text
python -m pytest tests_order_control_tvt_mp*.py -q --tb=short
```

結果:

```text
1312 passed in 42.61s
```

- 失敗0件
- TVT-MP関連テスト全体が成功した
- 過去に個別実行したテスト件数との重複合算は行わない
- 1,312件を現時点の最終一括回帰結果とする

## 8. 変更しない契約

今回の修正で、次は変更していない。

- 意思決定窓
- candidate集合
- leading nonparticipating
- right-of-entry
- formal route
- buyer、seller、nonparticipatingの役割契約
- 金銭精算
- 0円取引記録
- trade ex-post evaluation
- individual satisfaction
- 順位台帳
- 実通過履歴
- evaluation end
- Transaction表のtrade scope件数
- trialのネットワーク、需要、VOT、seed、horizon

## 9. 現在のBLOCKER

- 初期小規模trialの完走に対するBLOCKERはない
- 発見済みの本番不具合は修正・回帰済み
- Vehicle schema変更も実装・テスト・出力確認済み
- trial計時記録問題も修正・再出力確認済み

正式実験条件の未確定事項は、実装BLOCKERではなく実験設計上の今後の判断事項である。

## 10. 最新再開地点

- 本節への記録完了
- 回帰テスト完了
- TVT-MP関連一括回帰1,312件成功
- 最新schemaでtrial完走
- 最新Vehicle CSVとTransaction CSVのheader確認済み
- 保存済み計時値確認済み

次の直接作業は、実験設計メモと進捗第3巻へ、実装・回帰・最新trial確認結果を反映することである。

その後、変更対象と出力保存方針を確認し、コミット対象を整理する。

Git操作は利用者がTerminalで行う。

`diagnostics/order_control.zip`には触れない。

# TVT-MP意思決定過程の診断方式と監査用ネットワーク構想（2026-10-09）

**2026-10-09更新注記:** 本節は、診断方式と監査用ネットワーク構想を記録した時点の歴史的記録として維持する。wrapper方式、非干渉契約、出力4ファイル、候補段階の分離、選択理由の監査、将来の4交差点監査用ネットワーク構想は、引き続き有用な診断設計である。診断scriptは実際に作成・実行された。診断の詳細化により、TVT順位適用baseline forkの順位未確定Visitが通常合流で選択される問題を発見した。問題は、その通過試行方式に限定する。generic baseline fork、real World、candidate local virtual calculationは今回の問題ではない。

本節の次の記載を、現在の再開指示として読まない。「本番コード変更なし」「既存テスト変更なし」「次の直接作業は新規診断scriptの実装前設計または実装」「本番処理結果が既存trialと一致することをそのまま確認する」記載。最新契約では、本番コード修正後にtrialを再実行し、baseline通過時刻、candidate通過時刻、`G`、`R`、surplus、取引成立、支払・補償、実通過結果を再評価する。最新正本は詳細設計第4巻末尾の「TVT順位適用baseline forkの順位未確定Visit通過契約の変更（2026-10-09）」。最新進捗は進捗第3巻末尾の「TVT順位適用baseline forkの順位未確定Visit契約変更を採用（2026-10-09）」。T=13、T=14、T=18、T=21の取引成立・不成立を、現時点で交通上妥当と結論づけない。未追跡の診断scriptにはbaseline詳細を追加する途中変更があり、Node全体の順位とcandidate local rankを混同しない修正が必要である。新しいbaseline契約が実装されるまで、診断scriptの追加修正と再実行を停止している。生成済み診断出力は暫定結果である。通過試行契約は既存FCFSと同じ考え方を採用するが、実装共通化は未確定である。現在の次の直接作業は、既存FCFSコードとTVT順位適用baseline forkへの適用可能性の読み取り専用調査である。

## 1. 診断の目的

- 初期小規模trialは評価終了まで完走し、研究出力も正常に生成できた
- ただし、完走したことだけでは、TVT-MPの候補形成、候補別評価、最終候補選択が正しかったことを確認したことにはならない
- 現時点では、車両がどのように流れ、どの候補が形成され、各候補がどのように評価され、なぜ最終候補が選ばれたかを、人間が一連の流れとして確認できていない
- 正式実験へ進む前に、簡素なネットワークでTVT-MPの意思決定過程を監査する
- 監査の目的は、多数の体系的シナリオを網羅することではない
- 簡素なネットワーク上で、VehicleのOD、出発時刻、参加属性、VOTなどを柔軟に変更し、TVT-MPの処理が正式契約どおりかを人間が追跡することが目的である
- Vehicleの走らせ方は試行的・探索的でよい
- 一方、各試行で確認する項目は固定し、候補形成から実通過までを同じ観点で検証する

## 2. 最初に監査するネットワーク

最初の診断では、新しい複雑なネットワークを作らず、既に完走した次の初期小規模trialを再利用する。

- 2流入1流出
- 単車線合流
- 対象Nodeは1つ
- Vehicleは10台
- participatingは8台
- nonparticipatingは2台
- 評価期間はT=0からT=299
- internal TSIZEは330
- baseline horizonは30
- candidate Visit数上限は10
- 交通seedは0
- VOT seedは1
- 成立取引はT=14とT=18の2件

最初にこの条件を使う理由:

- 既に完走結果がある
- 研究出力と事後評価結果がある
- 取引成立時刻が既知である
- 0円取引と正の支払を伴う取引の両方が含まれる
- 最終的な成立取引と実通過結果を、診断結果と照合できる
- 新ネットワーク固有の問題と診断方式の問題を混同せずに済む
- 診断方法を確立してから、将来の4交差点ネットワークへ転用できる

T=14とT=18だけを事前指定して捕捉する方式は採用しない。

全意思決定timestepを監視し、候補形成時刻を既存resultから自動的に識別する。

## 3. 読み取り専用調査の結論

読み取り専用調査により、次を確認した。

- TVT-MP driverは、候補形成から最終適用までの各段階で、結果オブジェクトを順番に作成している
- 各段階のresultは、後段resultから前段resultへ参照を辿れる構造になっている
- 候補形成、FIFO検査、候補別局所仮想計算、経済評価、最終選択、支払・補償、最終順位の情報は、driver処理中には取得可能である
- 通常の`World.exec_simulation()`は、各timestepで`run_tvt_mp_driver(W)`を呼ぶが、その戻り値を保存せず捨てている
- 情報が計算されていないのではなく、通常simulation経路ではdriver戻り値を利用していない
- したがって、本番コードへ恒久的な診断registryやCSV出力を追加しなくても、診断用script側で戻り値を捕捉できる

## 4. 本番コードを変更しない方針

診断目的のために、次は変更しない。

- `uxsim/uxsim.py`
- `uxsim/order_control_tvt_mp_driver.py`
- その他のTVT-MP本番コード
- 本番研究出力schema
- World上の恒久registry
- Vehicle上の恒久診断属性
- 通常の正式実験経路

本番コードへ次の仕組みは追加しない。

- 全候補の恒久保存
- 毎timestepの詳細診断ログ
- 診断CSVの直接書出し
- candidate local Worldの保持
- liveな統括stateの保持
- 正式実験でも動作する診断callback
- 通常実行時の候補詳細コピー

理由:

- 正式実験の処理時間とメモリ使用量を増加させない
- 本番コードを診断目的で複雑化しない
- 交通制御処理と診断出力処理を分離する
- 診断用scriptを実行しない通常simulationには影響を与えない

## 5. 既存trial scriptを変更しない方針

次の既存scriptは変更しない。

- `research_scripts/run_tvt_mp_small_scale_initial.py`

同scriptは、moduleとしてimportした場合に`main()`が自動実行されないことを確認した。

末尾の`if __name__ == "__main__":`により、次はmodule import時に実行されない。

- directory作成
- 出力directory存在確認
- World構築
- Vehicle追加
- simulation
- CSV生成
- 補助ファイル生成

診断用scriptは既存trial scriptの`main()`を呼ばない。

次の関数と定数を再利用する。

- trial条件を定義する定数
- `VEHICLE_SPECS`
- `generate_vehicle_vots`
- `build_vehicle_vot_records`
- `build_world_and_network`
- `add_vehicles_to_world`
- `verify_evaluation_end`
- 評価期間、horizon、seed、Link長、自由流速度等の既存設定

既存trial scriptの`TRIAL_OUTPUT_DIR`は使用しない。

## 6. driver wrapperによる捕捉方式

診断用scriptで、次のmodule属性を一時的にwrapperへ差し替える。

- `uxsim.order_control_tvt_mp_driver.run_tvt_mp_driver`

`World.exec_simulation()`はsimulation loop開始前にlocal importを行うため、`world.exec_simulation()`を呼ぶ前にmodule属性を差し替えれば、既存UXsim処理はwrapperを取得する。

wrapperの正式契約:

1. 元の`run_tvt_mp_driver(real_W)`を1回だけ呼ぶ
2. 元driverが返したresultを診断用の単純値へ変換する
3. 元driverと同じresultオブジェクトをそのまま返す
4. World、Vehicle、Link、Node、順位台帳、registry、RNGへ代入しない
5. resultを変更しない
6. driverを二重実行しない
7. driverの呼出時刻を変更しない
8. simulation終了後に元のmodule属性へ戻す

概念的な処理順:

    original_run_tvt_mp_driver = driver_module.run_tvt_mp_driver

    def diagnostic_run_tvt_mp_driver(real_W):
        result = original_run_tvt_mp_driver(real_W)
        extract_plain_diagnostic_values(real_W.T, result)
        return result

    driver_module.run_tvt_mp_driver = diagnostic_run_tvt_mp_driver

    try:
        world.exec_simulation()
    finally:
        driver_module.run_tvt_mp_driver = original_run_tvt_mp_driver

`try/finally`を必須とする。

simulationまたは診断変換で例外が発生した場合でも、元のdriver関数を必ず復元する。

差替え対象は`uxsim.order_control_tvt_mp_driver.run_tvt_mp_driver`だけとする。

`uxsim.py`側や別moduleの参照を追加で差し替えない。

## 7. 本番処理への非干渉契約

診断wrapperは次を変更しない。

- driver呼出回数
- driver呼出timestep
- baseline fork
- candidate Visit集合
- right-of-entry
- concrete buyer候補形成
- general trade rank
- FIFO検査
- candidate local仮想計算
- 経済評価
- 候補選択
- local RNG
- 支払・補償
- 最終順位
- atomic apply
- World更新
- evaluation end
- research output

wrapperは元driver実行後にresultを読み取る。

診断用の選択理由導出では、乱数を再実行しない。

結果に記録された選択候補と`rng_was_used`を使用する。

診断用値変換は、result内のtuple、dataclass、記録用dictを読み取るだけとし、既存containerへ要素を追加・削除しない。

## 8. driver resultの正式な参照連鎖

`OrderControlTvtMpDriverResult.atomic_apply_set_result`が`None`でない場合、次の参照連鎖から各段階を取得できる。

    result.atomic_apply_set_result
      .final_consistency_validation_set_result
        .final_rank_set_result
          .payment_and_compensation_set_result
            .candidate_selection_set_result
              .economic_evaluation_set_result
                .local_virtual_calculation_set_result
                  .fifo_inspection_set_result
                    .general_trade_rank_set_result
                      .concrete_buyer_candidate_set_result
                        .inlink_candidate_physical_order_result
                          .candidate_visit_set_result
                            .right_of_entry_selection_result
                              .leading_confirmation_result
                                .arrived_confirmation_result
                                  .alignment_fork_result
                                    .fork_result

各段階の主要なNode別結果:

- final rank:
  `node_final_rank_results`
- payment and compensation:
  `node_payment_and_compensation_results`
- candidate selection:
  `node_candidate_selection_results`
- economic evaluation:
  `node_economic_evaluation_results`
- local virtual calculation:
  `node_local_virtual_calculation_results`
- FIFO inspection:
  `node_fifo_inspection_results`
- general trade rank:
  `node_trade_rank_results`
- concrete buyer candidate set:
  `node_concrete_buyer_candidate_set_results`
- candidate Visit set:
  `node_candidate_set_results`

候補identityは、対象Node名と`buyers_sorted`の組合せとして扱う。

同じNode内では、`buyers_sorted`が候補を識別する正式な列である。

## 9. 取得できる情報

### 意思決定と候補形成前

- 意思決定timestep
- 対象Node
- candidate Visit setの`build_status`
- right-of-entry Visit
- right-of-entryのbaseline passage timestep
- candidate Visit集合
- candidate Visit数
- candidate VisitごとのVisitKey
- vehicle ID
- inlink名
- baseline arrival timestep
- arrival tiebreaker
- baseline passage timestep
- route next link名

### concrete buyer候補

- 全`concrete_buyer_candidate_sets`
- 各候補の`buyers_sorted`
- inlinkごとのbuyer prefix
- build status

### general trade rank

- buyers
- sellers
- nonparticipating Visits
- last buyer rank
- trade scope
- trade order
- Visitごとのtrade rank

### FIFO検査

- 全候補のFIFO TrueまたはFalse
- FIFO False候補が局所仮想計算へ進まなかったこと
- FIFO Falseは経済的不成立と区別して記録する

### candidate local仮想計算

FIFO True候補について、次を取得できる。

- resolved
- unresolved
- stop reason
- unresolved reasons
- required passage records
- traffic observation records
- baseline passage timestep
- candidate passage timestep
- 仮想timestepごとの結果
- 最終交通状態の凍結記録
- economic required passages完了時刻
- all trade scope passages完了時刻

### 経済評価

resolved候補について、次を取得できる。

- buyerごとのVisitKey
- declared VOT
- baseline passage timestep
- candidate passage timestep
- expected time saving
- gross time value `G_b`
- sellerごとのVisitKey
- declared VOT
- baseline passage timestep
- candidate passage timestep
- expected waiting increase
- required compensation `R_s`
- total buyer value `G`
- total required compensation `R`
- surplus
- economically feasible
- infeasibility reasons

### 最終選択

- selection status
- selected candidate
- `rng_was_used`
- selected candidateのidentity
- 候補なし
- 全候補経済的不成立
- 最大surplusによる選択
- buyer数による第2順位比較
- 最終同率時のlocal RNG選択

### 選択後

- buyerごとの支払額
- sellerごとの補償額
- final rank status
- 最終確定Visit
- final local rank
- formal route
- finalization source
- selected candidate由来かbaseline由来か

## 10. 候補段階を混同しない契約

次の件数と状態を別々に記録する。

- candidate Visit集合が形成されたか
- concrete buyer候補が形成されたか
- general trade rank候補が形成されたか
- FIFO True候補が何件か
- FIFO False候補が何件か
- resolved候補が何件か
- unresolved候補が何件か
- 経済評価対象候補が何件か
- economically feasible候補が何件か
- 最終選択候補があるか

次を混同しない。

- candidate Visitなし
- right-of-entryなし
- baseline情報不足
- concrete buyer候補なし
- FIFO違反
- local仮想計算未解決
- buyer非正価値
- buyer価値合計が必要補償未満
- 経済的成立候補なし
- 成立候補間の比較で非選択
- 最終同率抽選で非選択

## 11. 捕捉するtimestep

`decision_summary.csv`には、T=0からT=299まで、全300 timestepについて対象Nodeごとの概要を記録する。

候補なしtimestepも省略しない。

理由:

- candidateが作られなかった理由を確認できる
- right-of-entryなしと情報不足を区別できる
- 候補形成開始時刻を確認できる
- 同じVisitが繰り返し不要に評価されていないか確認できる
- T=14とT=18を事前に知っていることへ依存しない

候補明細は、candidate Visit集合またはconcrete buyer候補が存在するtimestepだけ記録する。

300件のdriver resultオブジェクト自体はリストへ保存しない。

各wrapper呼出中に、必要情報を文字列、数値、bool、None、list、tuple、dictなどの診断用単純値へ変換し、元resultへの参照を残さない。

## 12. live object保持に関する確認

次を原典確認した。

- `OrderControlTvtMpDriverResult`はlive traffic objectを保持しない
- `OrderControlTvtMpCandidateLocalVirtualCalculationResult`はlive local Worldやlive traffic objectを保持しない
- candidate local最終結果は、名前、VisitKey、時刻、数値等の独立したfrozen記録を保持する
- `OrderControlBaselineForkResult`はfork Worldを保持しない
- `OrderControlBaselineCollector`はfork Worldへの参照を保持しない
- baseline collectorはVehicleオブジェクトではなく、Vehicle名、Vehicle ID、Node名、Link名、Visit ID、時刻等の記録を保持する
- mutableな準備stateにはreal Worldとfork Worldが存在するが、最終fork resultへは保持されない

したがって、既存resultは診断に利用可能である。

ただし、不要な参照連鎖とメモリ消費を避けるため、driver result自体を長期保持せず、その場で単純値へ変換する方針を採用する。

## 13. 選択理由の診断用導出

選択理由は本番resultへ文章として保存されていない。

診断用scriptで、既存の全経済評価結果、selected candidate、`rng_was_used`から次を導出する。

### `no_economically_feasible_candidate`

- selection statusが`NO_ECONOMICALLY_FEASIBLE_CANDIDATE`
- selected candidateがNone
- economically feasible候補が0件

### `unique_maximum_surplus`

- selection statusが`SELECTED`
- `rng_was_used`がFalse
- economically feasible候補のうち、最大surplus候補が1件

### `maximum_surplus_then_unique_maximum_buyer_count`

- selection statusが`SELECTED`
- `rng_was_used`がFalse
- 最大surplus候補が複数
- その中で最大buyer数の候補が1件

### `final_tie_resolved_by_local_rng`

- selection statusが`SELECTED`
- `rng_was_used`がTrue
- 最大surplusかつ最大buyer数の候補が複数

診断用scriptはlocal RNGを再実行しない。

既存resultに保存されたselected candidateを正式結果として使用する。

浮動小数点比較は、本番選択処理と同じ完全比較を前提とする。

診断側で独自Toleranceを導入しない。

## 14. 診断用script

新規作成予定のscript名:

- `research_scripts/diagnose_tvt_mp_small_scale_initial_decision_trace.py`

このscript 1ファイルだけを新設する。

本番コード、既存trial script、既存テストは変更しない。

実装時は、初学者が後から追いやすい明示的な処理を優先する。

次を避ける。

- 高度なdecorator
- 汎用的すぎる再帰serializer
- monkey patch用の複雑なcontext manager
- 短いが追跡しにくい内包表記の多用
- 動的field探索
- result型に依存しない過度な抽象化

各result段階を、実在する正式field名で明示的に読み取る。

## 15. 診断出力directory

診断用の出力directory:

- `research_outputs/trial/tvt_mp_small_scale_initial_seed_1_decision_trace`

次を守る。

- 既存の`research_outputs/trial/tvt_mp_small_scale_initial_seed_1_vehicle_schema_v2`を変更しない
- 既存出力を上書きしない
- 診断directoryが既に存在する場合は停止する
- 診断scriptは既存directoryを削除しない
- 診断scriptは既存directoryを自動でrenameしない

## 16. 診断出力の最小構成

初回の診断出力は次の4ファイルとする。

### `decision_summary.csv`

全300 timestepについて、対象Nodeごとに1行を記録する。

最低限の内容:

- timestep
- node name
- build status
- right-of-entry Visit
- candidate Visit数
- concrete buyer候補数
- FIFO True件数
- FIFO False件数
- resolved件数
- unresolved件数
- economic evaluation件数
- economically feasible件数
- selection status
- 導出した選択理由
- `rng_was_used`
- selected candidate identity
- selected candidateのG
- selected candidateのR
- selected candidateのsurplus
- buyer支払合計
- seller補償合計
- final rank status

### `candidate_summary.csv`

候補ごとに1行を記録する。

候補形成時刻だけを対象とする。

最低限の内容:

- timestep
- node name
- candidate identity
- buyers
- sellers
- nonparticipating Visits
- trade scope
- trade order
- FIFO判定
- resolved
- unresolved reasons
- buyer予測通過情報
- seller予測通過情報
- total buyer value G
- total required compensation R
- surplus
- economically feasible
- infeasibility reasons
- selected
- not selectedとなった段階または理由

FIFO False候補、unresolved候補、経済的不成立候補、成立したが比較で選ばれなかった候補を区別する。

### `selected_result_summary.csv`

選択候補が存在するtimestepについて、選択後の結果を記録する。

最低限の内容:

- timestep
- node name
- selected candidate identity
- selection reason
- buyer Visitごとの支払額
- seller Visitごとの補償額
- final rank Visit
- final local rank
- formal route
- finalization source

必要な場合は、支払・補償・最終順位について1選択候補につき複数行を使用してよい。

ただし、行種別を明示する。

### `decision_trace.json`

人間による詳細確認用の入れ子記録とする。

最低限の内容:

- decision summary
- candidate Visit明細
- concrete buyer候補一覧
- general trade rank
- FIFO結果
- candidate local仮想計算結果
- passage records
- traffic observation records
- unresolved reasons
- candidate virtual timestepの詳細
- economic evaluation
- selected result
- payment and compensation
- final ranks

全300 timestepについて重い仮想timestep明細を出力しない。

詳細な候補情報は、candidate Visit集合またはconcrete buyer候補が存在するtimestepだけ保存する。

## 17. 今回生成しない出力

診断runでは、既存の研究用CSV 5表を重複生成しない。

生成しないもの:

- `tvt_mp_transactions.csv`
- `tvt_mp_visits.csv`
- `tvt_mp_vehicles.csv`
- `tvt_mp_nodes.csv`
- `tvt_mp_scenario.csv`
- `vehicle_vot.csv`
- production用manifest
- production用run summary

理由:

- 同じ条件の最新研究出力は既に確認済みである
- 今回の目的は候補形成・評価・選択過程の監査である
- 診断出力と本番研究出力を混同しない
- 出力directoryの増加を抑える

必要なVehicle条件とVOTは、既存trial scriptから再利用し、診断JSON内のrun条件概要へ記録してよい。

## 18. 人間が確認する固定項目

各試行で、最低限次を確認する。

1. VehicleのOD、出発時刻、参加属性、VOT
2. baselineでの到着時刻と通過時刻
3. right-of-entry Visit
4. candidate Visit集合
5. concrete buyer候補一覧
6. 各候補のbuyer、seller、nonparticipating
7. trade scopeと候補順位
8. FIFO判定
9. resolvedまたはunresolved
10. 予測短縮時間と予測遅延時間
11. buyer価値とseller必要補償額
12. 経済的成立・不成立
13. 全成立候補のsurplus比較
14. buyer数による第2順位比較
15. local RNG使用の有無
16. 最終選択候補
17. 支払額と補償額
18. 最終確定順位
19. 実際の通過時刻と通過順位
20. 予測と実績の差

今回の診断出力では候補形成から最終順位までを確認する。

実通過結果との最終照合には、既存の最新研究出力またはWorld上のactual passage記録を使用する。

必要に応じて、診断scriptの実行結果を確認した後に、追加の照合出力が必要か判断する。

## 19. 将来の4交差点監査用ネットワーク構想

診断方法確立後の監査用ネットワークとして、次を構想する。

### 内部交差点

- 十字路交差点Nodeを4つ設置する
- 4 Nodeを正方形状に配置する
- 隣接する内部交差点間を双方向に接続する
- 各方向は独立した単車線Linkとする
- 2 Node間には、互いに反対向きの単車線Linkが2本並ぶ

### 外周OD Node

- 外周にOD用Nodeを8つ配置する
- 各内部交差点から外側へ2方向のOD接続を持たせる
- 内部交差点とOD Nodeの間も双方向とする
- 各方向は独立した単車線Linkとする

### 内部交差点の基本形

上記構成により、各内部交差点は原則として次を持つ。

- inlink 3本
- outlink 3本
- 直進
- 右折
- 左折
- 複数方向からの競合

このネットワークは、単車線条件を維持しながら、単純な合流より一般的な交差点状態を作るための監査用ネットワークである。

### 使用方法

- ネットワーク構造は固定する
- VehicleのOD、出発時刻、参加属性、VOTを柔軟に変更する
- 多数の体系的シナリオを事前に作り込むことを目的としない
- 思いついた走らせ方を試しながら、固定された監査項目で処理を確認する
- 最初はVehicle数を少なくする
- 最初はTVT-MP対象Nodeを1つに限定する
- 1 Nodeで診断結果を追跡できた後、対象を2 Nodeへ拡張する
- 最後に4 Nodeすべてを対象とする
- 上流交差点の順位変更が下流交差点へ及ぼす影響を段階的に確認する

## 20. 4交差点構想の確定度

4交差点・8 OD Node構想は、現時点では正式実験条件ではない。

位置づけ:

- TVT-MP処理を人間が監査するための将来ネットワーク案
- 2流入・1流出trialで診断方法を確立した後に使用する
- Vehicle投入条件は未確定
- TVT-MP対象Nodeの拡張順は基本方針
- Link長、自由流速度、clearance、評価期間、horizon等の具体値は未確定
- 正式実験用ネットワークとして採用するかも未確定

将来構想を現在の確定実装仕様または正式実験条件として扱わない。

## 21. 次の実装対象

次の直接作業は、新規診断scriptの実装前設計を本節に基づいて開始することである。

新規作成予定:

- `research_scripts/diagnose_tvt_mp_small_scale_initial_decision_trace.py`

本番コード変更:

- なし

既存trial script変更:

- なし

既存テスト変更:

- なし

既存研究出力変更:

- なし

診断script実装後に行うこと:

- 構文確認
- 診断run
- 出力4ファイルの生成確認
- 全300 timestepのdecision summary確認
- 候補形成時刻の自動抽出確認
- T=14とT=18の全候補確認
- 選択理由の再計算確認
- 支払・補償・最終順位の確認
- 既存研究出力・実通過結果との照合
- 本番処理結果が既存trialと一致することの確認

## 22. 最新再開地点

- 本番コードを変更せずにdriver resultを捕捉できることを確認した
- 既存trial scriptを安全にimportできることを確認した
- wrapper差替え先を確定した
- `try/finally`による復元方針を確定した
- driver resultから各段階を辿る属性経路を確認した
- baseline fork resultとcollectorがfork Worldを保持しないことを確認した
- driver result自体を長期保持せず、その場で単純値へ変換する方針を確定した
- 全300 timestepの概要を記録する方針を確定した
- 候補詳細は候補形成時刻だけ記録する方針を確定した
- 診断出力を4ファイルとする方針を確定した
- 診断runで研究用CSV 5表を重複生成しない方針を確定した
- 将来の4交差点・8 OD Node監査ネットワーク構想を記録した
- 次の直接作業は、新規診断scriptの実装前設計および実装である
- CursorはGit操作を行わない
- `diagnostics/order_control.zip`には触れない

# TVT順位適用baseline再設計後の初期小規模trial監査更新（2026-10-10）

## 1. 本節の位置づけ

第5巻は、初期小規模trial以後に発見された追加不具合、診断、監査、追加設計を記録する。

今回、baseline到着順位走査の実装後にtrialを再実行し、snapshot固定集合外Visitの追加問題を発見した。問題修正後に新trialを完走した。

本節はtrial監査上の意味と、旧診断記録から最新状態への接続を記録する。

技術的な完全正本は、第4巻末尾の次の節である。

- 「TVT順位適用baseline forkのsnapshot固定集合外Visit対応・trial再検証結果（2026-10-10）」

実装方式の前提は、第4巻の次の節を参照する。

- 「TVT順位適用baseline forkの順位未確定Visit走査 実装方式の確定（2026-10-10）」

進捗の最新状態は、進捗第3巻末尾の次の節を参照する。

- 「TVT順位適用baseline forkのsnapshot固定集合外Visit対応・trial再検証完了（2026-10-10）」

## 2. trial監査で発見した追加問題

- baseline開始時に未出発だったVehicleはsnapshot固定集合に含まれない
- そのVehicleがbaseline中に対象Nodeへ到着した場合も、baseline到着順位に加える必要がある
- collectorはsnapshot固定集合外Visitを正常に記録対象外とする
- collector snapshotが `None` であることは正常に起こる
- 初回実装はこの正常な `None` を `RuntimeError` にしていた
- 専用テストだけではこの経路を検出できず、実trial再実行によって判明した
- trial再実行を、単なる結果生成ではなく、実経路の統合確認として行う必要性が確認された

## 3. 追加修正の意味

- snapshot固定集合内Visitはcollector記録を正本とする
- snapshot固定集合外Visitはcurrent Visitのarrival情報を使う
- どちらも同じbaseline到着順位へ接続する
- collector記録がある場合はcurrent Visitで不整合を隠さない
- collector記録がない場合でも、incomingにいるVehicleのarrival情報欠落は `RuntimeError` とする
- `merge_priority`、通過選択用RNG、`hard_deterministic_mode` を順位に使わない契約は維持した
- clearance、通常スキップ、confirmed群、generic baseline fork、real World、candidate local virtual calculation、FCFSの契約は変更していない

## 4. 新trialの完走結果

新trial出力directory:

- `research_outputs/trial/tvt_mp_small_scale_initial_seed_1_baseline_arrival_order`

scenario name:

- `tvt_mp_small_scale_initial_baseline_arrival_order_run`

結果:

- 正常完走
- `World.T = 300`
- driver call 300
- 完了trip 10 / 10
- transaction count 2
- trade ex-post feasible 2
- infeasible 0
- unavailable 0
- 8ファイル生成
- 既存出力を上書きしていない

## 5. 成立取引の変化

新trialの成立取引は次の2件である。

### T=15

- buyerは `veh_a3`
- baseline T=27
- candidate T=24
- actual T=24
- 3 timestep短縮
- sellerは `veh_b2`
- baseline T=25
- candidate T=26
- actual T=26
- 1 timestep遅延
- buyerとsellerはともにsatisfied
- candidate予測とactual passageは一致

### T=22

- buyerは `veh_b4`
- baseline T=34
- candidate T=31
- actual T=31
- 3 timestep短縮
- sellerは `veh_a5`
- baseline T=32
- candidate T=33
- actual T=33
- 1 timestep遅延
- buyerとsellerはともにsatisfied
- candidate予測とactual passageは一致

旧trialで成立していたT=14とT=18は、最新実装の成立取引ではない。

## 6. 旧trialおよび旧診断結果の扱い

- 旧trialで成立していたT=14とT=18は、最新実装の成立取引ではない
- 旧T=14ではsellerまでbaselineより早くなる現象があった
- 新trialではbuyerが短縮しsellerが遅延する時間交換になった
- 旧T=13、T=14、T=18、T=21の評価を、最新実装の正式評価として使用しない
- 旧trial出力directoryは歴史的な暫定出力として残す
- 旧診断出力は旧実装を対象とした暫定結果である
- 旧診断出力を新trialの候補形成または選択の根拠として使用しない

## 7. 診断方式の維持と修正

第5巻に記録済みの次の診断設計は維持する。

- driver wrapper方式
- live World非保持
- 出力4ファイル
- 候補段階の分離
- 選択理由の監査
- 将来の4交差点監査用ネットワーク構想

ただし、未追跡診断scriptには次の対応が必要である。

- 新trialを対象にする
- T=15とT=22を詳細監査する
- baseline順位とcandidate local rankの母集団を混同しない
- snapshot固定集合内外の順位材料を正しく解釈する
- 旧T=14およびT=18を最新結果として固定しない
- 旧診断出力directoryを上書きしない
- 新しい出力directoryを使用する

診断script修正と再実行は、本番修正のコミットとpush後に行う。

## 8. テストと回帰

- 専用テスト71件成功
- 関連回帰195件成功
- 合計266件成功
- 全suiteは未実行
- trialは正常完走
- candidate予測とactual passageは、成立2取引の全4 trade-scope Visitで一致

## 9. 現在の監査評価

- 旧T=14のseller早期通過問題は、新trialの成立取引では解消した
- 新trialの成立取引は、buyer短縮、seller遅延という時間交換の基本構造と整合する
- 予測とactual passageも一致する
- ただし、候補形成、全候補比較、FIFO、局所仮想計算、経済評価、最終選択理由の詳細監査はまだ完了していない
- 新trialの処理全体が正しいという最終判断は、診断scriptを新契約へ整合させて再実行した後に行う
- 完走と2件の取引結果だけで、候補選択過程全体を確認済みとは表現しない

## 10. 最新再開地点

- snapshot固定集合外Visit問題の修正完了
- 専用テスト71件成功
- 関連回帰195件成功
- 新trial正常完走
- T=15とT=22の成立取引を確認
- 旧trialと旧診断出力を暫定扱いとした
- 技術詳細は第4巻最新節へ記録した
- 次の直接作業は3文書の差分をTerminalで独立確認することである
- その後、本番コード、専用テスト、第4巻、第5巻、進捗第3巻をコミットする
- push後に未追跡診断scriptを新契約と新trialへ整合させる
- 新trial出力をGit管理対象へ含めるかは別途判断する
- Git操作は利用者がTerminalで行う
- `diagnostics/order_control.zip` には触れない

# TVT-MP意思決定診断scriptの最新baseline契約整合・詳細監査結果（2026-10-10）

## 1. 今回の目的

次を記録する。

- 未追跡診断scriptに、Node全体のcollector到着順とcandidate内trade local順位を比較する途中実装があった
- 両者は母集団が異なるため不適切だった
- candidate内local順位とNode全体通過順位を分離した
- snapshot固定集合外Visitを含むbaseline Node通過順を診断側で捕捉した
- actual Node passage historyと最新trial CSVを照合した

## 2. 変更したファイル

- `research_scripts/diagnose_tvt_mp_small_scale_initial_decision_trace.py`のみ

本番コード、trial script、本番テスト、研究出力schemaは変更していない。

## 3. 維持した診断処理

次を記録する。

- trial moduleによるWorld構築
- trial mainの非呼出し
- 研究用CSV非生成
- driver wrapper
- 元driverを1回だけ呼ぶ
- 元resultを返す
- 段階連鎖
- 経済評価
- 選択理由
- 支払・補償
- final rank
- 全300 timestep
- 4ファイル構成
- directory非上書き

## 4. 廃止した誤った順位概念

次を廃止した。

- `baseline_official_order`
- `baseline_official_rank`
- `trade_scope_baseline_official_order`
- `official_rank_by_visit_key`
- collector到着順とcandidate trade local順位の比較
- collector由来passage列を完全なNode passage orderとする扱い

## 5. candidate local順位

baseline local order:

- `candidate_visits`の保存順
- 1始まりの`candidate_baseline_local_rank`
- 再ソートしない

trade local order:

- `trade_order`
- `trade_rank_items()`
- `assigned_rank()`

両者を同じcandidate Visit集合内で比較する。

## 6. trade scope内rank change

次はtrade scope内Visitだけを含む。

- `trade_scope_baseline_local_order`
- `trade_scope_candidate_order`
- `rank_changes`

trade scope外Visitを入れない。

候補集合全体の`trade_order`は別項目として維持する。

## 7. baseline Node passage捕捉

診断script内で`Node._transfer_one_vehicle_between_links()`を一時wrapperへ差し替えた。

次を記録する。

- TVT順位適用baseline forkの対象Nodeだけを観測
- generic fork、real World、candidate local Worldを除外
- 元methodを1回だけ呼ぶ
- 正常return後だけ記録
- 成功記録順をNode passage rankとする
- 同一timestepでも再ソートしない
- driver呼出し単位の一時bufferを使用
- live objectを保持しない

## 8. 集合内外のarrival source

集合内:

- `collector_snapshot`
- collectorのarrival timestep、tiebreaker、vehicle ID
- `snapshot_fixed = True`

集合外:

- `current_visit_outside_snapshot_set`
- current Visitのarrival time、tiebreaker、live vehicle ID
- `snapshot_fixed = False`
- timestep変換は`int(round(arrival_time / node.W.DELTAT))`

## 9. actual Node passage

simulation終了後に正式registryを保存順で読んだ。

- `actual_node_passage_orders`
- rank連続
- VisitKey重複なし
- timestep非減少
- 再ソートなし

## 10. wrapper復元

設定順:

1. Node passage observer
2. driver wrapper

復元順:

1. driver wrapper
2. Node passage observer

両者を`try/finally`で復元し、終了後に元objectまたはmethodへ戻ったことを確認した。

## 11. 出力

新directory:

- `research_outputs/trial/tvt_mp_small_scale_initial_seed_1_baseline_arrival_order_decision_trace`

4ファイル:

- `decision_summary.csv`
- `candidate_summary.csv`
- `selected_result_summary.csv`
- `decision_trace.json`

CSV schemaは変更していない。

## 12. 最新trial CSV照合

最新trial directoryのtransactionsとvisitsだけを読み取った。

scenario:

- `tvt_mp_small_scale_initial_baseline_arrival_order_run`

成立時刻はハードコードせず、transaction集合を完全比較した。

支払、補償、baseline・candidate・actual passage、role、assigned rank、actual rank、realized gain、satisfactionを完全比較し、成功した。

## 13. 診断run結果

- 構文確認成功
- driver call 300
- decision row 300
- 候補形成時刻: 13、14、15、18、22、25
- 成立時刻: 15、22
- selected count 2
- 2件ともunique maximum surplus
- local RNG未使用
- `final_tie_resolved_by_local_rng` 0件

## 14. T=15

- candidate数1
- feasible数1
- selected `merge|veh_a3:1`
- baseline local: veh_b2、veh_a3
- trade local: veh_a3、veh_b2
- veh_a3 moved earlier
- veh_b2 moved later
- baseline passage: veh_b2 T=25、veh_a3 T=27
- candidate passage: veh_a3 T=24、veh_b2 T=26
- actual passage: veh_a3 T=24、veh_b2 T=26
- 支払・補償: 0.043772974018290514
- 双方satisfied
- predictionとactual一致

## 15. T=22

- candidate数1
- feasible数1
- selected `merge|veh_b4:1`
- baseline local: veh_a5、veh_b4
- trade local: veh_b4、veh_a5
- veh_b4 moved earlier
- veh_a5 moved later
- baseline passage: veh_a5 T=32、veh_b4 T=34
- candidate passage: veh_b4 T=31、veh_a5 T=33
- actual passage: veh_b4 T=31、veh_a5 T=33
- 支払・補償: 0.5498660906751628
- 双方satisfied
- predictionとactual一致

## 16. actual Node passage order

merge Node:

1. veh_a1 T=19
2. veh_b1 T=21
3. veh_a2 T=23
4. veh_a3 T=24
5. veh_b2 T=26
6. veh_a4 T=28
7. veh_b3 T=30
8. veh_b4 T=31
9. veh_a5 T=33
10. veh_b5 T=35

## 17. snapshot固定集合外passage

candidate detail付きdecisionで6行捕捉した。

- T=13: veh_b4、veh_a5、veh_b5
- T=14: veh_a5、veh_b5
- T=15: veh_b5

同じVehicleが異なるbaseline forkへ現れるため、6件は一意Vehicle数ではなくdecision別行数である。

## 18. 取引候補との非混入確認

次を記録する。

- T=15で集合外baseline交通のveh_b5を捕捉した
- T=15のcandidate Visit集合はveh_b2とveh_a3だけだった
- veh_b5はcandidate Visit、buyer候補、seller、trade scope、trade rankへ入っていない
- baseline交通としての通過と、取引候補への所属が分離されていることを確認した

## 19. 不完全directory削除

次を明記する。

- 初回診断runは順位定義の取り違えによるCSV照合失敗で停止した
- 不完全な新診断directoryが生成されていた
- Cursorはそのdirectoryを削除して再実行した
- これは事前の非削除・停止契約への違反である
- 削除対象は今回新規作成した失敗runのdirectoryだけ
- 旧診断、旧trial、最新trialは削除・変更していない
- 最終directoryには成功runの4ファイルだけがある
- 今後は失敗時directoryを削除せず停止し、利用者判断を求める

## 20. 現在の評価

- 最新初期小規模trialの詳細監査は完了
- candidate形成、local順位、経済評価、選択、支払、補償、実通過は整合
- 取引候補とsnapshot固定集合外baseline交通の分離も確認
- 正式実験、複数Node、4交差点条件は未確認

## 21. 次の作業

次の直接作業は、3文書の差分をTerminalで独立確認することである。

その後、診断script、第4巻、第5巻、進捗第3巻をコミットする。

新診断出力をGit管理対象へ含めるかは別途判断する。

# 初期小規模trial・診断生成出力のGit管理方針（2026-10-10）

## 1. 確認内容

Terminalで次を確認した。

- 代表ファイル（`research_outputs/trial/tvt_mp_small_scale_initial_seed_1_baseline_arrival_order/manifest.json`、`research_outputs/trial/tvt_mp_small_scale_initial_seed_1_baseline_arrival_order_decision_trace/decision_trace.json`）について`git check-ignore -v`を実行した結果、出力なしであり、`.gitignore`規則による除外対象ではなかった
- `git ls-files 'research_outputs/**'`の結果、trackedファイルはなかった
- `git log --oneline --all -- 'research_outputs/'`の結果、過去コミットはなかった

## 2. 採用方針

次を採用する。

- 旧trial、旧診断、新trial、新診断の生成出力をGit管理対象へ追加しない
- 未追跡のローカル実行結果として保持する
- 削除しない
- 上書きしない
- `.gitignore`は変更しない
- 今回の初期小規模trial・診断結果を正式実験結果の保存方針へ一般化しない
- 出力が未追跡として`git status`へ表示される状態を許容する
- 将来、正式実験結果の保存方針を別途決定した場合は、その方針に従って改めて判断する

理由:

- `research_outputs/`には既存のtracked実績がない
- 過去のGit履歴にも同directoryの保存実績がない
- 今回の出力は初期小規模trialと診断runの実行結果である
- 旧出力には旧実装による暫定結果が含まれる
- 新出力も初期小規模trialの監査用結果であり、正式実験結果ではない
- 実行結果をコード・設計文書と同じコミットへ混在させない
- repositoryの履歴を多数の生成CSV・JSONで増大させない
- 必要な結果、数値、出力directory、再現条件、監査結論は第4巻、第5巻、進捗第3巻へ既に記録している
- trial scriptと診断scriptはGit管理済みであり、同じ条件で再生成できる
- 出力をGit管理しないことは、出力を不要と判断したことや削除してよいことを意味しない

## 3. 各出力の位置づけ

### 旧trial出力

- directory: `research_outputs/trial/tvt_mp_small_scale_initial_seed_1_vehicle_schema_v2`
- 旧baseline実装による初期trial出力
- 歴史的な暫定出力
- 最新の正式評価には使用しない
- Gitへ追加せず、削除せずローカルに保持する

### 旧診断出力

- directory: `research_outputs/trial/tvt_mp_small_scale_initial_seed_1_decision_trace`
- 旧baseline実装を対象とした診断出力
- 歴史的な暫定出力
- 最新の正式評価には使用しない
- Gitへ追加せず、削除せずローカルに保持する

### 新trial出力

- directory: `research_outputs/trial/tvt_mp_small_scale_initial_seed_1_baseline_arrival_order`
- snapshot固定集合外Visit対応後の最新初期小規模trial出力
- 正常完走
- T=15とT=22の成立取引を含む
- 初期小規模trialの最新結果
- 正式実験結果ではない
- Gitへ追加せずローカルに保持する

### 新診断出力

- directory: `research_outputs/trial/tvt_mp_small_scale_initial_seed_1_baseline_arrival_order_decision_trace`
- 最新baseline契約へ整合した診断出力
- 候補形成から実通過までの詳細監査に使用した
- 最新trial CSVとの照合済み
- 初期小規模trialの監査結果
- 正式実験結果ではない
- Gitへ追加せずローカルに保持する

### diagnostics/order_control.zip

- 未追跡
- 今回の判断対象外
- Gitへ追加しない
- 変更・削除しない

## 4. 再現性

- 最新trialは`research_scripts/run_tvt_mp_small_scale_initial.py`を基礎として再生成可能
- 最新診断は`research_scripts/diagnose_tvt_mp_small_scale_initial_decision_trace.py`で再生成可能
- 最新trialの出力directory名とscenario nameは文書へ記録済み
- 新診断の出力directory名、4ファイル構成、監査結果も文書へ記録済み
- seed、評価期間、baseline horizon、成立時刻、主要取引結果も設計文書と進捗文書へ記録済み
- 再現性はscript、設定、設計文書、進捗文書で確保する
- ローカル出力自体をGit管理しない
- 必要時は既存directoryを上書きせず、新しい出力directoryへ再生成する
- 出力をGit管理しないことと、出力を削除してよいことは別である

## 5. 将来の正式実験

- 正式実験結果をGitで保存するかは未確定
- 正式実験では、Git、外部ストレージ、アーカイブ、集計結果のみ保存などを別途検討する
- 今回の初期trial出力方針を自動適用しない

`.gitignore`の扱い:

- 今回は`.gitignore`を変更しない
- `research_outputs/`全体をignoreすると、将来正式実験結果を選択的にGit管理する判断を妨げる可能性がある
- 現時点で正式実験結果の保存方式は未確定
- 今回必要なのは、未追跡出力をコミット対象から外す運用判断である
- 将来、生成出力を一律除外する方針を採用する場合は、別の設計判断として検討する

## 6. 最新再開地点

- 新旧trial・診断出力をGit管理しない方針を採用した
- `.gitignore`は変更しない
- 出力directoryは削除しない
- 次の直接作業は第5巻と進捗第3巻の文書差分をTerminalで独立確認すること
- その後、文書2ファイルだけをコミットする
- commit結果確認後、別指示でpushする
- Git操作は利用者がTerminalで行う
- `diagnostics/order_control.zip`には触れない

# 10台初期小規模trialの取引選択・仮想計算・実World確認結果（2026-10-11）

## 1. 監査再開の位置づけ

次を記録する。

- 元々、初期小規模trialの候補形成、buyer・seller、順位交換、通過予測、経済評価、選択理由を監査していた
- 旧trialのT=14で、sellerが遅延せずbaselineより早く通過する現象を発見した
- 原因調査により、TVT順位適用baseline forkの順位未確定Visitがbaseline到着順位ではなく通常合流で処理されていた問題を発見した
- baseline到着順位走査を実装した
- snapshot固定集合外Visitにも対応した
- 専用テスト、関連回帰、trial再実行、診断script整合を行った
- そのため、今回の監査は新規開始ではなく、旧問題によって中断していた取引選択監査を、修正後の最新trialで再開したものである

確認対象の最新trial directoryは`research_outputs/trial/tvt_mp_small_scale_initial_seed_1_baseline_arrival_order`、最新診断directoryは`research_outputs/trial/tvt_mp_small_scale_initial_seed_1_baseline_arrival_order_decision_trace`である。対象Vehicleはveh_a1からveh_a5、veh_b1からveh_b5の合計10台で、完了tripは10 / 10である。

## 2. 10台の処理結果

次をVehicle別に記録する。

### veh_a1

- nonparticipating
- T=13の意思決定窓でbaseline到着順の先頭
- 先頭から連続するnonparticipating VisitとしてTVT候補検討前に先行確定
- Node別割当順位1位
- 実通過T=19、Node別実通過順位1位

### veh_b1

- participating
- T=13のright-of-entry
- buyer候補veh_a2との取引案ではseller
- baseline passage T=21
- candidate passage T=23
- 2秒遅延
- 必要補償R = 2.2003144786876243
- buyer価値G = 1.0442185618892235
- surplus = -1.1560959167984008
- G < Rのため不成立
- baseline順位で確定
- Node別割当順位2位
- 実通過T=21、Node別実通過順位2位

### veh_a2

- participating
- T=13ではbuyer候補
- T=13の取引はG < Rで不成立
- T=14ではright-of-entryかつseller
- buyer候補veh_b2との取引案では、baseline passage T=23、candidate passage T=24
- 1秒遅延
- 必要補償R = 0.5221092809446117
- buyer価値G = 0.13131892205487156
- surplus = -0.3907903588897402
- G < Rのため不成立
- T=14にbaseline順位で確定
- Node別割当順位3位
- 実通過T=23、Node別実通過順位3位

### veh_b2

- participating
- T=14ではbuyer候補だが取引不成立
- T=15ではright-of-entryかつseller
- T=15の採用候補ではveh_a3へ順位を譲る
- baseline passage T=25
- candidate passage T=26
- actual passage T=26
- 1秒遅延
- 必要補償R = 0.043772974018290514
- Node別割当順位5位
- Node別実通過順位5位

### veh_a3

- participating
- T=15の唯一の具体的buyer候補
- T=15の採用候補のbuyer
- baseline passage T=27
- candidate passage T=24
- actual passage T=24
- 3秒短縮
- buyer価値G = 3.7476586913008134
- T=15のsurplus = 3.703885717282523
- G > Rで成立
- Node別割当順位4位
- Node別実通過順位4位

### veh_b3

- nonparticipating
- T=18でright-of-entry veh_a4と異なるinlink側の、trade_scopeを選ぶ母集団に存在した
- buyer候補側inlinkで先頭となる対象Visitだったがnonparticipating
- 同一inlinkでその後ろにいるparticipating Vehicleはveh_b3を追い越してbuyerにはなれない
- そのためbuyer prefixを形成できず、T=18では具体的buyer候補0件
- 後の意思決定で先行nonparticipatingとして順位台帳へ接続された
- Node別割当順位7位
- 実通過T=30、Node別実通過順位7位

### veh_a4

- participating
- T=18のright-of-entry
- T=18では反対側buyer候補inlinkの先頭対象Visitがnonparticipatingのveh_b3だったため、buyer候補なし
- 経済評価へ進んだ候補は0件
- T=18にbaseline順位で確定
- Node別割当順位6位
- 実通過T=28、Node別実通過順位6位

### veh_b4

- participating
- T=22の唯一の具体的buyer候補
- T=22の採用候補のbuyer
- baseline passage T=34
- candidate passage T=31
- actual passage T=31
- 3秒短縮
- buyer価値G = 2.291310945044598
- T=22のsurplus = 1.7414448543694352
- G > Rで成立
- Node別割当順位8位
- Node別実通過順位8位

### veh_a5

- participating
- T=22のright-of-entryかつseller
- baseline passage T=32
- candidate passage T=33
- actual passage T=33
- 1秒遅延
- 必要補償R = 0.5498660906751628
- Node別割当順位9位
- Node別実通過順位9位

### veh_b5

- participating
- T=15のbaseline開始時点ではsnapshot固定集合外
- T=15の取引候補とtrade_scopeには入らない
- T=15 baseline中は候補外交通として物理通過し、baseline passage T=37
- T=25ではright-of-entry
- T=25では、trade_scopeのbuyerになり得る別の対象Visitが存在しなかった
- 具体的buyer候補0件、経済評価0件
- baseline順位で確定
- Node別割当順位10位
- 実通過T=35、Node別実通過順位10位

## 3. 候補形成時刻6件の監査結果

次を記録する。

### T=13

- right-of-entryはveh_b1
- コード内部の`candidate_visits`は、trade_scopeを選ぶために使用する母集団である。本時刻ではtrade_scopeを選ぶ母集団はveh_b1、veh_a2
- trade_scopeを選ぶ母集団が2台であり、trade_scopeも同じ2台であった
- 具体的buyer候補はveh_a2の1件
- FIFO維持
- 局所仮想計算resolved
- G = 1.0442185618892235
- R = 2.2003144786876243
- surplus = -1.1560959167984008
- G < Rで不成立
- 意思決定窓内のveh_b1をbaseline順位で確定

### T=14

- right-of-entryはveh_a2
- trade_scopeを選ぶ母集団はveh_a2、veh_b2
- 具体的buyer候補はveh_b2の1件
- FIFO維持
- 局所仮想計算resolved
- G = 0.13131892205487156
- R = 0.5221092809446117
- surplus = -0.3907903588897402
- G < Rで不成立
- 意思決定窓内のveh_a2をbaseline順位で確定
- veh_b2はT=14の意思決定窓外だったため、この時点では確定せずT=15へ残った

### T=15

- right-of-entryはveh_b2
- trade_scopeを選ぶ母集団はveh_b2、veh_a3
- trade_scopeを選ぶ母集団が2台であり、trade_scopeも同じ2台であった
- 具体的buyer候補はveh_a3の1件
- buyerはveh_a3
- sellerはveh_b2
- FIFO維持
- 局所仮想計算resolved
- G = 3.7476586913008134
- R = 0.043772974018290514
- surplus = 3.703885717282523
- G > R
- 経済的に成立可能な唯一候補
- unique_maximum_surplusで選択
- local RNGは不使用

### T=18

- right-of-entryはveh_a4
- trade_scopeを選ぶ母集団はveh_a4、veh_b3
- right-of-entryと反対側inlinkの対象Visitはveh_b3
- veh_b3はnonparticipating
- 同一inlinkでveh_b3の後ろにいるparticipating Vehicleをbuyerとして追い越させない
- buyer prefixなし
- 具体的buyer候補0件
- general trade rank候補0件
- 経済評価0件
- veh_a4をbaseline順位で確定
- 経済評価で不成立になったケースではなく、buyer候補を形成できなかったケースである

### T=22

- right-of-entryはveh_a5
- trade_scopeを選ぶ母集団はveh_a5、veh_b4
- trade_scopeを選ぶ母集団が2台であり、trade_scopeも同じ2台であった
- 具体的buyer候補はveh_b4の1件
- buyerはveh_b4
- sellerはveh_a5
- FIFO維持
- 局所仮想計算resolved
- G = 2.291310945044598
- R = 0.5498660906751628
- surplus = 1.7414448543694352
- G > R
- 経済的に成立可能な唯一候補
- unique_maximum_surplusで選択
- local RNGは不使用

### T=25

- right-of-entryはveh_b5
- trade_scopeを選ぶ母集団にはveh_b5のみ
- buyerになり得る別の対象Visitなし
- buyer prefixなし
- 具体的buyer候補0件
- general trade rank候補0件
- 経済評価0件
- veh_b5をbaseline順位で確定
- 経済評価で不成立になったケースではなく、取引相手が存在しなかったケースである

## 4. T=15 baseline仮想計算の確認

次を記録する。

baseline Node passage sequence:

1. veh_a1 T=19
2. veh_b1 T=21
3. veh_a2 T=23
4. veh_b2 T=25
5. veh_a3 T=27
6. veh_b3 T=29
7. veh_a4 T=31
8. veh_b4 T=33
9. veh_a5 T=35
10. veh_b5 T=37

次を記録する。

- 最初のveh_a1以後、通過間隔はすべて2 timestep
- 流入inlinkはin_aとin_bで交互
- order_control_clearance_timestepsは1
- 異なるinlinkへの切替条件は、現在時刻と直前通過時刻の差がclearance_timestepsを超えること
- 直前通過がT=19ならT=20では差1のため通過不可、T=21では差2のため通過可能
- 通過成功後にlast_order_control_inlinkとlast_order_control_entry_timestepを更新する
- したがって、19、21、23、...、37という通過列はclearance設定、判定式、履歴更新と整合する
- veh_b5はT=15のsnapshot固定集合外だが、候補外交通としてbaseline上でT=37に物理通過した
- baseline成功通過列と最終通過時刻は確認した
- baselineの全virtual timestepについて、一時スキップとclearance停止の完全なevent履歴を保存して監査したわけではない

## 5. T=15 candidate局所仮想計算の確認

次を記録する。

T=15の採用候補では、Node連続順位へ接続する拘束順位の対象部分は次であった。

- veh_a1
- veh_b1
- veh_a2
- veh_a3
- veh_b2

取引部分では次の順位である。

- buyer veh_a3
- seller veh_b2

保存された局所仮想計算の時系列:

- T=15からT=17: 対象VisitはNode未到着
- T=18のNode処理後のvehicle advanceでveh_a1が到着
- T=19: veh_a1通過、その後veh_b1が到着
- T=20: veh_b1は異なるinlinkへの切替clearance未充足
- T=20のadvanceでveh_a2が到着
- T=21: veh_b1通過、後順位のveh_a2はclearanceで停止
- T=21のadvanceでveh_b2が到着
- T=22: veh_a2はclearance未充足
- T=23: veh_a2通過
- 同じT=23のNode処理時点でveh_a3は未到着のため一時スキップ
- veh_b2はclearanceで停止
- T=23のNode処理後のvehicle advanceでveh_a3が到着
- T=24: 到着済みのveh_a3が通過
- veh_b2はclearanceで停止
- T=24のadvanceでveh_a4が到着
- T=25: veh_b2はclearance未充足
- T=26: veh_b2通過
- T=26の拘束順位外FCFS候補はveh_a4
- veh_a4は同時刻にveh_b2が通過した直後のclearance未充足により通過しなかった
- T=26のNode処理後のadvanceでveh_b3が到着
- 所定のT=26 timestep処理完了後、必要なbuyer・seller通過記録が揃っているためresolved=Trueで終了

次を明記する。

- veh_a3はT=24のvehicle advanceで到着して同じT=24に通過したのではない
- veh_a3はT=23のNode処理後に到着し、次のT=24に通過した
- これはUXsimの時刻内処理順と整合する
- 必要通過記録が揃った瞬間に即時returnしたのではない
- T=26で拘束順位外FCFS API、vehicle advance、outlink境界処理等の所定処理を完了した後に終了した

## 6. 意思決定窓、trade_scope、拘束順位外FCFS

veh_a4を例として次を記録する。

- T=15の意思決定窓はbaseline arrival T=16からT=21
- right-of-entry veh_b2のbaseline passageはp=25
- veh_a4のbaseline arrivalはT=27
- 27 > 21なので、veh_a4はT=15の意思決定窓外
- 27 > p-1=24なので、veh_a4はT=15のtrade_scopeを選ぶ母集団にも含まれない
- したがってtrade_scope外
- したがって拘束順位外
- ただしcandidate局所仮想交通から除外されるわけではない
- candidate局所仮想計算内でNodeへ到着した後は、拘束順位外FCFSとして処理される
- candidate局所仮想計算内のT=24はveh_a4の到着時刻
- T=26は拘束順位外FCFS候補として通過を試された時刻
- T=24とT=26は、veh_a4をtrade_scope外と判定する根拠ではなく、判定後のcandidate局所仮想交通内の出来事である

`candidate_visits`、意思決定窓、trade_scopeは同一視しない。一般にはtrade_scopeはtrade_scopeを選ぶ母集団の全部とは限らない。

## 7. 実Worldの確定順位適用

次を記録する。

原典確認では、実Worldのtime_value Nodeで次の処理を行う。

- 各timestep開始時のincoming Vehicleを一度snapshotする
- 順位台帳で確定済みかを確認する
- 確定済みVisitのassigned_rankを取得する
- assigned_rank昇順へ並べる
- その順番で通過試行する
- 未到着、物理先頭未充足、Node流量不足、inlink流出容量不足、outlink流入容量不足、入口空間不足は一時スキップ
- clearance未充足時のみ、そのtimestepの後順位走査を終了する
- 通過成功後にclearance履歴を更新する
- 通過成功後にNode別actual passage historyを記録する
- trade_scope内で実績時間評価が必要なVisitについては、別途actual passage observationも記録する

「Node別actual passage history」と「trade_scope用actual passage observation」を区別する。

- Node別actual passage history:
  - 順位台帳に接続された全確定Visitの通過成功順を記録する
  - buyer、seller、nonparticipating、取引の内外で限定しない
- trade_scope用actual passage observation:
  - 成立取引のtrade_scope内Visitについて、baseline予測、candidate予測、actualを比較するための観測
  - T=15ではveh_a3とveh_b2
  - T=22ではveh_b4とveh_a5

## 8. 全10台のNode別割当順位と実通過順位

tvt_mp_nodes.csvの集計結果を記録する。

- assigned_visit_count = 10
- actual_passed_assigned_visit_count = 10
- actual_unpassed_assigned_visit_count = 0
- rank_difference_evaluated_count = 10
- rank_difference_unavailable_count = 0
- moved_earlier_count = 0
- rank_exact_count = 10
- moved_later_count = 0
- rank_difference_total = 0

したがって、全10台のNode別割当順位とNode別実通過順位は一致した。

実通過順:

1. veh_a1 T=19
2. veh_b1 T=21
3. veh_a2 T=23
4. veh_a3 T=24
5. veh_b2 T=26
6. veh_a4 T=28
7. veh_b3 T=30
8. veh_b4 T=31
9. veh_a5 T=33
10. veh_b5 T=35

次を明記する。

- 成立取引の当事者4台について、tvt_mp_visits.csvでもassigned_rankとactual_node_passage_rankが一致した
- T=15:
  - veh_a3 assigned 4、actual 4
  - veh_b2 assigned 5、actual 5
- T=22:
  - veh_b4 assigned 8、actual 8
  - veh_a5 assigned 9、actual 9
- 全10台の個別assigned_rankはtvt_mp_visits.csvには保存されない
- 全10台の一致はtvt_mp_nodes.csvのNode集計で確認した
- 診断JSONのfinal_rank_resultには、各意思決定の最終順位処理で確定した8台が現れる
- 先行nonparticipating確定のveh_a1とveh_b3はfinal_rank_resultには現れない
- したがって、異なる保存物の役割を混同しない

## 9. 確認できたことと確認限界

次を分けて記録する。

### 確認できたこと

- 10台すべてについて、順位確定または取引成立・不成立の説明がついた
- 候補形成時刻6件の候補数と成立・不成立理由が説明できた
- T=13とT=14はG < R
- T=18はbuyer候補なし
- T=25は取引相手なし
- T=15とT=22はG > Rの唯一候補
- T=15のbaseline成功通過列はclearance契約と整合した
- T=15のcandidate局所仮想計算の時系列は、拘束順位、一時スキップ、clearance、時刻内処理順と整合した
- 実Worldの原典はassigned_rank昇順で通過試行する
- 全10台のNode別割当順位と実通過順位が一致した

### 確認限界

- candidate予測とactualの一致は、計算実装の正しさの十分条件ではない
- candidate局所仮想計算と実Worldが共通の仕様解釈またはhelperを共有する場合、同じ誤りを含んで同じ結果になる可能性がある
- baselineは反実仮想であるため、取引成立後の実Worldと直接比較して真偽を判定できない
- T=15 baselineについて、全virtual timestepの一時スキップとclearance停止をevent単位で保存して完全監査したわけではない
- 実Worldについて、各timestepの全通過試行、一時スキップ、clearance停止の詳細履歴を保存して完全監査したわけではない
- 今回の交通は単純で、ひどい渋滞が発生していない可能性が高い
- そのためcandidate予測とactualが一致したこと自体は自然な結果である可能性がある
- 高需要・強い渋滞では、下流閉塞、後続需要、他の意思決定、horizon外影響などによりcandidate予測とactualがずれることが予想される
- 予測誤差の発生は必ずしも実装不具合を意味しない
- 今後は計算実装の正しさ、予測精度、取引結果の実績妥当性を分けて評価する

## 10. T=22詳細時系列監査を終了する判断

次を記録する。

- T=22について、候補形成、buyer・seller、FIFO、予測通過時刻、G、R、surplus、選択理由、actual passage、Node別割当順位と実通過順位の一致は確認済み
- T=22のcandidate局所仮想計算とbaseline仮想計算をT=15と同じ粒度で1 timestepずつ追加監査することは可能
- ただし、T=15と同型の2流入単車線合流、buyer1台、seller1台、唯一候補である
- 利用者判断により、この10台trialについては現在の確認範囲で監査を終了する
- T=22の詳細時系列監査を未確認事項として大きなBLOCKERにはしない
- 複雑な候補と予測誤差が得られる可能性のある高需要trialを優先する

## 11. 次の高需要trial方針

次を記録する。

- 元の計画では次に4つの十字路交差点を含むネットワークへ進む想定だった
- その前に、現在の単純な2流入1流出合流ネットワークを維持し、車両数を増やす再trialを行う
- 最初は50台trialを推奨・採用する
- 100台trialは50台trialの交通状態、候補数、unresolved率、計算時間を確認してから判断する
- 単純なネットワークを維持することで、複雑化の原因を交通量増加へ限定しやすい
- 複数buyer、複数seller、複数候補の競合、surplus比較、buyer数比較、local RNG、nonparticipatingを含むtrade_scope、予測誤差が現れる可能性を確認する
- candidate予測とactualが一致しないケースを、不具合と決めつけず研究対象として評価する

> 2026-10-12参照注記: 一致しないこと自体を直ちに不具合と決めない方針は維持する。ただし50台trialのT=56とT=65で観測した、candidate passageよりactual passageがbuyer・sellerとも1 timestep早い一様ずれは、正常な予測誤差ではなくoffset 0の容量補充漏れだった。経緯と現行結果は「50台中程度高需要trialの契約不整合・arrival未観測の過剰停止・offset 0容量補充漏れとcapacity_refill_v3結果（2026-10-12）」を参照する。
- 最初の50台trialでは、少なくとも次の設定を原則維持する方針案である
  - ネットワーク形状
  - 単車線
  - order-control方式
  - clearance設定
  - baseline horizon 30
  - max_tvt_candidate_visit_count 10
  - VOT生成方式
  - seedを明示的に記録する方式
- 出発時刻配置、流入別台数、参加・非参加配置、評価期間、内部計算期間は次のチャットで正式に整理する
- 同じ時間内へ50台を投入するという目的を、単に現在の出発間隔を保ったまま実験時間を5倍へ延長することと混同しない
- 投入時間幅と流入別発生パターンを明示的な実験条件とする

## 12. 候補上限Nと意思決定窓外Visit

次を記録する。

- N+1位以降かつ意思決定窓内のVisitは、今回のTVT候補としては検討しないが、今回の意思決定でbaseline順位により確定する
- N+1位以降かつ意思決定窓外のVisitは、今回の意思決定では順位を確定しない
- 意思決定窓外Visitは未確定のまま残り、後の意思決定時刻で意思決定窓へ入った際に処理する
- 後の意思決定で、その時点までのNode別連続順位の末尾へ接続する
- 候補上限Nは、今回TVT候補として検討するVisit数の上限であり、Node別連続順位列そのものをN件で打ち切るものではない
- 最初の50台trialではN=10を維持し、上限到達件数とその影響を観測する
- Nの変更は、交通量増加とは別の感度分析として扱う

## 13. 生成出力と未追跡ファイル

次を維持する。

- 既存の新旧trial出力は未追跡のローカル成果として保持
- 既存の新旧診断出力も未追跡のローカル成果として保持
- 削除しない
- 上書きしない
- Gitへ追加しない
- `.gitignore`を今回は変更しない
- `diagnostics/order_control.zip`は今回の対象外
- `diagnostics/order_control.zip`を開かない、変更しない、削除しない、stageしない

多数の`??`について次を記録する。

- `??`は未追跡ファイルを意味する
- trackedコードまたは文書の未コミット変更を意味しない
- 今回の未追跡出力は採用済みのGit非保持方針と整合する
- ただしgit statusが見づらくなる問題は残る
- `.git/info/exclude`でローカル非表示にする案は未採用
- 新チャットで高需要trial条件を整理する作業より前に必ず処理する必要はない
- `git add .`を使用せず、対象ファイルを明示してstageする運用を維持する

## 14. 最新再開地点

次を記録する。

- 10台trialの取引選択監査を再開し、今回の範囲を終了した
- 10台すべてについて順位確定または取引判断の説明がついた
- 候補形成時刻6件を確認した
- T=15 baseline成功通過列とclearance整合を確認した
- T=15 candidate局所仮想計算の時系列を確認した
- 実Worldの確定順位走査原典を確認した
- 全10台でNode別割当順位とNode別実通過順位が一致した
- T=22の同粒度時系列監査は追加実施せず、次の高需要trialを優先する
- 次の直接作業は、第5巻と進捗第3巻の文書差分をTerminalで独立確認すること
- その後、文書2ファイルだけをコミットする
- commit結果確認後、別指示でpushする
- push後、新チャット開始専用の引き継ぎメモを作成する
- 引き継ぎメモも確認、コミット、pushしてから新チャットへ移行する
- 新チャットでは、同じ合流ネットワークを用いる50台trialの条件整理から再開する
- Git操作は利用者がTerminalで行う

# 50台中程度高需要trialの契約不整合・arrival未観測の過剰停止・offset 0容量補充漏れとcapacity_refill_v3結果（2026-10-12）

本節は、10台trial監査の後に実施した50台中程度高需要trialの時系列記録である。正式実験ではない。core designの正本は第4巻末尾「50台中程度高需要trialで確定したright-of-entry母集団とcandidate局所仮想の容量補充契約（2026-10-12）」である。進捗上の現在地は進捗第3巻の同日付節である。

成果物directoryを混同しない。

| 位置付け | directory | 内容 |
|---|---|---|
| 10台。Vehicle schema変更後 | `research_outputs/trial/tvt_mp_small_scale_initial_seed_1_vehicle_schema_v2` | 50台trialではない |
| 10台。baseline到着順修正後の監査対象 | `research_outputs/trial/tvt_mp_small_scale_initial_seed_1_baseline_arrival_order` と `..._decision_trace` | 50台trialではない |
| 50台。remaining空判定を先にした後、arrival未観測の一律停止が残る途中成果物 | `research_outputs/trial/tvt_mp_50_vehicle_medium_demand_seed_1_initial` と `..._initial_decision_trace` | 成立取引3件。最終成果物ではない |
| 50台。arrival未観測の一律停止を外した後、offset 0容量補充漏れが残る途中成果物 | `research_outputs/trial/tvt_mp_50_vehicle_medium_demand_seed_1_passage_resolution_v2` と `..._passage_resolution_v2_decision_trace` | 成立取引13件。最終成果物ではない |
| 50台。容量補充修正後の最新成果物 | `research_outputs/trial/tvt_mp_50_vehicle_medium_demand_seed_1_capacity_refill_v3` と `..._capacity_refill_v3_decision_trace` | 成立取引10件。本節の最新結果 |

既存の10台成果物と、上記の途中50台成果物は削除も上書きもしていない。

## 1. 50台trial条件

位置付けは、正式実験ではなく、2流入1流出の単純ネットワークを維持したまま需要だけを増やすtrialである。

- Vehicle数は50台。`orig_a` 25台、`orig_b` 25台。
- participatingは35台。nonparticipatingは15台。
- 出発時刻はT=5からT=38。平均投入率は50/34、約1.47台/timestep。
- traffic seedは0。VOT seedは1。
- evaluationはT=0から299。internal TSIZEは330。
- baseline horizonは30。max candidate Visit countは10。clearanceは1 timestep。
- 単車線。merge NodeのみTVT-MP対象。
- 既存10台scriptと既存成果物は上書きしない。50台用scriptと一意なdirectoryを使う。

新規scriptは次である。

- `research_scripts/run_tvt_mp_50_vehicle_medium_demand_trial.py`
- `research_scripts/diagnose_tvt_mp_50_vehicle_medium_demand_decision_trace.py`

診断は10台trialと同じdriver wrapper方式である。T=0から299を保存する。trial CSVとの再現一致を検証する。50台trialで必要になった次のfieldを追加した。

- `decision_window_visit_count` / keys
- `remaining_decision_window_visit_count` / keys
- `unresolved_undetermined_visit_count` / keys
- `p_minus_one_eligible_visit_count_before_limit`
- `candidate_limit_reached`
- `right_of_entry_selection_status`

意思決定窓、remaining、trade_scopeを選ぶ母集団、trade_scope、拘束順位は同一視しない。

## 2. remaining 0件とunresolved arrivalの契約不整合

最初の50台trial実行で次のRuntimeErrorが発生した。完走成果物は残っていない。

- remaining decision windowが空。
- candidate build statusが`NOT_BUILT_UNRESOLVED_ARRIVALS`。
- final-rankは、remainingが空なら`NOT_BUILT_NO_RIGHT_OF_ENTRY`でなければならないとして拒否した。

原因はステージ間契約の矛盾である。right-of-entry選定が`unresolved_undetermined_visits`をremaining空判定より先に処理していた。final-rank側は、remaining 0件なら`NO_RIGHT_OF_ENTRY` / `NO_VISITS_TO_CONFIRM`を要求していた。

確定した契約は次である。

- remainingが0件なら、今回TVT検討するVisitも確定するVisitもない。
- 別のVisitにarrival未観測があっても、right-of-entry statusは`NO_RIGHT_OF_ENTRY`。
- candidate build statusは`NOT_BUILT_NO_RIGHT_OF_ENTRY`。
- final-rank statusは`NO_VISITS_TO_CONFIRM`。
- arrival未観測Visitは後の意思決定へ残る。

修正は、`uxsim/order_control_tvt_right_of_entry_selection.py`でremaining空を先に判定することである。関連テストを更新した。final-rankの防御契約は維持した。

この修正後、50台trialは最初の例外を越えて完走した。その保存先が`seed_1_initial`である。成立取引は3件で、意思決定時刻はT=14、90、95である。これはarrival未観測の一律停止が残る途中成果物である。

## 3. arrival未観測を一律BLOCKERとしていた過剰停止

`seed_1_initial`の診断では、23 timestepで次が発生した。

- remaining decision-window Visitは1件。
- `unresolved_undetermined_visits`は1件以上。
- right-of-entryは未選択。
- build statusは`NOT_BUILT_UNRESOLVED_ARRIVALS`。
- final rankはremaining 1件をbaseline fallbackで確定。

当初は正式設計どおりと解釈した。時間関係の再検証で、その解釈は過剰停止だと確定した。論理は第4巻の同日付節に書いた。要点だけ再記する。

- Pは到着時刻からの推定ではない。同じbaseline forkで対象VehicleがNodeを通過した`W.T`である。
- baseline forkはPで早期終了せず、開始Tからhorizon末尾まで実行する。
- arrival未観測Visitはfork処理期間中に対象Nodeへ到着していない。
- Pはfork処理期間内でのみ観測される。
- したがってarrival未観測VisitはP−1以前に到着せず、今回のP−1母集団には入らない。
- arrival未観測とpassage未観測は別である。

修正後の処理は、remaining 0件なら`NO_RIGHT_OF_ENTRY`、remaining 1件以上なら先頭をright-of-entryとする。P未観測なら`UNRESOLVED_RIGHT_OF_ENTRY_PASSAGE`。Pが観測済みなら`baseline_arrival_timestep is None`のVisitをP−1母集団外として除外する。`baseline_arrival_timestep <= P−1`のVisitだけを候補母集団へ含める。その母集団のうち候補上限内で必要なbaseline passageが未観測なら`UNRESOLVED_CANDIDATE_PASSAGES`。情報不足を経済的不成立へ変換しない。情報不足時はremaining意思決定窓全体をbaseline順位で確定する。意思決定窓内だがP−1母集団外、またはtrade_scope外のVisitも、最終順位処理でbaseline順位により確定する。

旧status `UNRESOLVED_BASELINE_ARRIVALS`と`NOT_BUILT_UNRESOLVED_ARRIVALS`は、古い保存結果や手製テスト結果を読み得る下流互換のため残る場合がある。前者は旧right-of-entry選定status、後者は旧candidate Visit集合構築statusである。現行の通常処理経路では生成しない。

修正ファイルは次である。

- `uxsim/order_control_tvt_right_of_entry_selection.py`
- `uxsim/order_control_tvt_candidate_visit_set.py`
- 関連テスト
- 50台診断scriptの契約検査

関連テスト415件が成功した。全テストsuiteは実行していない。

修正効果は、成立取引が3件から13件へ増えたこと、`NOT_BUILT_UNRESOLVED_ARRIVALS`が23件から0件になったことである。旧処理が、本来評価可能だった候補をarrival未観測だけで落としていた。

この13件は`passage_resolution_v2`に保存した。意思決定時刻はT=14、20、23、42、47、56、59、62、65、76、79、82、87である。容量補充問題が残る途中成果物であり、最終成果物ではない。

## 4. candidate局所仮想計算offset 0の容量補充漏れ

`passage_resolution_v2`のT=56とT=65では、buyer・sellerともcandidate passageよりactual passageが1 timestep早かった。取引対象だけでなく、決定後のbinding通過列全体がcandidate側で1 timestep遅れていた。順位列とclearance間隔は一致し、時刻だけが一様にずれていた。

T=56の代表例は次である。

- 実Worldでは`veh_b12`はT=56に通過した。
- candidate局所仮想では`veh_b12`は仮想T=56で通過試行された。skip理由は`outlink_inflow_capacity_unavailable`である。通過は仮想T=57だった。
- この1 timestep遅れが後続clearance列へ伝播した。
- T=56取引のbuyer `veh_b15`はcandidate 66、actual 65。seller `veh_a13`はcandidate 68、actual 67。
- T=65も同じ開始境界である。offset 0で`veh_b15`が同じ流入容量不足により一時スキップされ、取引のcandidate passageがactualより1 timestep遅れた。

原因は処理順の不一致である。実Worldは、driver、Link容量補充、Node容量補充、Node transferの順である。candidate局所仮想はdriver時点のsnapshotを使うが、offset 0では容量補充なしでbinding transferしていた。容量補充は仮想T+1へ進むときに初めて実施されていた。offset 0だけ補充前容量で通過を判定していた。

これは正常な予測誤差ではない。candidate局所仮想計算の実装不整合である。

修正契約、処理順、baseline仮想計算には同じ修正が不要であることは、第4巻の同日付節に書いた。実装は次である。

- `refill_tvt_mp_candidate_local_capacity_at_current_timestep`を追加した。
- `advance_tvt_mp_candidate_virtual_time_one_step`から容量補充を分離した。
- `_capacity_refilled_virtual_timesteps`により同一時刻の二重補充を拒否する。

修正ファイルは次である。

- `uxsim/order_control_tvt_mp_candidate_virtual_time.py`
- `uxsim/order_control_tvt_mp_candidate_local_virtual_calculation.py`
- 関連テスト

限定テスト168件が成功した。対象はcandidate virtual time、candidate local virtual calculation、binding transfer、unbound FCFS、outlink boundary、local vehicle advanceである。全テストsuiteは実行していない。

## 5. 容量補充修正後の最新50台trial

最新成果物は`capacity_refill_v3`とそのdecision traceである。

- driver call数は300。
- completed tripsは50 / 50。
- right-of-entry選定は25 timestep。
- `baseline_information_complete`は25。
- `no_right_of_entry`は275。
- concrete buyer candidateの合計は14。
- general trade rank candidateの合計は14。
- 1意思決定当たり最大候補は1。
- FIFO trueは14。FIFO falseは0。
- local resolvedは14。local unresolvedは0。
- economically feasibleは10。economically infeasibleは4。
- selected transactionsは10。
- selection reasonは全10件`unique_maximum_surplus`。
- buyer数比較は0。local RNGは0。candidate limit reachedは0。
- snapshot固定集合外baseline passageは4件。
- selected transaction timestepsはT=14、20、23、32、43、52、57、60、81、90。
- trial CSVと診断再simulationの成立時刻は完全一致した。

予測対実績は次である。

- buyer・seller計20 Visit。
- actual observedは20。actual unobservedは0。
- candidate passageとactual passageの完全一致は20 / 20。
- 非0差は0。最大絶対差は0 timestep。
- buyer satisfiedは10 / 10。seller satisfiedは10 / 10。

v2で見られた1 timestep差は、正常な予測誤差ではなくoffset 0容量補充漏れが原因だった。修正後、その差は解消した。ただしcandidate予測とactualの一致は、実装全体の正しさの十分条件ではない。単純ネットワークで、candidate計算後に結果を変える外乱が少ないため一致が自然だった可能性がある。

## 6. 未確認事項と次の直接作業

まだ詳細確認していない事項は次である。

- 経済的不成立4件のG、R、surplusと不成立理由。
- buyer候補なしの各時刻の理由分類。nonparticipating物理先頭による遮断、取引相手なし、その他を分ける。
- snapshot固定集合外baseline passage 4件の代表追跡。
- 10成立取引すべての詳細反復監査は行わない。

今回の50台中程度高需要trialでは発生していないものは次である。

- 複数buyer
- 複数seller
- 複数concrete buyer candidate
- 複数general trade rank candidate
- surplus比較による複数候補選択
- buyer数比較
- local RNG
- FIFO false
- local unresolved
- candidate limit N=10到達
- nonparticipatingを含むtrade_scope
- actual未観測
- buyerまたはseller unsatisfied

次に推奨する作業は次の順である。

1. 最新`capacity_refill_v3`について、経済的不成立4件をまとめて確認する。
2. buyer候補なしの理由を分類する。
3. snapshot固定集合外baseline passageの代表ケースを確認する。
4. その後、50台trial監査の終了可否を判断する。
5. 未発生ケースを得るため、需要配置や参加配置を変更した追加trialが必要か判断する。

## 7. capacity_refill_v3の追加監査結果

本小節は、前節で未確認として残していた事項について、その後に実施した追加監査の記録である。前節の未確認一覧は当時の記録として残す。`capacity_refill_v3`の既存集計は上書きしない。

### 7.1 経済的不成立4件

4件とも、FIFO違反、局所仮想計算未解決、情報不足ではない。

共通は次である。

- buyer 1台。seller 1台。trade_scope 2台。
- FIFO preservedはtrue。local virtual calculation resolvedはtrue。
- buyerはbaselineより3 timestep短縮。sellerはbaselineより1 timestep遅延。
- infeasibility reasonは`total_buyer_value_below_required_compensation`。
- G < Rにより経済的不成立。candidateは選択されない。
- remaining意思決定窓はbaseline順位で確定。

各件は次である。

- T=50。buyer `veh_a13`。seller `veh_b12`。G = 0.01550377470139688。R = 1.4569398477533346。surplus = -1.4414360730519378。buyer VOTが非常に低く、seller補償を大幅に賄えない例である。
- T=63。buyer `veh_b17`。seller `veh_a16`。G = 2.5310757582650676。R = 7.86461383460219。surplus = -5.333538076337122。seller VOTが非常に高く、必要補償が大きい例である。
- T=79。buyer `veh_b21`。seller `veh_a20`。G = 0.3364092245338354。R = 0.4077190272970466。surplus = -0.0713098027632112。
- T=84。buyer `veh_b22`。seller `veh_a22`。G = 0.22621441259039682。R = 0.2834800352717827。surplus = -0.05726562268138591。

T=79とT=84は成立境界に比較的近いが、完全比較によりG < Rなので不成立である。Toleranceや丸めは使用していない。

### 7.2 concrete buyer候補0件の11時刻

right-of-entryが選定されたが、concrete buyer候補が0件だった意思決定は11時刻である。

分類は次である。

1. 反対側のP−1母集団先頭Visitがnonparticipatingで、単車線物理prefixを遮断したケースは10件。
2. right-of-entry以外の取引相手が存在しなかったケースは1件。

nonparticipatingによる遮断は次である。

- T=12: `veh_a1`
- T=16: `veh_b3`
- T=28: `veh_a7`
- T=35: `veh_b8`
- T=39: `veh_b9`
- T=46: `veh_a12`
- T=65: `veh_a17`
- T=69: `veh_a18`
- T=75: `veh_b20`
- T=86: `veh_a23`

共通は次である。

- P−1母集団はright-of-entryを含む2台。
- 相手側Visitはnonparticipating。
- 単車線上でそのVisitを越えて後続participating Visitをbuyer prefixへ含めない。
- concrete buyer候補は0件。経済評価前に候補形成が終了する。
- remaining意思決定窓をbaseline順位で確定する。

取引相手なしはT=99である。right-of-entryは`veh_b25`。P−1母集団はright-of-entry自身の1台だけである。concrete buyer候補は0件。baseline順位で確定する。

解釈は次である。nonparticipating 15台の影響は、今回の成立trade_scopeへ入る形ではなく、主としてbuyer候補形成を物理prefixで遮断する形で現れた。nonparticipatingを含む成立trade_scopeは今回発生していない。

### 7.3 snapshot固定集合外baseline交通

診断集計では、snapshot固定集合外baseline passageは4件である。

全件は次である。

- T=12 baseline fork。
  - `veh_b5`。arrival_sourceは`current_visit_outside_snapshot_set`。snapshot_fixedはFalse。baseline arrivalはT=31。baseline passageはT=35。baseline passage rankは9。inlinkは`in_b`。
  - `veh_b6`。arrival_sourceは`current_visit_outside_snapshot_set`。snapshot_fixedはFalse。baseline arrivalはT=35。baseline passageはT=39。baseline passage rankは11。inlinkは`in_b`。
  - `veh_a6`。arrival_sourceは`current_visit_outside_snapshot_set`。snapshot_fixedはFalse。baseline arrivalはT=37。baseline passageはT=41。baseline passage rankは12。inlinkは`in_a`。
- T=14 baseline fork。
  - `veh_b7`。arrival_sourceは`current_visit_outside_snapshot_set`。snapshot_fixedはFalse。baseline arrivalはT=39。baseline passageはT=43。baseline passage rankは13。inlinkは`in_b`。

T=12の代表確認は次である。

- right-of-entryは`veh_b1`。Pは19。P−1は18。
- P−1母集団は`veh_b1`と`veh_a1`の2台。
- snapshot固定集合外3台のarrivalはT=31、35、37であり、P−1母集団とは無関係である。
- T=18からT=31まで交通が空だったわけではない。その間にはsnapshot固定集合内の後続Visitが連続して到着・通過した。snapshot固定集合外Visitはその後続交通へ混入した。

T=12のbaseline passage列は次である。

1. `veh_b1`、T=19、snapshot固定
2. `veh_a1`、T=21、snapshot固定
3. `veh_b2`、T=23、snapshot固定
4. `veh_a2`、T=25、snapshot固定
5. `veh_b3`、T=27、snapshot固定
6. `veh_a3`、T=29、snapshot固定
7. `veh_b4`、T=31、snapshot固定
8. `veh_a4`、T=33、snapshot固定
9. `veh_b5`、T=35、snapshot固定集合外
10. `veh_a5`、T=37、snapshot固定
11. `veh_b6`、T=39、snapshot固定集合外
12. `veh_a6`、T=41、snapshot固定集合外

baseline passage rank 10は欠落していない。snapshot固定集合外だけを抽出したため、9、11、12となった。10位の`veh_a5`はsnapshot固定集合内である。

T=12のsnapshot固定集合外3台は、candidate Visit集合、concrete buyer候補、general trade rank候補、FIFO評価、candidate局所仮想評価、economic evaluationのいずれにも含まれなかった。

結論は次である。snapshot固定集合外Visitは時刻Tの候補へ追加しない。baseline交通としては到着後に物理通過する。候補形成とbaseline交通再現の分離は設計どおりである。

### 7.4 先頭nonparticipating Visitの先行順位確定

意思決定窓内の先頭nonparticipating Visitをbaseline順位で先行確定した事例は14件である。

- T=18: `veh_b3`
- T=26: `veh_a6`
- T=30: `veh_a7`
- T=37: `veh_b8`
- T=41: `veh_b9`
- T=48: `veh_a12`
- T=55: `veh_b14`
- T=67: `veh_a17`
- T=71: `veh_a18`
- T=73: `veh_b19`
- T=77: `veh_b20`
- T=88: `veh_a23`
- T=93: `veh_a25`
- T=95: `veh_b24`

全14件の共通処理は次である。

1. 該当nonparticipating Visitが意思決定窓内先頭である。
2. baseline順位で先行確定する。
3. その時刻のremainingは0件である。
4. right-of-entryはない。
5. final-rank statusは`NO_VISITS_TO_CONFIRM`である。
6. preconfirmed Visitをfinal-rankで重複確定しない。

このtrialでは、先頭nonparticipating先行確定後もremaining参加Visitが残るケースは発生していない。全14件とも、先行確定後のremainingは0件だった。

### 7.5 trade_scope外かつ意思決定窓内Visitのbaseline確定

成立10件について確認した。

選択されたtrade_scopeより外側に、未確定の意思決定窓内Visitが残った事例は0件である。したがって、trade_scope内を採用候補順位で確定し、残る意思決定窓内Visitをbaseline順位で確定する混合処理は今回発生していない。

この分岐は未発生ケースとして残る。次の非対称需要trialでは、意思決定窓内に複数Visitが残る状況を増やすことで、観測可能性が高まる。

### 7.6 Tで順位確定したVisitのT+1再登場防止

確認方法は次である。各Tで、先頭nonparticipatingとして先行確定されたVisitと、selected candidateまたはbaseline final-rankで確定されたVisitを、順位確定Visitとして収集した。T+1で、decision window、remaining decision window、candidate Visit集合、trade_scopeへ再登場していないかを比較した。

結果は次である。

- TからT+1への確定Visit確認は50 Visit。
- 再登場違反は0件。

したがって、Tで意思決定窓内に入り、順位確定されたVisitは、T+1でbaseline到着予測上引き続き6 timestep以内に位置し得ても、順位台帳で確定済みなので未確定Visit集合から除外される。その結果、T+1の意思決定窓、remaining、candidate Visit集合、trade_scopeへ再登場しない。移動する意思決定窓によって同じVisitを重複して順位確定または取引する問題は発生していない。

代表例は、T=12で`veh_b1`と`veh_a1`を確定し、T=13では両Visitとも、意思決定窓、remaining、candidate Visit集合、trade_scopeのいずれにも再登場しないことである。

## 8. 50台中程度高需要trial監査の終了判断と次trial

現在の50台中程度高需要trial監査は、この範囲で終了する。

監査済みは次である。

- trialと診断再simulationの成立時刻一致
- candidate passageとactual passageの比較
- economic infeasible候補4件
- buyer候補0件11時刻
- snapshot固定集合外baseline交通
- 先頭nonparticipating先行確定
- trade_scope外かつ意思決定窓内Visitの有無
- 確定済みVisitのT+1再登場防止
- 全50台completed
- Node別assigned/actual関連集計
- FIFO、local resolved、候補上限、RNG等の全体集計

終了理由は次である。

- 成立10件はすべてbuyer 1台、seller 1台、唯一候補の同型である。
- 同じ型の詳細監査を反復しても新しい情報が少ない。
- 今回発生しなかった分岐を得るには、需要配置を変える方が有効である。
- candidateとactualの一致は正しさの十分条件ではないという留保は維持する。

今回未発生は次である。

- 複数buyer
- 複数seller
- 複数concrete buyer candidate
- 複数general trade rank candidate
- 複数候補間のsurplus比較
- buyer数比較
- local RNG
- FIFO false
- local unresolved
- candidate limit N=10到達
- nonparticipatingを含む成立trade_scope
- trade_scope外かつ意思決定窓内Visitのbaseline確定
- 先頭nonparticipating先行確定後にremaining参加Visitが残るケース
- actual未観測
- buyerまたはseller unsatisfied

次のtrial方針は、利用者の希望に沿う。一方向からの進入を高密度にし、他方からの進入を低密度にする。「一方向はギチギチ、他方向はスキスキ」の非対称需要trialを行う。

目的は次である。

- 高密度側に複数Vehicleの物理列を形成する。
- 低密度側のright-of-entryに対し、高密度側から複数buyer候補が形成される可能性を高める。
- 流入方向によるbuyer・sellerの発生非対称を確認する。
- 複数buyer、複数seller、複数候補、複数候補間のsurplus比較、buyer数比較、local RNG、nonparticipatingのprefix遮断、trade_scope外かつ意思決定窓内Visitのbaseline確定、候補上限への接近の発生可能性を高める。

次の直接作業は、非対称需要trialの車両配分と出発時刻を簡潔に決めることである。現時点では40対10、35対15、45対5等を確定していない。需要配分は次の作業で決める。ネットワーク、単車線、merge Node、horizon 30、候補上限N=10、clearance 1等を原則維持する案から始める。

# 50台非対称需要trialと2流入単車線1共通outlink mergeの候補構造分析（2026-10-13）

本節は50台中程度高需要trialの後に行った非対称需要trialの時系列記録である。

core design上の正本は、第4巻末尾の「2流入単車線1共通outlink mergeのP−1候補構造と将来の二層意思決定窓案（2026-10-13）」である。

本節はtrial条件、成果物、実行結果、診断集計、考察経緯を記録する。

現在の1共通outlink mergeで確認した事項と観測結果を、複数outlinkや十字路へ一般化しない。

## 1. trialと診断の成果物

新規trial script:

- research_scripts/run_tvt_mp_50_vehicle_asymmetric_demand_trial.py

新規診断script:

- research_scripts/diagnose_tvt_mp_50_vehicle_asymmetric_demand_decision_trace.py

trial directory:

- research_outputs/trial/tvt_mp_50_vehicle_asymmetric_demand_seed_1_initial

diagnostic directory:

- research_outputs/trial/tvt_mp_50_vehicle_asymmetric_demand_seed_1_initial_decision_trace

これらは既存の中程度高需要50台trialとは別の成果物である。既存成果物は削除も上書きもしていない。

## 2. 非対称需要trial条件

- Vehicle総数50台
- 高密度側はorig_a、40台
- veh_a1からveh_a40
- orig_aはT=5からT=44まで毎timestep 1台
- 低密度側はorig_b、10台
- veh_b1からveh_b10
- orig_bの出発時刻はT=5、9、13、17、21、25、29、33、37、41
- T=5ではorig_aとorig_bの両方から出発
- 同一時刻のspec順はorig_a、orig_b
- 全50台participating
- nonparticipating 0台
- declared VOTはtrue VOTと同値
- traffic seed 0
- VOT seed 1
- evaluation T=0から299
- INTERNAL_TSIZE 330
- baseline horizon 30
- max candidate Visit count 10
- clearance 1 timestep
- 2流入1流出
- 両inlinkは単車線
- 両inlinkは同じ1本のoutlinkへ合流
- merge NodeだけTVT-MP対象

## 3. trial実行結果

- evaluation終了検証は全項目合格
- World.T = 300
- completed trips 50 / 50
- transaction count 7
- feasible 7
- infeasible 0
- unavailable 0
- buyer Visit 7
- seller Visit 7
- nonparticipating Visit 0
- trialの総実行時間は約32.3秒

成立取引時刻:

- T=20
- T=24
- T=26
- T=36
- T=38
- T=44
- T=45

## 4. 診断結果

- driver wrapper call数 300
- decision summary 300行
- baseline_information_complete 40
- not_built_no_right_of_entry 260
- final-rank selected_candidate_ranks 7
- final-rank baseline_fallback_ranks 33
- final-rank no_visits_to_confirm 260
- right-of-entry selected 40
- right-of-entry no_right_of_entry 260
- concrete buyer candidate合計12
- general trade rank candidate合計12
- FIFO true 12
- FIFO false 0
- local resolved 12
- local unresolved 0
- economic evaluation candidate 12
- economically feasible 7
- economically infeasible 5
- selected candidate 7
- buyer数比較 0
- local RNG 0
- candidate limit reached 0
- snapshot固定集合外baseline passage 43件
- trial CSVと診断再simulationの成立時刻は完全一致

非対称需要向け集計:

- 1意思決定当たり最大candidate Visit数 2
- P−1 eligible count before limitの最大 2
- concrete buyer候補数の最大 1
- general trade rank候補数の最大 1
- candidate内buyer数の最大 1
- candidate内seller数の最大 1
- 選択trade_scopeの最大件数 2
- 複数buyer発生時刻なし
- 複数seller発生時刻なし
- 複数concrete buyer candidate発生時刻なし
- 複数general trade rank candidate発生時刻なし
- 複数候補間surplus比較なし
- buyer数比較なし
- local RNGなし
- candidate limit到達なし
- trade_scope外かつ意思決定窓内Visitのbaseline確定なし
- 選択取引buyerはorig_a 4件、orig_b 3件
- 選択取引sellerはorig_a 3件、orig_b 4件

## 5. 長い物理列とP−1候補母集団の違い

高密度側orig_aには長い物理列が形成された。低密度側orig_bがright-of-entryになった時刻でも、orig_aのsnapshot物理列には多数のVehicleが存在した。

例:

- T=44ではorig_bのveh_b9がright-of-entry
- P=52
- orig_aのsnapshot物理列にはveh_a11からveh_a30まで存在
- しかしcandidate Visitはveh_b9とveh_a14の2台だけ
- P−1候補母集団も2台

次を同一視しない。

- inlink上に物理的に存在するVehicle
- 順位未確定Visit
- baseline arrivalがP−1以前のVisit
- candidate Visit
- trade_scope内Visit

過去の意思決定で順位確定済みのVisitは、未確定Visit集合から除外される。未確定でもbaseline arrivalがP−1より後なら、今回の候補母集団へ入らない。

## 6. 複数sellerが生じない理由

right-of-entryをS、そのbaseline passage timestepをPとする。

Sと同じ単車線inlinkの後続車S2はSを追い越せない。S2が対象Nodeへ到着できるのは、早くてもSが物理先頭から外れるP以降である。

候補母集団条件は、baseline_arrival_timestep <= P−1 である。

したがってS2はSに基づくP−1候補母集団へ入らず、同じ取引のsellerにならない。

この結論は、同一inlinkが単車線で追越しがない現行条件を前提とする。

## 7. 現在のmergeにおける複数buyerの観測と未確認事項

ここは、両inlinkが同じ1本のoutlinkへ合流する現在のmergeに限定する。

right-of-entryをS、そのbaseline passage timestepをPとする。反対側inlinkの物理先頭車をB1、その後続車をB2とする。

40対10の非対称需要trialでは、長いorig_a物理列があっても最大P−1母集団は2台だった。candidate内buyer数とseller数の最大は各1台だった。trade_scope最大2台、general trade rank candidate最大1件だった。これは確認済みの観測結果である。今回のtrialでは、反対側inlinkからP−1候補母集団へ入ったbuyerは物理先頭B1の1台だけだった。

共通outlink側の容量不足または入口空間不足でSが通過できない場合、B1も同じ制約を受ける。この場合、B1がSを越えて先行通過し、B2を早期に物理先頭へ進めることはできない。

今回のtrialの限定調査では、比較可能12件のすべてでB1はSより先にbaseline通過せず、全件でB1 passage = P+2だった。したがって、今回のtrialにはB1先行通過事例がなかったことを確認済みである。一方、S側inlink固有またはS固有の一時スキップを意図的に生じさせる別条件を含め、現在のmergeのあらゆる交通状態でB1先行通過が絶対に不可能であることは未証明である。したがって、複数buyerが構造的に絶対不可能とはまだ記録しない。

複数outlinkでは、さらに次が起こり得る。

- Sの進路outlinkだけが混雑
- B1の進路outlinkは通過可能
- Sが一時スキップ
- B1がSより先に通過
- B2が早く物理先頭となる

この場合、B2がSのP−1以前に到着する可能性を否定できない。したがって、複数buyerが生じないという説明を十字路や複数outlinkへ一般化しない。

## 8. 現段階の限定的結論と未確認事項

確認済み:

- 同一単車線inlink上のS後続車S2は、Sに基づくP−1候補母集団へ入らず、同じ取引のsellerにならない
- 今回のtrialでは複数buyer・複数seller・複数候補は発生しなかった
- 共通outlink側制約はB1の先行通過を妨げる
- 40対10の非対称需要trialでは、長いorig_a物理列があっても最大P−1母集団は2台だった
- candidate内buyer数とseller数の最大は各1台だった
- trade_scope最大2台、general trade rank candidate最大1件だった

今回のtrialの限定調査により、次は確認済みである。

- 比較可能ケース12件すべてで、B1はSより先にbaseline通過しなかった
- B1後続B2を観測できた11件すべてで、B2 arrival > P−1であった
- 今回のtrialで複数buyerが形成されなかった直接的な時間関係を確認した
- 今回のtrialに関する原因分析は完了した

一般命題上の留保:

- S側固有の一時スキップを意図的に発生させた別条件で、B1がSより先に通過し、B2がP−1以前に到着できるかは未検証である
- 現行mergeで複数buyerが構造的に可能か不可能かの最終判断は、4十字路trial等の結果を踏まえて行う
- 複数buyerが構造的に絶対不可能であることは、現時点では記録しない

これらの確認済み事項と観測結果を、複数outlink、異なる進路、右左折、3流入以上、複車線、進路別待ち列等へ一般化しない。

## 9. S・B1通過順とB2到着時刻の限定調査

本小節は、50台非対称需要trialにおいて、right-of-entry Sと反対側inlink先頭B1のbaseline通過順、およびB1後続B2のbaseline arrival timestepを確認した結果を記録する。

### 比較可能12件（SとB1がともにcandidate Visit）

- T=12: S veh_b1:1、P 19、B1 veh_a1:1 passage 21
- T=16: S veh_b2:1、P 24、B1 veh_a3:1 passage 26
- T=20: S veh_b3:1、P 28、B1 veh_a4:1 passage 30
- T=21: S veh_a5:1、P 31、B1 veh_b4:1 passage 33
- T=24: S veh_b4:1、P 33、B1 veh_a6:1 passage 35
- T=26: S veh_a7:1、P 36、B1 veh_b5:1 passage 38
- T=32: S veh_a9:1、P 39、B1 veh_b6:1 passage 41
- T=33: S veh_a10:1、P 43、B1 veh_b7:1 passage 45
- T=36: S veh_b7:1、P 45、B1 veh_a11:1 passage 47
- T=38: S veh_a12:1、P 48、B1 veh_b8:1 passage 50
- T=44: S veh_b9:1、P 52、B1 veh_a14:1 passage 54
- T=45: S veh_a15:1、P 55、B1 veh_b10:1 passage 57

集計:

- 比較可能ケース12件
- B1がSより先にbaseline通過したケース0件
- 全件でSが先に通過した
- 全件でB1 passage = P+2

### B2を観測できた11件

- T=12: B2 veh_a2、arrival 21、P−1 18
- T=16: B2 veh_a4、arrival 26、P−1 23
- T=20: B2 veh_a5、arrival 30、P−1 27
- T=21: B2 veh_b5、arrival 34、P−1 30
- T=24: B2 veh_a7、arrival 35、P−1 32
- T=26: B2 veh_b6、arrival 38、P−1 35
- T=32: B2 veh_b7、arrival 42、P−1 38
- T=33: B2 veh_b8、arrival 46、P−1 42
- T=36: B2 veh_a12、arrival 47、P−1 44
- T=38: B2 veh_b9、arrival 50、P−1 47
- T=44: B2 veh_a15、arrival 54、P−1 51

集計:

- B2観測11件
- B2 arrival <= P−1は0件
- 全件でB2 arrival > P−1
- B2 arrivalはP+2またはP+3
- T=45は反対側inlinkにB1後続B2が存在しないため、B2未観測

代表例T=44:

- S = veh_b9:1、P = 52、P−1 = 51
- B1 = veh_a14:1、B1 baseline arrival = 50、B1 baseline passage = 54
- B2 = veh_a15、B2 baseline arrival = 54、B2 baseline passage = 55
- B2 arrival 54 > P−1 51

結論:

- 今回のtrialではB1先行通過は発生しなかった。
- B2はすべてP−1より後に到着した。
- したがって今回のtrialで複数buyerが形成されなかった直接的な時間関係を確認した。
- 今回のtrialに関する原因分析は完了した。
- 一般的な構造的不可能性は証明していない。

## 10. 二層意思決定窓案の位置付け

第4巻の2026-10-13節に記録した二層案を参照する。

- 近接層: 到着まで1〜3 timestep
- 遠方層: 到着まで4〜6 timestep
- 非当事者の近接層はbaseline順位で確定
- 非当事者の遠方層は未確定のまま後続意思決定へ残す

この案は未採用・未実装である。現在の1共通outlink mergeで複数sellerを発生させる方法とは位置付けない。複数buyerについては、現在のmergeで絶対に発生しないとまだ確定していない。二層案が複数buyer形成へ影響するかも現時点では未確認である。二層案は現在の非対称需要trialおよび今回の限定調査だけでは採用しない。4十字路ネットワークtrialの結果を確認した後で、導入適否を判断する。

## 11. 次のtrial方針

次のtrialは4つの十字路を含むネットワークで行う。非対称需要trialの限定調査は完了し、原因分析は一区切りとする。

確認対象:

- 複数流入
- 複数流出
- 異なる進路
- 右左折
- 単車線
- 複数TVT-MP対象Node
- 3流入以上での複数buyer・複数seller
- 複数outlinkでSが一時スキップされB1が先行通過するケース
- 進路別物理条件
- 複数Node間の交通状態
- 後続Node訪問との順位整合
- baseline予測とcandidate予測への交差点間交通の影響

次の直接作業:

1. 4十字路ネットワークtrialの条件整理へ進む。
2. ネットワーク形状、OD、進路、右左折、TVT-MP対象Node、需要条件を整理する。
3. 二層案はまだ実装しない。

# 単独十字路12台trialの実行・候補21件・時系列監査（2026-10-14）

- 本節は、単独十字路12台trialの条件、実行結果、診断集計、候補形成、経済評価、時系列監査を記録する。
- core design上の整理と次段階は、第4巻末尾の
  「単独十字路4流入4流出trialで確認した候補形成構造と次段階（2026-10-14）」
  を正本とする。
- 今回のtrialは、小規模な4流入・4流出条件でTVT-MPの基本動作を監査するためのtrialである。
- 同一inlink上の連続する複数buyer・複数sellerを検証する高需要trialではない。

## 1. scriptと成果物

trial script:
- research_scripts/run_tvt_mp_single_cross_intersection_12_vehicle_trial.py

診断script:
- research_scripts/diagnose_tvt_mp_single_cross_intersection_12_vehicle_decision_trace.py

trial directory:
- research_outputs/trial/tvt_mp_single_cross_intersection_12_vehicle_seed_1_initial

diagnostic directory:
- research_outputs/trial/tvt_mp_single_cross_intersection_12_vehicle_seed_1_initial_decision_trace

trial出力:
- manifest.json
- run_summary.txt
- tvt_mp_nodes.csv
- tvt_mp_scenario.csv
- tvt_mp_transactions.csv
- tvt_mp_vehicles.csv
- tvt_mp_visits.csv
- vehicle_vot.csv

診断出力:
- decision_summary.csv
- candidate_summary.csv
- selected_result_summary.csv
- decision_trace.json

既存のtrial・診断成果物は削除も上書きもしていない。

## 2. ネットワーク条件

Nodeは5つ。

- intersection
- north
- east
- south
- west

中央Node:
- intersection
- TVT-MP対象
- inlink 4本
- outlink 4本
- clearance 1 timestep

Linkは8本。

進入Link:
- north_to_intersection
- east_to_intersection
- south_to_intersection
- west_to_intersection

退出Link:
- intersection_to_north
- intersection_to_east
- intersection_to_south
- intersection_to_west

全Link:
- length 200 m
- 単車線
- free-flow speed 60000 / 3600 m/s
- UXsimの既定容量

経路:
- Vehicleにはoriginとdestinationだけを指定
- specified_routeは使用しない
- 固定Link列を使用しない
- UXsimの通常の動的経路選択を維持
- 迂回防止のための人工的なネットワーク制約は設けない

## 3. Vehicle条件

Vehicle総数:
- 12台

全Vehicle:
- participating
- nonparticipating 0台
- declared VOT = true VOT
- VOTは既存trialと同じlognormal生成
- TRAFFIC_SEED = 0
- VOT_SEED = 1

同一出発時刻のVehicleSpec順:
1. north
2. east
3. south
4. west

T=5:
- veh_n1: north -> south
- veh_e1: east -> west
- veh_s1: south -> north
- veh_w1: west -> east

直接経路ではstraightに相当する4 OD。

T=9:
- veh_n2: north -> east
- veh_e2: east -> south
- veh_s2: south -> west
- veh_w2: west -> north

直接経路ではleftに相当する4 OD。

T=13:
- veh_n3: north -> west
- veh_e3: east -> north
- veh_s3: south -> east
- veh_w3: west -> south

直接経路ではrightに相当する4 OD。

U-turn ODは設定していない。

ただし、movementはODから決めつけず、中央Nodeで実際に使用したinlinkとoutlinkから事後分類した。

## 4. 時間条件

- evaluation T=0から299
- INTERNAL_TSIZE = 330
- baseline horizon 30 timestep
- candidate上限N=10
- clearance 1 timestep
- EXPECTED_DRIVER_CALL_COUNT = 300
- timestep size 1秒

## 5. trial実行結果

- evaluation終了検証は全項目合格
- World.T = 300
- completed trips 12 / 12
- transaction count 2
- feasible 2
- infeasible 0
- unavailable 0
- buyer Visit 2
- seller Visit 6
- nonparticipating Visit 0

実行時間:
- setup / finalize 約14.487秒
- exec_simulation 約4.159秒
- total 約18.650秒

成立取引時刻:
- T=16
- T=20

## 6. 実現movementと経路結果

中央Nodeで実際に使用したinlinkとoutlinkから集計した結果:

- straight 4 Visit
- left 4 Visit
- right 4 Visit
- u_turn 0 Visit
- unknown 0 Visit
- intersection再訪Vehicle 0台

全12台について、計画ODに対応する直接movementが実現した。

予想外の迂回、U-turn、中央Node再訪は今回発生しなかった。

ただし、経路を固定した結果ではない。
UXsimの動的経路選択による今回の実現結果である。

## 7. decision trace診断結果

- driver wrapper call数 300
- decision summary 300行
- baseline_information_complete 3
- not_built_no_right_of_entry 297
- right-of-entry selected 3
- right-of-entry no_right_of_entry 297
- final-rank selected_candidate_ranks 2
- final-rank baseline_fallback_ranks 1
- final-rank no_visits_to_confirm 297
- 候補形成時刻:
  T=12、16、20
- concrete buyer candidate合計21
- general trade rank candidate合計21
- 1意思決定当たり最大concrete buyer candidate 7
- 1意思決定当たり最大general trade rank candidate 7
- FIFO true 21
- FIFO false 0
- local resolved 21
- local unresolved 0
- economic evaluation candidate 21
- economically feasible 8
- economically infeasible 13
- selected candidate 2
- buyer数比較による選択 0
- local RNG使用 0
- candidate limit到達 0
- snapshot固定集合外baseline passage 4件

selection reason:
- no_economically_feasible_candidate 1件
- unique_maximum_surplus 2件
- maximum_surplus_then_unique_maximum_buyer_count 0件
- final_tie_resolved_by_local_rng 0件

trial CSVの成立時刻と診断再simulationの成立時刻は完全一致した。

## 8. 候補形成の規模

T=12、16、20の各意思決定で:

- candidate Visit 4台
- P−1 eligible count before limit 4台
- concrete buyer candidate 7件
- general trade rank candidate 7件
- candidate内buyer最大3台
- candidate内seller最大3台

3時刻合計:
- candidate 21件
- 全21件でFIFO preserved
- 全21件でcandidate局所仮想計算resolved

複数buyerを含む候補:
- T=12、16、20で発生

複数sellerを含む候補:
- T=12、16、20で発生

複数候補間surplus比較:
- T=16、20で発生

今回形成された複数buyer・複数sellerは、それぞれ異なるinlinkに1台ずつ存在する構造だった。

同一inlink上の連続buyer・連続sellerは今回未確認である。

## 9. T=12第一波のbaseline

T=12時点の各inlink物理列:

north:
- veh_n1
- veh_n2

east:
- veh_e1
- veh_e2

south:
- veh_s1
- veh_s2

west:
- veh_w1
- veh_w2

第一波4台のbaseline arrivalはすべてT=18。

固定tiebreakerによるbaseline通過順:
1. veh_e1: arrival 18、passage 19
2. veh_s1: arrival 18、passage 21
3. veh_w1: arrival 18、passage 23
4. veh_n1: arrival 18、passage 25

right-of-entry:
- veh_e1
- P = 19
- P−1 = 18

4台すべてarrival <= P−1を満たした。

T=12の意思決定窓内Visit:
- veh_e1
- veh_s1
- veh_w1
- veh_n1

4台から7候補を形成した。

## 10. T=12の7候補と経済評価

候補1:
- buyer:
  veh_w1
- sellers:
  veh_e1
  veh_s1
- G = 0.17509189607316206
- R = 3.2445330405768478
- surplus = -3.0694411445036858
- economically infeasible

時間変化:
- veh_w1: 23 -> 19、4 timestep短縮
- veh_e1: 19 -> 21、2 timestep遅延
- veh_s1: 21 -> 23、2 timestep遅延

候補2:
- buyer:
  veh_s1
- seller:
  veh_e1
- G = 1.0442185618892235
- R = 2.2003144786876243
- surplus = -1.1560959167984008
- economically infeasible

時間変化:
- veh_s1: 21 -> 19、2 timestep短縮
- veh_e1: 19 -> 21、2 timestep遅延

候補3:
- buyers:
  veh_s1
  veh_w1
- seller:
  veh_e1
- G = 1.1317645099258045
- R = 4.400628957375249
- surplus = -3.2688644474494444
- economically infeasible

時間変化:
- veh_s1: 21 -> 19、2 timestep短縮
- veh_w1: 23 -> 21、2 timestep短縮
- veh_e1: 19 -> 23、4 timestep遅延

候補4:
- buyer:
  veh_n1
- sellers:
  veh_e1
  veh_s1
  veh_w1
- G = 3.2054925209733423
- R = 3.332078988613429
- surplus = -0.12658646764008674
- economically infeasible

時間変化:
- veh_n1: 25 -> 19、6 timestep短縮
- veh_e1: 19 -> 21、2 timestep遅延
- veh_s1: 21 -> 23、2 timestep遅延
- veh_w1: 23 -> 25、2 timestep遅延

候補5:
- buyers:
  veh_w1
  veh_n1
- sellers:
  veh_e1
  veh_s1
- G = 2.31208691005539
- R = 6.4890660811536955
- surplus = -4.1769791710983055
- economically infeasible

時間変化:
- veh_w1: 23 -> 19、4 timestep短縮
- veh_n1: 25 -> 21、4 timestep短縮
- veh_e1: 19 -> 23、4 timestep遅延
- veh_s1: 21 -> 25、4 timestep遅延

候補6:
- buyers:
  veh_s1
  veh_n1
- sellers:
  veh_e1
  veh_w1
- G = 3.1812135758714515
- R = 4.48817490541183
- surplus = -1.3069613295403784
- economically infeasible

時間変化:
- veh_s1: 21 -> 19、2 timestep短縮
- veh_n1: 25 -> 21、4 timestep短縮
- veh_e1: 19 -> 23、4 timestep遅延
- veh_w1: 23 -> 25、2 timestep遅延

候補7:
- buyers:
  veh_s1
  veh_w1
  veh_n1
- seller:
  veh_e1
- G = 2.2002620169169185
- R = 6.600943436062873
- surplus = -4.400681419145954
- economically infeasible

時間変化:
- veh_s1: 21 -> 19、2 timestep短縮
- veh_w1: 23 -> 21、2 timestep短縮
- veh_n1: 25 -> 23、2 timestep短縮
- veh_e1: 19 -> 25、6 timestep遅延

T=12では7候補すべて、
total_buyer_value_below_required_compensation
により不成立だった。

候補形成、FIFO、局所仮想計算の失敗ではない。

最も成立に近かったのは候補4であり、
surplus = -0.12658646764008674
だった。

内部計算ではToleranceや丸めを使わず、完全比較を行うため不成立である。

T=12の最終結果:
- no_economically_feasible_candidate
- 第一波4台をbaseline順位で確定

確定順位:
1. veh_e1
2. veh_s1
3. veh_w1
4. veh_n1

## 11. T=12候補4の局所仮想計算

対象:
- buyer veh_n1
- sellers veh_e1、veh_s1、veh_w1

拘束順位:
- veh_n1
- veh_e1
- veh_s1
- veh_w1

時系列:
- T=12〜17:
  4台ともNode未到着。
  not_arrived_at_target_nodeで一時スキップ。
- T=18:
  veh_n1、veh_e1、veh_s1、veh_w1がNodeへ到着。
  到着登録は通過試行後なので同時刻には通過しない。
- T=19:
  veh_n1通過。
  veh_e1はclearance未充足で停止。
- T=20:
  clearance待ち。
- T=21:
  veh_e1通過。
  veh_s1はclearance未充足で停止。
- T=22:
  clearance待ち。
  veh_n2、veh_e2がNodeへ到着。
- T=23:
  veh_s1通過。
  veh_w1はclearance未充足で停止。
  veh_s2がNodeへ到着。
- T=24:
  clearance待ち。
- T=25:
  veh_w1通過。
  veh_w2がNodeへ到着。
  取引対象4台の必要な通過観測が揃いresolved=True。

第2波Vehicleも局所仮想Worldの交通から除外されていない。

T=25の拘束順位外FCFS候補には、
- veh_n2
- veh_e2
- veh_s2
が存在した。

ただし、veh_w1通過直後のclearance不足により、veh_n2から停止した。

取引対象4台の観測が揃ったため、局所仮想計算はT=25で終了した。

## 12. T=16第二波のbaselineと候補形成

T=16時点では、各inlinkに3台ずつ存在した。

north:
- veh_n1
- veh_n2
- veh_n3

east:
- veh_e1
- veh_e2
- veh_e3

south:
- veh_s1
- veh_s2
- veh_s3

west:
- veh_w1
- veh_w2
- veh_w3

第一波4台はT=12で順位確定済み。

第一波baseline通過:
1. veh_e1: 19
2. veh_s1: 21
3. veh_w1: 23
4. veh_n1: 25

第二波baseline通過:
5. veh_e2: arrival 22、passage 27
6. veh_s2: arrival 22、passage 29
7. veh_w2: arrival 23、passage 31
8. veh_n2: arrival 25、passage 33

right-of-entry:
- veh_e2
- P = 27
- P−1 = 26

第二波4台すべてarrival <= P−1を満たした。

意思決定窓内Visit:
- veh_e2
- veh_s2

P−1候補母集団:
- veh_e2
- veh_s2
- veh_w2
- veh_n2

意思決定窓とP−1候補母集団は一致しなくてよい。
これは設計どおりである。

第二波4台から7候補を形成した。

economically feasible:
- 5件

選択:
- candidate identity:
  intersection|veh_n2:1
- selection reason:
  unique maximum surplus

## 13. T=16の選択候補

buyer:
- veh_n2

sellers:
- veh_e2
- veh_s2
- veh_w2

baseline順位:
- veh_e2
- veh_s2
- veh_w2
- veh_n2

採用候補順位:
- veh_n2
- veh_e2
- veh_s2
- veh_w2

予測時間変化:
- veh_n2:
  baseline 33 -> candidate 26
  7 timestep短縮
- veh_e2:
  baseline 27 -> candidate 28
  1 timestep遅延
- veh_s2:
  baseline 29 -> candidate 30
  1 timestep遅延
- veh_w2:
  baseline 31 -> candidate 32
  1 timestep遅延

経済計算:
- G = 8.744536946368566
- R = 1.526312266525999
- surplus = 7.218224679842567

この候補が7候補中の一意なmaximum surplusだった。

T=16では複数buyer候補も形成され、一部は経済的に成立した。
しかし、それらは選択候補よりsurplusが低かった。

## 14. T=16選択候補の局所仮想計算

局所仮想計算では、T=12で確定済みの第一波順位を先に維持し、その後にT=16の採用候補順位を適用した。

全拘束順位:
1. veh_e1
2. veh_s1
3. veh_w1
4. veh_n1
5. veh_n2
6. veh_e2
7. veh_s2
8. veh_w2

時系列:
- T=16〜17:
  第一波・第二波ともNode未到着。
- T=18:
  第一波4台が到着。
- T=19:
  veh_e1通過。
- T=20:
  clearance待ち。
- T=21:
  veh_s1通過。
- T=22:
  clearance待ち。
  veh_e2、veh_s2が到着。
- T=23:
  veh_w1通過。
  veh_w2が到着。
- T=24:
  clearance待ち。
- T=25:
  veh_n1通過。
  veh_n2がNodeへ到着。
  同じT=25の通過試行時点では未到着だったため、veh_n2は一時スキップされた。
- T=26:
  buyer veh_n2通過。
- T=27:
  clearance待ち。
- T=28:
  seller veh_e2通過。
- T=29:
  clearance待ち。
- T=30:
  seller veh_s2通過。
- T=31:
  clearance待ち。
- T=32:
  seller veh_w2通過。
  取引対象4台の必要な通過観測が揃いresolved=True。

到着登録と通過試行の処理順により、VehicleはNodeへ到着した同じtimestepには通過しない。

第一波の確定順位、第二波の採用候補順位、clearance、到着時刻、終了条件は整合していた。

## 15. T=20第三波と成立取引

T=20でもcandidate Visit 4台と7候補が形成された。

選択候補:
- buyer:
  veh_w3
- sellers:
  veh_n3
  veh_e3
  veh_s3
- buyer 1台
- seller 3台
- trade_scope 4台
- selection reason:
  unique maximum surplus

予測:
- veh_w3:
  baseline 40 -> candidate 33
  7 timestep短縮
- veh_n3:
  baseline 34 -> candidate 35
  1 timestep遅延
- veh_e3:
  baseline 36 -> candidate 37
  1 timestep遅延
- veh_s3:
  baseline 38 -> candidate 39
  1 timestep遅延

経済計算:
- G = 5.074432623897665
- R = 1.3741551491655684
- surplus = 3.7002774747320966

複数buyer候補も形成され、一部は経済的に成立した。
ただし、veh_w3単独buyer候補のsurplusが最大だった。

T=20はT=16と同型の構造である。
全candidateとtrial CSV・診断再simulationの整合は確認済みであり、同じ粒度のtimestep手作業監査は反復しない。

## 16. 成立取引の実績

T=16取引:
- buyer veh_n2
- sellers veh_e2、veh_s2、veh_w2
- buyer支払総額:
  1.526312266525999
- seller補償総額:
  1.526312266525999
- ex-post feasible
- buyer satisfied 1
- seller satisfied 3
- buyer realized gain:
  7.218224679842567
- seller realized gain合計:
  0

T=20取引:
- buyer veh_w3
- sellers veh_n3、veh_e3、veh_s3
- buyer支払総額:
  1.3741551491655684
- seller補償総額:
  1.3741551491655684
- ex-post feasible
- buyer satisfied 1
- seller satisfied 3
- buyer realized gain:
  3.7002774747320966
- seller realized gain合計:
  0

sellerはいずれも必要補償額と同額を受領した。

## 17. candidate予測とactual結果

成立取引の8 Visitについて:

- candidate passageとactual passageの不一致 0件
- predicted route情報とactual routeの不一致 0件
- formal route情報とactual routeの不一致 0件
- predicted route情報とformal route情報の不一致 0件
- assigned rankとactual Node passage rankの不一致 0件

当時の記録は、この12台trialの観察事実である。当該trialでは不一致が0件だった。

今回の最新結論は、C順位（Node連続・通過試行優先順位）とActual順位（Node連続）の一致を必須としない。順位不一致、temporary skip、downstream spillback下のoutlink入口空間、Candidate P Actual P全件一致の静的反証監査、および未完了の動的反証診断は、末尾の「Candidate P対Actual P全件一致の静的反証監査、Node連続順位の再解釈、および動的反証診断の未完了事項（2026-10-19）」を正本とする。C順位（Node連続）をCandidate予測通過順位と読まない。

ただし、上記の「未完了の動的反証診断」は2026-10-19時点の記録である。動的反証診断は2026-10-20に完了した。最新正本は、同節末尾の「動的反証診断完了、Candidate P対Actual Pの強い物理的一致、およびnonparticipating約20％混入trialへの移行（2026-10-20）」である。

predicted route fieldは、candidate予測記録に付属するroute情報であり、candidate局所仮想計算が進路自体を独自予測したという意味ではない。

candidate局所仮想計算では、baseline処理で得たrouteを使用する。

formal route fieldは順位確定時に保存されたroute情報である。

actual route fieldは実Worldで実際に通過したoutlinkである。

実Worldの進路はformal routeにより強制されず、UXsimがその時点で決定したlive routeを使用する。

今回3者が一致したことは、実Worldへformal routeを強制した結果ではない。

同一baseline仮想計算の同一Visitでは、Node到着時に決まったroute_next_linkに従って通過する。
到着記録のroute_next_link_nameと通過時のlive route_next_linkの一致検査は、この同一Visit内の整合性検査である。

この一致検査を異なるbaseline計算間の進路固定と誤認して、一時的に一致検査を削除するコード変更とテスト追加を行ったが、前提誤認が判明したため採用しなかった。

変更はgit restoreで完全に破棄済みであり、UXsim本体と既存テストには残っていない。

## 18. 今回確認できたこと

確認済み:
- 4 inlink・4 outlinkの中央NodeでTVT-MPが完走
- 12台全車完走
- straight、left、rightを各4台確認
- u_turn、unknown、中央Node再訪なし
- candidate Visit 4台
- 7候補形成
- buyer最大3台
- seller最大3台
- 21候補すべてFIFO preserved
- 21候補すべてlocal resolved
- T=16、20で複数候補間surplus比較
- buyer 1台・seller 3台の取引が2件成立
- 第一波のbaseline fallback
- 確定済み第一波順位を維持した第二波candidate局所仮想計算
- candidate予測、actual passage、順位の一致

上記「順位の一致」は、2026-10-14時点の12台trial観察である。C順位（Node連続）とActual順位の一致必須契約ではない。最新結論は末尾の2026-10-19節を読む。

今回未確認:
- 同一inlink上の連続する複数buyer
- 同一inlink上の連続する複数seller
- それらを含む経済的成立候補
- それらが最終選択されるケース
- nonparticipatingを含む単独十字路取引
- candidate limit N=10到達
- local RNG
- FIFO false
- local unresolved
- 高密度条件での正常なcandidate予測差

## 19. 次のtrial方針

次は、同じ単独十字路ネットワークでVehicle数を増やす。

維持:
- 5 Node
- 8 Link
- 各Link 200 m
- 単車線
- 中央NodeだけTVT-MP対象
- clearance 1
- OD指定
- UXsimの動的経路選択
- specified_route不使用
- 最初は全車participating
- 二層意思決定窓案は未実装

変更対象:
- Vehicle数
- 出発時刻
- 方向別投入配置

確認目的:
- 同一inlink上の複数Vehicleが同じP−1候補母集団へ入るか
- 同一inlink上の複数buyer候補
- 同一inlink上の複数seller候補
- それらの経済的成立
- それらの最終選択
- 高需要時のcandidate予測とactual結果の差

同一inlink上の連続buyer・sellerが形成されない場合は、
- 物理的にP−1までに到着できないためか
- 過去の意思決定で順位確定済みとなったためか
を区別する。

この結果を確認するまで、二層意思決定窓案は採用・実装しない。

2026-10-14時点の次trial方針は、上記の単独十字路でのVehicle増加である。この方針の本文は当時の記録として残す。

2026-10-19時点の未完了作業は、downstream spillback extended south pulse trialにおけるCandidate P対Actual P全件一致の動的反証診断である。再開手順の正本は、末尾の「Candidate P対Actual P全件一致の静的反証監査、Node連続順位の再解釈、および動的反証診断の未完了事項（2026-10-19）」である。

この未完了記述は当時の記録である。動的反証診断は2026-10-20に完了した。最新正本は同節末尾の2026-10-20追記である。次の未完了作業は、全参加条件の次のtrialとして、nonparticipating約20％の非参加車両混入trialを設計することである。

# Candidate P対Actual P全件一致の静的反証監査、Node連続順位の再解釈、および動的反証診断の未完了事項（2026-10-19）

本節は、downstream spillback extended south pulse trialの研究CSV、診断スクリプトの順位表示修正、T=316のNode連続順位の入れ替わり、全158取引の予測通過時刻と実通過時刻の集計、および全観測件一致に対する静的反証監査を、実装再開用に記録する。

検索時は、見出しを覚えていなくても、次の語で本文を探す。Candidate P Actual P 全件一致。予測通過時刻。実通過時刻。C順位。Actual順位。Node連続順位。通過試行優先順位。順位不一致。情報漏洩。循環参照。共有状態。downstream spillback。outlink入口空間。outlink終端境界。動的反証診断。未完了。再開手順。診断スクリプトの順位表示修正。

状態は未完了である。静的監査の分類はCである。動的反証診断は未実施である。productionコード、テスト、trialスクリプト、診断スクリプトは、本節を書いた時点で変更していない。

この4文は本節作成時点（2026-10-19）の記録である。「動的反証診断は未実施」「状態は未完了」は、当時の動的反証診断待ちを指す。2026-10-20追記が最新正本である。静的監査の分類C自体は維持する。動的反証診断完了後の次の未完了作業と再開手順は、同節末尾の2026-10-20追記を読む。

## 1. 対象trialと出力

trial名:

- `tvt_mp_two_cross_intersections_downstream_spillback_extended_south_pulse_seed_1_initial`

研究CSV:

- `research_outputs/trial/tvt_mp_two_cross_intersections_downstream_spillback_extended_south_pulse_seed_1_initial/tvt_mp_visits.csv`

診断スクリプト:

- `research_scripts/diagnose_tvt_mp_two_cross_intersections_post_fix_multiple_buyer_transactions.py`

この診断スクリプトのhookは、production本体の通過判定ではない。`tvt_mp_visits.csv` の生成経路は production の research output である。診断hookの表示不具合を、UXsim本体の通過不具合と混ぜて読まない。

## 2. 既存記述との関係

2026-10-10節「TVT-MP意思決定診断scriptの最新baseline契約整合・詳細監査結果」は、当時の小規模診断スクリプト `diagnose_tvt_mp_small_scale_initial_decision_trace.py` の記録である。そこでの `candidate_baseline_local_rank` は、そのスクリプト当時のlocal baseline順位の名前である。本節の4順位は、上記の two-cross 診断スクリプトと production の順位objectを読む現在の契約である。古い節の本文は削除していない。

2026-10-14節「単独十字路12台trialの実行・候補21件・時系列監査」の「assigned rankとactual Node passage rankの不一致 0件」と「順位の一致」は、その12台trialの観察事実である。一致必須の契約として読まない。最新結論は本節である。

## 3. 参加属性とtrade scope外の順位確定

`nonparticipating` は、時間価値取引への非参加車両という参加属性である。

trade scope外Visitの確定を「nonparticipatingとして順位確定」と書かない。必要な表現は次のどちらかである。

- TVTの非当事者として順位確定
- trade scope外のVisitとしてBaseline順位で確定

参加属性がnonparticipatingである先頭連続Visitを、driverがCandidate形成前に確定する処理は別である。それは参加属性の話であり、trade scope外Visitの言い換えではない。

## 4. 正式な4順位

「C順位」だけで比較しない。C順位（ローカル）とC順位（Node連続・通過試行優先順位）を分ける。C順位（Node連続）はCandidate予測通過順位ではない。Candidate PはCandidate局所仮想計算による予測通過時刻である。Actual Pは実Worldで物理通過した時点の `node.W.T` である。

### 4.1 B順位（ローカル）

- field: `baseline_local_rank`
- 保存済み `candidate_visits` の順番を再ソートせず、1始まりで数える
- 取引前のCandidate Visit集合内順位

### 4.2 C順位（ローカル）

- field: `post_trade_local_rank`
- 取得元: `OrderControlTvtMpGeneralTradeRankResult.assigned_rank(visit_key)`
- B順位と同じ母集団の取引後順位
- `rank_change = baseline_local_rank - post_trade_local_rank`

### 4.3 C順位（Node連続・通過試行優先順位）

- field: `OrderControlTvtNodeRankState.assigned_rank`
- 成立記録上の対応値: `ledger_assigned_rank`
- Node全体で1から続く確定順位
- 実Worldで通過を試す優先順位
- 通過予定時刻順ではない
- 通常物理制約によるtemporary skipにより、後順位Visitが先に実通過し得る

### 4.4 Actual順位（Node連続）

- field: `actual_node_passage_rank`
- 実WorldにおけるNode実通過順
- `new_rank = len(existing_records) + 1`

### 4.5 比較契約

- B順位とC順位（ローカル）は同一母集団・同一尺度で比較できる。
- C順位（Node連続）とActual順位は意味が異なり、一致は必須ではない。
- `binding_rank` は完全拘束順位列上の補助位置であり、4順位の代用ではない。
- 診断では `binding_sequence_auxiliary_rank` としてのみ残す。

## 5. k_confirmed_before

Node連続順位は次で作る。

`ledger_assigned_rank = k_confirmed_before + final_rank_visit.final_local_rank`

`k_confirmed_before = rank_state.k_confirmed()`

この値には次が含まれる。

- 過去までの確定Visit
- 今回先行確定した到着済みVisit
- 今回先行確定したleading nonparticipating Visit

最後の1項は、参加属性がnonparticipatingであるVisitの先行確定である。trade scope外Visitをnonparticipatingと呼ぶ意味ではない。

driverは同じ `rank_states` を、次の順で使う。

1. 到着済みVisit確定
2. leading nonparticipating確定
3. Candidate形成・評価
4. final rank作成
5. atomic apply

したがって、今回先行確定したVisitも、後続CandidateのNode連続順位へ反映される。

## 6. 診断スクリプトの順位表示修正

対象は `research_scripts/diagnose_tvt_mp_two_cross_intersections_post_fix_multiple_buyer_transactions.py` だけである。productionの順位計算は、この表示修正では変更していない。

parties CSVに横並びで出す正式順位は次の4つである。

- `baseline_local_rank`
- `post_trade_local_rank`
- `assigned_rank`
- `actual_node_passage_rank`

B-C差分列は追加していない。C-Actual差分列も追加していない。

summary:

- `baseline_order_visit_keys` は `baseline_local_rank` 昇順
- `candidate_order_visit_keys` は `post_trade_local_rank` 昇順

east T=35全候補監査:

- baselineは同じcandidate Visit集合の `baseline_local_rank`
- candidateは `post_trade_local_rank`
- `binding_rank` は使わない

この修正後の確認結果:

- `python -m py_compile` 成功
- `--static-validate-only` 成功
- 出力に `Static contract validation passed.`

構文検査と静的契約検証の段階では、長時間simulationを実行していない。その後、修正済み診断スクリプトで630 timestep simulationを複数回実行した。4順位の出力、Node連続順位不一致、実World到着時刻、T=324〜334のphysical trace、passed VisitKey修正後の出力を確認した。

## 7. T=316のNode連続順位不一致

対象:

- decision T=316
- Node = `west_intersection`
- mismatch Visit = `veh_wn_116:1`

これはC順位（Node連続・通過試行優先順位）とActual順位（Node連続）の順位不一致である。予測通過時刻と実通過時刻の不一致ではない。

### 7.1 主要データ

`veh_ws_83:1`

- buyer
- C連続198、Actual198
- Baseline A=326、Actual arrival=325
- Baseline P=328、Candidate P=326、Actual P=326

`veh_ws_84:1`

- buyer
- C連続199、Actual199
- Baseline A=328、Actual arrival=326
- Baseline P=332、Candidate P=327、Actual P=327

`veh_wn_116:1`

- seller
- B local=1、C local=4
- C連続200、Actual201
- Baseline A=322、Actual arrival=322
- Baseline P=330、Candidate P=331、Actual P=331

`veh_ws_85:1`

- T=316のtrade scope外
- TVTの非当事者
- C連続201、Actual200
- Baseline A=332、Actual arrival=328
- T=316の正式Candidate Pなし
- Actual P=329

`veh_wn_117:1`

- C連続202、Actual202
- Baseline A=330、Actual arrival=331、Actual P=332

`veh_ws_86:1`

- C連続203、Actual203
- Baseline A=336、Actual arrival=329、Actual P=334

Baseline Aは同一decisionのcollector snapshotである。Actual arrivalは実Worldの到着登録である。両者を同じ値として読まない。

### 7.2 trade scope外だった理由

`veh_ws_85:1` がT=316のtrade scope外だった理由は次である。

- right holder / seller `veh_wn_116:1` のBaseline P=330
- 境界はP-1=329
- `veh_ws_85:1` のBaseline A=332
- 332 > 329

`veh_ws_85:1` はT=316ではtrade scope外のTVT非当事者だった。最終的にC順位（Node連続）201を付与されたが、その順位を確定した正確なdecision Tとfinalization sourceは追加追跡していないため、T=316にBaseline順位として確定したとは断定しない。nonparticipatingとして順位確定した、とは記録しない。

### 7.3 後続車両が早着した原因

- `veh_ws_83:1` はBaseline P=328からCandidate P=326、Actual P=326へ2 timestep前進した
- `veh_ws_84:1` はBaseline P=332からCandidate P=327、Actual P=327へ5 timestep前進した
- 前方車両が早く通過したため、後続 `veh_ws_85:1` はBaseline A=332より4 timestep早いT=328に実到着した
- `veh_ws_86:1` もBaseline A=336より7 timestep早いT=329に実到着した

### 7.4 物理処理

- T=324: `veh_ws_81:1` 通過後、`veh_wn_116:1` でclearance停止
- T=325: `veh_ws_82:1` 通過後、同様
- T=326: `veh_ws_83:1` 通過後、同様
- T=327: `veh_ws_84:1` 通過後、同様
- T=328: 前timestepのwest_south通過によりclearance停止
- T=329:
  - `veh_wn_116:1` は到着済み、物理先頭、clearance充足
  - inlink流出、Node流量、outlink流入容量は充足
  - east側outlink入口空間不足でtemporary skip
  - 後順位 `veh_ws_85:1` はwest_outer側へ通過可能
  - `veh_ws_85:1` がT=329通過
- T=330: T=329のwest_south通過によるclearance停止
- T=331: `veh_wn_116:1` 通過

### 7.5 結論

- Node連続順位200と201だけがActualでは入れ替わった。
- production本体の実装エラーではない。
- 直接原因はT=329のeast側outlink入口空間不足である。
- C順位（Node連続）は通過試行優先順位であり、Actual順位との不一致は許容される。
- 取引当事者 `veh_wn_116:1` はCandidate P=Actual P=331であり、経済条件予測への実害はない。
- `veh_ws_85:1` は取引当事者ではなく、本人の経済条件用Candidate Pはない。

## 8. 診断スクリプト固有の修正

ここはproduction本体の問題と分ける。

### 8.1 Baseline AとActual arrivalの混同

初期表示はBaseline AをActual到着のように扱い、不可能な時系列を表示した。

修正後は別field、別取得元である。

- Baseline A: 同一decisionのcollector snapshot
- Actual arrival: 実World到着登録後の軽量観測
- Actual P: Actual passage history

T=316のBaseline AをActual arrivalとして扱わない。

### 8.2 trade scope外VisitのBaseline A欠落

trade scope外でも、同一decisionのcollectorに正式なBaseline Aがあり得る。

取得元は、`mismatch_decision_timestep` とNodeに対応するcollectorである。T=316固定ではない。

Candidate Pは、正式recordがなければ補完しない。`veh_ws_85:1` にT=316の正式Candidate Pがある、とは書かない。

### 8.3 passed VisitKeyの誤記録

production通過後の `current_visit` を読むと次Visitになる。このため `veh_wn_116:1` を `veh_wn_116:2` と誤記録した。

修正後は、通過呼出し前のVisitKeyを保存し、正常終了後だけpassedを記録する。例外時はpassedを記録しない。元関数は1回だけ呼び、return valueは変えない。

### 8.4 標準出力の未修正事項

`first blocking reason at or before swapped passage` は、最初の阻害理由であり、直接原因ではない。

T=316では表示上clearanceが選ばれる。順位入れ替わりの直接原因は、T=329のoutlink入口空間不足である。

これは診断表示上の低優先度事項であり、UXsim本体の問題ではない。本節の時点では未修正である。

## 9. 全158取引のCandidate P対Actual P

母数は `tvt_mp_visits.csv` の集計である。

- transaction_count = 158
- visit_row_count = 458
- Candidate PとActual Pの双方を観測できた当事者 = 449
- Actual P未観測 = 9
- 観測済み449件の全件で Candidate P = Actual P
- buyer観測206件すべて一致
- seller観測243件すべて一致
- 全458件中455件で Baseline P ≠ Candidate P
- 全458件中3件で Baseline P = Candidate P

455/458は、449件の内訳ではない。449件中455件とは書かない。

206と243は、双方観測449件のrole内訳である。206 + 243 = 449。未観測9件は、この206と243には入らない。458 = 449 + 9。

Actual未観測9件:

- 評価終了付近
- Candidate P = 600〜615
- Actual status = `actual_passage_unobserved_at_evaluation_end`
- Actual P = None
- 実Worldを評価終了後へ進めない設計と整合する

Baseline P − Candidate P の分布は、全458件に対する件数である。正値は前進、負値は後退である。正値は Baseline P より Candidate P が早い。負値は Baseline P より Candidate P が遅い。

- -6: 9
- -4: 36
- -3: 2
- -2: 38
- -1: 159
- 0: 3
- 1: 8
- 2: 54
- 3: 68
- 4: 45
- 5: 7
- 7: 29

この分布の合計は458である。0が3件なので、不一致は455件である。

追加の幅:

- buyer最大前進 = 7 timestep
- seller最大後退 = 6 timestep
- Candidate P − decision T は 7〜20 timestep

## 10. 静的反証監査

Copilotの原典確認と、Cursor Grok 4.6による独立した読み取り専用監査を実施した。監査は、一致が正常であると仮定せず、情報漏洩、循環参照、共有状態、Candidate Pの実Worldへの間接適用、出力の誤対応を探した。

最終分類はCである。

Cの意味:

- 全件一致を不正に生む具体的な実装不備は、静的監査で確認されなかった。
- Candidate PとActual Pは独立生成と判断される。
- ただし449件全一致が交通条件から自然であることは、静的解析だけでは未確定である。
- 動的反証診断が必要である。

「動的反証診断が必要である」は、2026-10-19の静的監査時点の判断である。当時は動的反証診断待ちだった。2026-10-20に代表2件の動的反証診断を完了した。最新正本は本節末尾の2026-10-20追記である。静的監査の分類Cは維持する。449件すべてを動的traceしたわけではない。

分類AでもBでもDでもない。Aは、一致を不正に生む具体経路が確認された場合である。Bは、直接経路は未確定だが共有状態・循環・誤対応の具体的危険がある場合である。Dは、独立生成に加え、全件一致が設計と交通条件から説明でき、動的診断が追加保証にとどまる場合である。今回はDにしない。outlink終端境界が実World下流の完全再現ではないため、全件一致は自明ではない。

### 10.1 反証済み

次の経路は、production原典上は確認されなかった。

- Candidate PからActual Pへの直接コピー
- Actual PのCandidate Pによるfallback
- CSV列の取り違え
- Actual未観測へのCandidate P補完
- Candidate Pによる実World通過時刻の強制
- Candidate局所Worldの位置・容量・outlink状態の実Worldへの書戻し
- Candidate計算による実World未来状態の再参照
- 主要Node、Link、Vehicle、`route_next_link` の共有
- Vehicle名だけによるCandidateとActualの誤結合

### 10.2 生成経路

Candidate P:

- decision時点の `World.copy` は `pickle.loads(pickle.dumps(W))` である（`uxsim/uxsim.py` の `World.copy`）。
- 候補状態の構築は `build_tvt_mp_candidate_local_state` である。
- 仮想時刻は baseline T + offset であり、コピーの `local_world.T` と一致しないと停止する。
- binding transferがコピー上で通過させた仮想時刻を、`candidate_passage_timestep` としてtraffic observationとpassage recordへ書く。
- 同じVisitへCandidate Pを再代入すると停止する。

Actual P:

- 実Worldの time_value 通過は `transfer_tvt_mp_passage_attempts` から `_try_confirmed_candidates` へ進む。
- 通過すると決めた後にだけ、`actual_passage_timestep=node.W.T` でhistoryとobservationをprepareする。
- history側は、渡された時刻が `node.W.T` と違うと拒否する。
- `_transfer_one_vehicle_between_links` が正常に戻った後だけcommitする。
- 未通過ならprepareされない。Actual Pは保存されない。
- 評価終了時の未観測recordは `actual_passage_timestep=None` のままである。WaitEntry上のCandidate Pは予測値として残る。fallbackではない。

CSV:

- Visit行の `candidate_passage_timestep` と `actual_passage_timestep` は別fieldである。
- `candidate_minus_actual` は、WaitEntryに保存済みのCandidate Pと、今回の `node.W.T` の差である。同じ一時変数を両方の値として使っていない。
- 結合キーは `(node_name, visit_key)` と、transactionの `(tvt_decision_timestep, node_name, buyers_sorted)` である。同一VisitKeyが複数TradeWaitに属すると停止する。

実Worldへatomic applyが渡すものは、台帳上のassigned rank、formal route名、payment、compensation、establishment log、WaitEntryである。establishment logとWaitEntryにCandidate Pが入るのは記録である。Vehicle位置、速度、capacity、clearance、`incoming_vehicles`、outlink列、通過時刻は戻さない。formal route名は、`vehicle.route_next_link` への代入ではない。実Worldの通過は `vehicle.route_next_link` を使う。

assigned rankは通過試行優先順位である。通過予定時刻ではない。Candidate Pを実Worldの通過条件と比較していない。`order_control_tvt_mp_physical_transfer.py` は `candidate_passage` を参照しない。

Candidate側の通過走査はbinding順である。実Worldの通過走査は、その後の台帳に入ったassigned rank順である。予測に使った順と実現時の試行順は同じ関数ではない。したがって、同じ時刻変数を両方へ書いて一致させている構造ではない。

### 10.3 限定的な残存事項

- rank ledgerとActual passage registryは、pickleで通常は別objectになる。ただし、Node、Link、Vehicle、`route_next_link` ほど明示的なidentity検査はない。構築直後の検査が拒否するのは、対象Node、inlink、outlink、車両、leader、follower、`route_next_link` が実Worldの同一objectである場合である。
- Candidate側outlink終端近似と実World下流交通の差が、今回のoutlink入口空間へ影響しなかった理由は、静的には未確認である。

候補計算後のコードが、実World objectを交通状態の読込み先として保持している経路は、この監査では見つかっていない。保持されるのは時刻の整数と、構築時の名前・ID対応である。候補ファイルから `exec_simulation` や driver の再入は見つかっていない。

## 11. 全件一致が自明でない理由

Candidate側のoutlink終端境界は、実World下流交通の完全再現ではない。downstream spillbackがあるtrialでは、この差が予測通過時刻を動かし得る。

boundary mode:

- `OBSERVED_WAIT_WITH_OUTFLOW`
  - baseline平均流出率をflow allowanceへ加算する
- `OBSERVED_WAIT_WITHOUT_OUTFLOW`
  - baselineで待ちがあり、流出がゼロである
  - Candidate側でも除去しない
- `NO_OBSERVED_WAIT_CONSTRAINED_SINK`
  - baselineで待ちがない
  - 容量が許せばsinkとして除去する

Candidate仮想timestepの順:

1. capacity refill
2. binding transfer
3. unbound FCFS
4. Candidate P記録
5. local Vehicle advance
6. outlink boundary処理
7. 次のtimestep

終端近似の差は、主に次timestep以降のoutlink入口空間へ影響する。

今回の条件:

- リンク長 200 m
- 自由流速度 約16.67 m/s（`60000 / 3600`）
- `DELTAT = reaction_time * deltan = 1` 秒
- 自由流リンク通過 約12 timestep
- 予測距離 7〜20 timestep

下流境界の差が入口空間へ波及し得る時間幅を含む。449件のCandidate P Actual P全件一致は不可能ではない。自明でもない。

「同じロジックだから一致した」では説明しない。binding transferは、実Worldの `transfer_tvt_mp_passage_attempts` を呼ばない。同順の条件を、コピー上で別実装している。初期状態がdecision時点のpickleと揃い、当該Visitの通過を止めていた条件が両方で同じ時刻に外れたとき、時刻は一致し得る。入口空間が束縛条件だった場合は、終端近似が時刻を分け得る。後続decisionがassigned rankを変えても、そのVisitがまだ物理先頭でない、またはclearance待ちなら、通過時刻は変わらず順位だけ変わり得る。T=316の200と201の入れ替わりは、その例である。当事者 `veh_wn_116:1` の予測通過時刻と実通過時刻はどちらも331である。

## 12. 未完了の動的反証診断

本12節の見出しと本文は、2026-10-19時点の計画である。当時は動的反証診断待ちであり、診断コードもsimulationも開始していなかった。この「未完了」は歴史的記録として残す。2026-10-20に代表2件の動的反証診断は完了した。最新正本は本節末尾の2026-10-20追記である。

最初は次の2件だけを対象とする。全449件へ先に広げない。

最大前進buyer:

- T=60
- `east_intersection`
- `veh_ee_10:1`
- Baseline P=80
- Candidate P=73
- Actual P=73
- 7 timestep前進

最大後退seller:

- T=135
- `east_intersection`
- `veh_ee_19:1`
- Baseline P=149
- Candidate P=155
- Actual P=155
- 6 timestep後退

Candidate局所Worldと実Worldで、各timestepの次を比較する。

- 到着
- inlink物理先頭
- clearance
- inlink流出容量
- Node流量容量
- outlink流入容量
- outlink入口空間
- temporary skip
- clearance停止
- passage
- outlink内車両数
- Candidate boundary mode
- Candidate終端除去Vehicle
- 実World下流流出

分類:

1. 強い独立一致
   - 通過時刻だけでなく、停止理由と入口空間推移も一致する
2. 時刻だけ一致
   - 時刻は一致するが、途中状態が異なる
3. 実装不整合疑い
   - 同じ状態で異なる判定、説明不能な共有状態、予測値の不正流入がある

2件とも強い独立一致なら、全449件へ拡張しない。それ以外なら、spillbackが強いケースを追加する。

実装方針:

- 既存CSVだけでは不足する
- 読み取り専用hookによる再simulationが必要である
- productionコードは変更しない
- 元関数を各1回だけ呼ぶ
- return valueや交通状態を変更しない
- 乱数消費と `World.copy` を追加しない

この動的反証診断は未完了である。本節の作成時点では、診断コードもsimulationも開始していない。

上の2文は2026-10-19作成時点の記録である。動的反証診断待ちという状態は当時の未完了事項である。2026-10-20追記が最新正本である。

## 13. 追加追跡を中止した事項

`veh_ws_85:1` について、次の追跡は中止した。

- 順位201を確定した正確なdecision T
- finalization source
- T=316 Candidate局所World内のunbound FCFS参考通過時刻

中止理由:

- transaction_count = 0
- buyer_count = 0
- seller_count = 0
- nonparticipating_count = 0
- trade scope observation = 0
- TVTの非当事者である
- 本人の経済条件算定対象ではない
- `veh_wn_116:1` は Candidate P = Actual P = 331
- 追加診断の研究価値が小さい

`nonparticipating_count = 0` は、このVisitを参加属性nonparticipatingとして扱った件数が0という意味で記録する。trade scope外であることをnonparticipating確定とは呼ばない。

## 14. 再開手順

本14節の手順は、2026-10-19時点の動的反証診断待ちに対する再開手順である。歴史的記録として残す。動的反証診断は2026-10-20に完了した。最新の未完了作業と再開手順は、本節末尾の2026-10-20追記を読む。

1. 本節を読む。
2. `ORDER_EXCHANGE_PROGRESS_3.md` の最新節を確認する。進捗第3巻は、本節を書いた時点では未更新である。
3. T=60 buyer `veh_ee_10:1` と T=135 seller `veh_ee_19:1` だけを対象に、動的反証診断を設計する。
4. Candidate側・Actual側hookの対象関数と時刻範囲を原典確認する。
5. static contractを先に設計する。
6. productionコードを変更しない。
7. CursorにGit操作をさせない。
8. Terminalで差分、`py_compile`、static validationを独立確認する。
9. 既存出力directoryを削除せず退避する。
10. 630 timestep simulationを実行する。
11. Candidate側とActual側を横並びにして、強い独立一致、時刻だけ一致、実装不整合疑いの3分類をする。
12. 結果を本詳細設計メモと `ORDER_EXCHANGE_PROGRESS_3.md` へ反映する。

標準出力の `first blocking reason at or before swapped passage` は、再開時の必須修正ではない。診断表示の低優先度事項として残っている。

## 15. 動的反証診断完了、Candidate P対Actual Pの強い物理的一致、およびnonparticipating約20％混入trialへの移行（2026-10-20）

本15節は、2026-10-19節の動的反証診断待ちを完了した記録である。2026-10-19節本文の「未完了」「動的反証診断は未実施」は当時の記録として残す。Candidate P Actual P 全件一致に関する最新正本は本15節である。次のtrialは、全参加条件のまま複雑なnetworkへ進むことではなく、同一networkへのnonparticipating 20％前後の非参加車両混入である。再開手順は本15節末尾である。

検索時は、次の語で本文を探す。Candidate P Actual P 全件一致。strong_physical_match。強い物理的一致。動的反証診断。情報漏洩。通過時刻の強制。未到着。clearance。outlink入口空間。走査手続。物理状態。nonparticipating 20％。非参加車両混入。全参加条件。次のtrial。未完了。再開手順。

### 15.1 診断対象

新規診断スクリプト:

- `research_scripts/diagnose_tvt_mp_candidate_actual_physical_reason_comparison.py`

対象trial:

- `tvt_mp_two_cross_intersections_downstream_spillback_extended_south_pulse_seed_1_initial`

対象は次の2件だけである。全458当事者中の最大前進buyerと最大後退sellerとして選んだ。全449観測件へ動的traceを広げていない。

最大前進buyer:

- `case_id=buyer_t60_veh_ee_10_1`
- decision T=60
- Node=`east_intersection`
- VisitKey=`veh_ee_10:1`
- role=buyer
- Baseline P=80
- Candidate P=73
- Actual P=73
- 7 timestep前進
- 比較時刻=T=60〜73

最大後退seller:

- `case_id=seller_t135_veh_ee_19_1`
- decision T=135
- Node=`east_intersection`
- VisitKey=`veh_ee_19:1`
- role=seller
- Baseline P=149
- Candidate P=155
- Actual P=155
- 6 timestep後退
- 比較時刻=T=135〜155

### 15.2 診断目的

静的監査までに確認できていたのは次である。

- Candidate PとActual Pは別経路で生成される
- Candidate PからActual Pへの直接コピーはない
- Candidate Pを実Worldの通過時刻として強制する処理はない
- 情報漏洩として、Candidate PをActual Pへ直接流す経路は見つかっていない
- Actual Pは実World物理通過時の `node.W.T`
- 観測可能な449件でCandidate P=Actual P

静的監査だけでは、次の3つを区別できなかった。

1. Candidate局所Worldと実Worldが同じ物理状態から同じ通過時刻へ到達した
2. 途中の物理状態は異なるが、偶然同じ通過時刻になった
3. 未発見の共有状態や間接的強制がある

今回の動的反証診断では、Candidate局所Worldと実Worldについて、各時刻の物理状態と停止・通過理由を別々に観測し、同じ通過時刻が同じ物理過程から生じたかを確認した。

### 15.3 診断スクリプトの安全契約

- UXsim production本体は変更していない
- trialは変更していない
- 既存診断スクリプトは変更していない
- 新規の読み取り専用診断スクリプト1本だけを作成した
- wrapperは元production関数を各呼出しにつき1回だけ実行する
- return valueは変更しない
- capacity、clearance履歴、Vehicle位置、incoming、outlink車列を変更しない
- Actual passage historyと順位台帳を変更しない
- 追加の `World.copy` なし
- 追加の乱数消費なし
- passageは元関数正常終了後だけ、通過前に保存したVisitKeyへ記録する
- hookは例外時を含めて `finally` で復元する
- baseline forkをActual観測へ混入させない
- Candidate側official reasonは凍結済みbinding resultから取得する
- Actual側official reasonはproduction関数の正式返値から取得する

`py_compile` と `--static-validate-only` はいずれも成功した。630 timestep simulationも正常終了した。

### 15.4 診断設計の修正履歴

診断の結論だけでなく、比較契約を誤ると誤判定するため、修正経緯を原因付きで残す。比較契約の誤りは診断設計の誤りである。UXsim本体の不具合ではない。

#### 15.4.1 初期診断

初期診断では、通過時刻と一部の正式理由を比較した。

結果:

- buyerはT=72でCandidate側 `not_arrived_at_target_node`、Actual側 `not_scanned`
- sellerはT=142〜152でCandidate側 `not_scanned`、Actual側 `not_observable`
- 両ケースとも暫定的に「時刻だけ一致」

これは実際の物理状態差を確定した結果ではない。Actual側の走査到達状態の記録不足を含んでいた。

#### 15.4.2 走査到達状態追加後の問題

次に、confirmed candidatesへの所属、走査位置、先行Visitのclearance stopを記録した。未到着期間に多数の理由差が現れた。

原因:

Candidate側:

- 将来到着するVisitもbinding sequenceに含まれる
- 先行Visitのclearance stopで対象Visitまで走査が到達しない場合がある

実World側:

- 未到着Visitはconfirmed candidatesに含まれない場合がある

これはUXsim本体の目的に応じた正常な走査手続の違いである。

- Candidate局所計算は将来交通を予測する
- 実Worldは現時点の到着済みVehicleを通過候補として扱う

走査手続の違いを物理状態の不一致として数えた比較契約が誤りだった。productionの通過判定そのものが壊れていたわけではない。

#### 15.4.3 最終的な段階別物理比較

最終版では、物理状態と走査手続を分離した。

物理状態はproductionの判定順に比較する。

1. 到着
2. inlink物理先頭
3. clearance
4. inlink流出容量
5. Node流量容量
6. outlink流入容量
7. outlink入口空間
8. passage

後段の項目は、前段が両側で充足した場合だけ比較する。

例:

- 両側が未到着なら、到着状態だけを比較する
- 未到着時にclearance、容量、入口空間、車列を比較しない
- 両側が物理先頭でなければ、clearance以降を比較しない
- clearance未充足なら容量以降を比較しない

この修正により、走査方法の違いを物理状態差として誤計上しない。

次を別fieldとして保持した。

- physical state
- official reason
- scan reach status

Candidate側とActual側でscan reach statusが異なっても、段階別physical stateが一致すれば物理的不一致にはしない。

### 15.5 buyerの最終結果

`buyer_t60_veh_ee_10_1`

- Candidate P=73
- Actual P=73
- 全時刻数=14
- 到着前時刻数=13
- 物理状態比較可能時刻数=14
- physical state mismatch数=0
- scan procedure mismatch数=13
- exact official reason mismatch数=12
- physical official reason mismatch数=0
- passage flag mismatch数=0
- 最終分類=`strong_physical_match`

時系列の要点:

- T=60〜72:
  - Candidate局所Worldと実Worldの両方で対象Visitは未到着
  - 走査手続は異なる時刻がある
  - ただし段階別物理状態は一致
- T=72:
  - Candidate側 `not_arrived_at_target_node`
  - Actual側 `not_arrived_at_target_node`
  - `physical_state_match=True`
  - `official_reason_semantic_status=exact_match`
- T=73:
  - 両側とも到着済み
  - 両側とも通過条件充足
  - 両側とも `passed`
  - `physical_state_match=True`
  - `official_reason_semantic_status=exact_match`

Candidate P=Actual P=73は、単なるCSV値の一致ではない。両Worldで未到着状態から同じ時刻に通過可能状態へ移行した結果である。

### 15.6 sellerの最終結果

`seller_t135_veh_ee_19_1`

- Candidate P=155
- Actual P=155
- 全時刻数=21
- 到着前時刻数=18
- 物理状態比較可能時刻数=21
- physical state mismatch数=0
- scan procedure mismatch数=7
- exact official reason mismatch数=7
- physical official reason mismatch数=0
- passage flag mismatch数=0
- 最終分類=`strong_physical_match`

時系列の要点:

- T=135〜152:
  - Candidate局所Worldと実Worldの両方で対象Visitは未到着
  - 一部時刻で走査手続は異なる
  - 段階別物理状態は一致
- T=153:
  - 両側とも到着済み
  - 両側ともinlink物理先頭
  - 両側とも `clearance_not_satisfied`
  - `physical_state_match=True`
  - `official_reason_semantic_status=exact_match`
- T=154:
  - T=153と同様に、両側ともclearance未充足
- T=155:
  - 両側ともclearanceと通常物理制約を充足
  - 両側とも `passed`
  - `physical_state_match=True`
  - `official_reason_semantic_status=exact_match`

Candidate P=Actual P=155は、通過時刻だけの偶然一致ではない。T=153〜154に同じ理由で停止し、T=155に同じ物理条件で通過した。sellerの通過直前はclearance停止であり、outlink入口空間不足ではない。

### 15.7 最終分類の意味

`strong_physical_match` は強い物理的一致である。次を意味する。

- Candidate P=Actual P
- 全比較時刻で段階別physical stateが一致する
- passage flagが一致する
- 通過直前から通過までのphysical official reasonが一致する
- official reasonと保存済み状態に矛盾がない
- Candidate PのActual側への不正流入が確認されない

未到着期間のscan procedure差は、物理状態差ではないため、この分類を妨げない。通過時刻の一致だけで強い物理的一致とはしない。

outlink終端比較は、Candidate側がlocal Vehicle advance後、Actual側がVehicle advance前であり、同一処理時点ではない。

したがって:

- `comparison_phase=not_equivalent`
- 終端除去Vehicleの一致はstrong physical matchの必須条件にしない
- 参考情報としてのみ保存する

outlink終端近似が一般に完全であるとは書かない。

### 15.8 今回追加的に言えるようになったこと

静的監査後に言えたのは、Candidate PとActual Pが独立生成であり、不正な直接コピーと通過時刻の強制が見つからないことまでだった。

今回の動的反証診断により、次が追加的に確認された。

- 最大前進buyerと最大後退sellerの両方で、通過時刻だけでなく物理過程も一致した
- buyerは未到着から通過可能状態への移行が一致した
- sellerは通過直前のclearance停止2 timestepと、その後の通過が一致した
- 両ケースでphysical state mismatchは0件
- physical official reason mismatchも0件
- passage flag mismatchも0件
- Candidate PとActual Pの一致が、同じ物理状態から導かれたことを確認した

したがって、このtrialにおける449観測件のCandidate P=Actual P全件一致は、現時点では実装不備ではなく、Candidate局所計算が実Worldを適切に予測した結果と暫定評価する。

ただし、動的traceを確認したのは代表2件である。449件すべてについて同じ物理過程を個別確認したわけではない。全件を `strong_physical_match` と個別判定したわけでもない。

### 15.9 結論の適用範囲

正式な限定付き結論:

現在の2交差点downstream spillback extended south pulse trialの全参加条件では、観測可能な449当事者でCandidate PとActual Pが一致した。静的監査では両時刻を不正に一致させる具体的経路を確認できず、最大前進buyerと最大後退sellerの動的反証診断では、通過時刻だけでなく段階別物理状態と通過直前理由も一致した。したがって、本trialのCandidate P対Actual P全件一致は、Candidate局所計算が実Worldを適切に予測した結果と暫定評価する。

次は書かない。

- すべてのnetworkでCandidate PとActual Pが常に一致する
- 全449件で `strong_physical_match` を個別確認した
- outlink終端近似が一般に完全である
- より複雑なnetworkでも予測誤差が生じない
- nonparticipating混入後も同じ結果になる

### 15.10 全449件への拡張判断

今回の2ケースは次を代表する。

- 最大前進buyer
- 最大後退seller

両ケースで強い物理的一致（`strong_physical_match`）を確認したため、現trialの全449件へ詳細な動的traceを拡張しない。

理由:

- 既に全449観測件でCandidate P=Actual P
- 静的監査で直接コピー・情報漏洩・通過時刻の強制を確認できない
- 最大変化2ケースで物理過程まで一致
- 全件traceの追加研究価値が小さい
- 次の実験条件へ時間を配分する方が有益

### 15.11 次の実験段階

複雑なnetworkへ移行する前に、同じnetwork設定へnonparticipating車両を約20％混入させる。

目的:

- 全参加条件から参加構成を変更する
- nonparticipating Visitの手続的処理を確認する
- 非参加車両の存在がTVT成立、順位確定、Candidate P、Actual P、参加者の経済評価へ与える影響を確認する
- nonparticipatingへのpredicted/actual外部効果記録を確認する
- Candidate P−Actual Pの分布が全参加条件から変化するか確認する

現時点では、nonparticipating約20％混入trialは未設計・未実行である。これが次の未完了作業である。

約20％の具体的な割当方法、seed、対象Vehicle選択規則、参加属性固定方法、期待件数、static contractは次の作業で設計する。

複雑なnetwork trialは、その後の段階とする。

### 15.12 未完了事項

最優先:

- 同一networkへのnonparticipating約20％混入trialの設計

設計項目:

- nonparticipating割当seed
- 約20％の正確な定義
- Vehicle単位かVisit単位か
- 全対象Vehicleからの抽出か、VOT適格Vehicleからの抽出か
- 既存VOT生成との独立性
- 再現可能な選択規則
- buyer・seller・nonparticipatingの期待件数
- 取引数とCandidate P−Actual P分布の比較
- nonparticipating predicted/actual external effect
- baseline順位保護
- 実通過時の外部効果
- 評価終了時未観測の扱い
- static contract
- 出力directoryとreference trialの分離

低優先度:

- 既存診断標準出力 `first blocking reason at or before swapped passage` の表示改善
- UXsim production本体の問題ではない
- 次のnonparticipating trial開始前の必須作業ではない

### 15.13 再開手順

後日、次の順で再開する。

1. 本動的反証診断完了節（本15節）を読む
2. `ORDER_EXCHANGE_PROGRESS_3.md` の最新再開地点を読む
3. nonparticipating約20％混入trialの設計を開始する
4. 既存trialを直接変更するか、新規trialを作るかを原典確認する
5. 参加属性の現在の生成・保存経路を確認する
6. Vehicle単位の再現可能な抽出契約を設計する
7. 既存VOT RNGと独立したseedを使用するか決定する
8. static contractを先に設計する
9. productionコードは変更しない
10. 既存出力directoryを上書きしない
11. trial実行後、全参加referenceと主要指標を比較する
12. Candidate P−Actual Pに差が出た場合だけ、最大差ケースへ今回の動的診断を適用する

## 16. nonparticipating約20％混入trial、順位保護、difference=1境界候補反証、および同一inlink複数buyer比較（2026-10-20）

### 16.1 記録の位置づけ

本節は、同一networkへ **nonparticipating（非参加車両）** を約 **20％** 混入させたTVT-MP trialと、その成立取引・診断結果を記録する。作業の対象は次に限定する。

- 同一networkへのnonparticipating約20％混入trial（nonparticipating **110台** / 総数551台）
- Vehicle単位で固定したnonparticipating属性（simulation中に変更しない）
- 交通・OD・departure・true VOTを全参加referenceと揃えた比較trial
- 成立取引の集計と、全参加referenceとの主要指標比較
- nonparticipatingを含む取引、および **複数buyer**・ **複数seller** 取引の抽出（詳細診断対象 **63取引**、**233 party行**）
- trade scope内nonparticipatingの **Baseline順位** と取引後ローカル順位の **順位保護** 確認

検索用キーワード: nonparticipating、非参加車両、20％、110台、fixed seed、seed 3、Baseline順位、Candidate順位、順位保護、複数buyer、複数seller、trade scope、63取引、233 party行、payment recordなし、effective amount 0、未完了、分割記録。

本節全体（difference=1境界候補反証、同一inlink複数buyer比較、payment balance、人間レビュー等）は **分割記録** として段階的に追記する。今回の追記は前半（trial設計〜nonparticipating順位保護）に限定する。

### 16.2 trial設計

**基準trial（全参加reference）**

- スクリプト: `research_scripts/run_tvt_mp_two_cross_intersections_downstream_spillback_extended_south_pulse_trial.py`

**新規trial（nonparticipating約20％混入）**

- スクリプト: `research_scripts/run_tvt_mp_two_cross_intersections_downstream_spillback_extended_south_pulse_nonparticipating_20_trial.py`
- scenario名: `tvt_mp_two_cross_intersections_downstream_spillback_extended_south_pulse_nonparticipating_20_trial`
- 出力directory: `research_outputs/trial/tvt_mp_two_cross_intersections_downstream_spillback_extended_south_pulse_seed_1_nonparticipation_seed_3_initial/`

**構成方針**

- 基準trialを複製せず、import wrapper方式で構成した
- production変更なし、基準trialスクリプト変更なし

**Vehicle数と参加属性**

- Vehicle総数は551台
- participatingは441台
- nonparticipatingは110台
- nonparticipating率は110/551（約19.96％）
- 参加属性はVehicle単位で固定し、simulation中に参加属性を変更しない

**nonparticipating抽出（fixed seed）**

- `NONPARTICIPATION_SEED=3`
- `random.Random(3).sample` を用いて、551台から110台を重複なしで抽出する
- 抽出後はreference Vehicle順へ戻す

**交通・VOT・network（referenceと同一）**

- 交通、OD、departure、traffic group、planned movement、Vehicle順、true VOTは全参加referenceと同一
- nonparticipatingのみ `participating=False`（`participates_in_order_exchange=False`）
- nonparticipatingのdeclared VOTは `None`
- nonparticipatingにもtrue VOTは保持する
- participatingではdeclared VOT=true VOT
- traffic seed=0
- east destination seed=1
- west-north destination seed=2
- VOT seed=1
- networkは同一

**simulation・TVT設定**

- 実World評価期間はT=0〜599
- simulation内部TSIZEは630
- horizonは30
- TVT candidate上限は10
- clearanceは1

**nonparticipating Vehicle名一覧のstatic contract**

- 110台の完全一覧はメモ本文へ重複羅列しない
- 一覧の正本は新規trialスクリプト内の `NONPARTICIPATING_VEHICLE_NAMES`
- 一覧のSHA-256（母集団順のVehicle名を改行結合して計算）: `f91065b60888f0c2d9a8bf1a60efad5d40828546445bd0909dde25897c1ca111`
- hashは交通計算や抽出には使わない。一覧の不意な変更を検出するためのstatic contractである

### 16.3 trial全体結果

**nonparticipating約20％混入trial**

- 成立取引数=130取引
- 複数取引におけるbuyer数の延べ合計=150台
- seller数の延べ合計=193台
- trade scope内nonparticipating数の延べ合計=24台
- trade scope party合計=367
- Candidate PとActual Pの双方を観測できたparty=360
- Candidate P=Actual P=360
- Candidate P≠Actual P=0
- Actual P未観測=7
- spillback link最大Vehicle数=36
- entrance blocked timestep数=137

**全参加referenceとの主要指標比較**

| 指標 | 全参加reference | nonparticipating約20％ | 差 |
|------|-----------------|-------------------------|-----|
| 成立取引数 | 158 | 130 | −28 |
| trade scope party合計 | 458 | 367 | −91 |
| buyer数の延べ合計 | 209 | 150 | −59 |
| seller数の延べ合計 | 249 | 193 | −56 |
| trade scope内nonparticipating数の延べ合計 | 0 | 24 | +24 |
| Candidate PとActual Pの双方観測 | 449 | 360 | −89 |
| Actual P未観測 | 9 | 7 | −2 |
| spillback link最大Vehicle数 | 37 | 36 | −1 |
| entrance blocked timestep数 | 182 | 137 | −45 |

用語統一: 取引ごとのbuyer数、複数取引におけるbuyer数の延べ合計、seller数の延べ合計、trade scope内nonparticipating数の延べ合計。異なる取引間では同一Vehicleが再登場する可能性があるため、複数取引の合計には「延べ」を付ける。

### 16.4 詳細診断対象63取引の抽出

成立130取引から、次のいずれかを満たす取引を抽出した。

- trade scope内nonparticipating数が1以上
- 取引ごとのbuyer数が2以上
- 取引ごとのseller数が2以上

重複を除いた抽出結果:

- 63取引
- 233 party行
- buyer数の延べ合計83台
- seller数の延べ合計126台
- trade scope内nonparticipating数の延べ合計24台

**63取引の排他的な条件内訳**

- nonparticipatingだけ: 7取引
- 複数buyerだけ: 8取引
- 複数sellerだけ: 27取引
- nonparticipatingかつ複数buyer: 4取引
- nonparticipatingかつ複数seller: 10取引
- 複数buyerかつ複数seller: 7取引
- 3条件すべて: 0取引

合計確認: 7 + 8 + 27 + 4 + 10 + 7 = 63取引

**条件別の重複込み取引数**

- nonparticipatingを含む: 21取引
- buyerが2台以上: 19取引
- sellerが2台以上: 44取引

**buyer数と取引数の関係**

- buyerが1台の取引は44取引。この44取引のbuyer数は44台
- buyerが2台以上の取引は19取引。この19取引に含まれるbuyer数の延べ合計は83−44=39台
- 複数buyer取引における平均buyer数は39/19（約2.05台/取引）

### 16.5 nonparticipating 24件の順位保護

対象は、詳細診断63取引のtrade scopeに含まれるnonparticipating Visit 24件である。

**順位保護（同一trade scope母集団上のローカル順位同士）**

- 比較: `baseline_local_rank` と `post_trade_local_rank`
- 一致=24、不一致=0

次の値は順位保護判定へ代用していない: binding rank、assigned rank、actual node passage rank、passage timestep。

**参加属性とVOT**

- `participates_in_order_exchange=False`: 24
- `declared_vot_per_second=None`: 24
- `true_vot_per_second` は保持されている

**支払・補償（正式対象外と実効額の区別）**

nonparticipatingの `official_payment` と `official_compensation` が空欄なのは、金額が不明だからではない。`participates_in_order_exchange=False` であるため、payment transactionから正式に除外され、payment recordとcompensation recordが作られないためである。

| 区分 | production・research outputの生値 | 実際の金銭移転額 |
|------|-----------------------------------|------------------|
| 支払 | `official_payment=None` | `effective_payment_amount=0` |
| 補償 | `official_compensation=None` | `effective_compensation_amount=0` |

診断上の集計:

- payment record不存在、`absent_not_applicable`: 24
- compensation record不存在、`absent_not_applicable`: 24
- `effective_payment_amount=0`: 24
- `effective_compensation_amount=0`: 24
- unexpected payment record=0
- unexpected compensation record=0

None、空欄、数値0、正式な対象外を混同しない。

### 16.6 分割記録状態

**今回の記録で完了した範囲**

- trial設計
- trial全体結果
- 63取引の抽出関係
- nonparticipating 24件の順位保護
- nonparticipatingの支払・補償対象外契約

**同じ## 16へ後続作業で追記する予定の範囲**

- payment balanceの浮動小数点丸め差
- 取引別横並びレビュー
- T=367の同一inlink buyer 3台取引
- 全参加reference 5取引対nonparticipating条件1取引の比較
- difference=1境界候補反証
- 限定付き結論
- 最新再開地点

上記後続事項は、チャット上では調査済みであるが、本メモへの **分割記録は未完了** である。今回の追記時点では完了済みとして扱わない。

`ORDER_EXCHANGE_PROGRESS_3.md` への反映は、詳細設計第5巻の## 16が完成した後に別作業で行う。

### 16.7 payment balanceの浮動小数点丸め差

初回診断では、buyer支払合計とseller補償合計を浮動小数点の完全一致（`==`）で比較したため、実際には収支が成立している取引を **13取引** 不一致と誤判定した。

**確認された生の差**

- 非0の生差があった取引: 13取引
- 絶対差の範囲: 約6.94e-18から2.22e-16
- 最大絶対差: `2.220446049250313e-16`
- 特定の1取引だけの問題ではない

**原因**

- 複数の浮動小数点数を別々に加算したことによる丸め差
- productionの支払・補償計算の不整合ではない
- 診断スクリプト側の完全一致判定が不適切だった

**修正後の契約**

- `payment_balance_difference` には生の差をそのまま保存する（0へ丸めたり書き換えたりしない）
- `payment_balance_satisfied` は `math.isclose()` で判定する（`rel_tol=1e-12`、`abs_tol=1e-12`）
- `None`、`bool`、非数値、NaN、正負のinfinityは成立扱いにしない
- buyerのofficial paymentだけを支払合計へ入れる
- sellerのofficial compensationだけを補償合計へ入れる
- nonparticipatingのeffective amount 0を正式合計へ重複加算しない

**修正後の結果（詳細診断63取引）**

- payment balance satisfied: 63取引
- payment balance unsatisfied: 0取引
- 最大絶対差: `2.220446049250313e-16`（生値として残る）

初回出力は削除せず、次へ退避した。

`research_outputs/trial/tvt_mp_two_cross_intersections_downstream_spillback_extended_south_pulse_seed_1_nonparticipation_seed_3_selected_transaction_fundamentals_diagnostic_before_payment_tolerance_fix_20261020/`

### 16.8 取引別横並びreviewと人間による確認範囲

**review生成スクリプト**

- `research_scripts/summarize_tvt_mp_nonparticipating_20_selected_transaction_review.py`

**主要出力**

- `research_outputs/trial/tvt_mp_two_cross_intersections_downstream_spillback_extended_south_pulse_seed_1_nonparticipation_seed_3_selected_transaction_fundamentals_diagnostic/selected_transaction_fundamentals_review.csv`

**review CSVの構造**

- 1行は、1選択取引のtrade scope内1 Visit
- 233行、63取引
- 対象decision Tは15〜596
- 各行にdecision T、Node、candidate identityを明示
- 同一取引の全party行を連続配置
- 取引内はBaselineローカル順位順

**横並びにした主要情報**

- Baseline A、Actual A、Baseline P、Candidate P、Actual P
- Baselineローカル順位、Candidateローカル順位、Candidate Node連続順位、Actual Node連続順位
- role、inlink、true VOT、declared VOT
- 個人経済条件、buyer価値G_b、seller必要補償R_s
- official payment、official compensation、effective payment、effective compensation、satisfaction
- nonparticipatingの予測・実績時間影響、payment balance、限定整合検査

**限定自動検査結果**

- 233/233行pass、fail 0
- nonparticipating順位保護fail 0
- role別金銭契約fail 0
- payment balance fail 0
- 到着・通過・順位差分の算術不一致0
- 順位列整合fail 0

**限定の明記**

この自動検査は、明確な算術関係と既確定契約の確認である。全セルの経済的・交通工学的意味を網羅的に判断したものではない。

**人間がT順に横並び表を確認した範囲**

- 第1群: 第1〜第9取引
- 第2群: 第10〜第18取引
- 第3群: 第19〜第27取引
- 合計27取引、T=15〜253

この27取引で確認した範囲:

- Baseline AとActual Aについて、保存値・再計算上の明確な矛盾なし
- Candidate PとActual Pの明確な不一致なし
- Candidate Node連続順位とActual順位の明確な不一致なし
- buyer経済条件は全buyerで適合
- sellerへの必要補償は支給
- payment balance成立
- nonparticipating順位保護成立
- 明確な保存値・算術・role契約上の矛盾なし

残り36取引を無条件にすべて人間レビューする方針は採用しなかった。

### 16.9 同一inlink複数buyer・seller取引の全63取引横断抽出

T順レビュー後に、詳細診断63取引全体へ次の追加条件を適用した。

**追加確認条件**

- 同一取引・同一inlinkにbuyerが2台以上
- または、同一取引・同一inlinkにsellerが2台以上

この条件では、buyerとsellerが同じinlinkに1台ずついるだけの取引は対象にしない。

**集計結果**

- 63取引全体の該当: 1取引
- 第1〜第3群の27取引内の該当: 0取引
- 残り36取引内の該当: 1取引
- 同一inlink複数buyer取引: 1取引
- 同一inlink複数seller取引: 0取引

**唯一の該当取引**

- T=367、Node=west_intersection
- buyer 3台、seller 1台、nonparticipating 0台
- buyerのinlink: `west_south_to_west_intersection`
- buyer: `veh_ws_94:1`、`veh_ws_95:1`、`veh_ws_96:1`

この1取引を追加で人間が横並びレビューした。

**人間によるレビュー済み取引**

- T順の先行27取引
- 追加条件該当T=367の1取引
- 合計28取引

**残る35取引の位置づけ**

- 今回の追加確認条件には該当しない
- 現時点では追加の人間レビュー対象外
- 「人間レビュー未完了の35取引」と位置づけない
- 別の明確な疑問または追加条件が生じた場合に、review CSVから再抽出する

### 16.10 T=367の同一inlink buyer 3台取引と全参加referenceとの比較

#### 取引構成

- T=367、Node=west_intersection
- buyer 3台、seller 1台、nonparticipating 0台

**Baseline順**

1. `veh_wn_123:1`、seller
2. `veh_ws_94:1`、buyer
3. `veh_ws_95:1`、buyer
4. `veh_ws_96:1`、buyer

**Candidate順**

1. `veh_ws_94:1`、buyer
2. `veh_ws_95:1`、buyer
3. `veh_ws_96:1`、buyer
4. `veh_wn_123:1`、seller

buyer 3台は同じinlink `west_south_to_west_intersection`。同一inlink内の相対順は `veh_ws_94:1` → `veh_ws_95:1` → `veh_ws_96:1` で、BaselineとCandidateの両方で維持された。

#### 横並び結果（party別）

**`veh_ws_94:1`**

- role=buyer
- Baseline A=375、Actual A=375
- Baseline P=377、Candidate P=376、Actual P=376
- Baselineローカル順位=2、Candidateローカル順位=1
- Candidate Node連続順位=216、Actual Node通過順位=216
- 期待時間短縮=1、G_b=0.9883854144118044
- official payment=0、satisfaction=satisfied

**`veh_ws_95:1`**

- role=buyer
- Baseline A=377、Actual A=376
- Baseline P=379、Candidate P=377、Actual P=377
- Baselineローカル順位=3、Candidateローカル順位=2
- Candidate Node連続順位=217、Actual Node通過順位=217
- 期待時間短縮=2、G_b=0.5540288683520574
- official payment=0、satisfaction=satisfied

**`veh_ws_96:1`**

- role=buyer
- Baseline A=379、Actual A=377
- Baseline P=383、Candidate P=378、Actual P=378
- Baselineローカル順位=4、Candidateローカル順位=3
- Candidate Node連続順位=218、Actual Node通過順位=218
- 期待時間短縮=5、G_b=8.795254834296866
- official payment=0、satisfaction=satisfied

**`veh_wn_123:1`**

- role=seller、inlink=`west_north_to_west_intersection`
- Baseline A=373、Actual A=373
- Baselineローカル順位=1、Candidateローカル順位=4
- Baseline P=381、Candidate P=380、Actual P=380
- expected delay=0、R_s=0
- official compensation=0、satisfaction=satisfied

**重要な意味**

- sellerはローカル順位では1位から4位へ後退したが、Candidate PはBaseline Pより1 timestep早い
- 順位後退が時間的損失を必ず生むわけではない（expected delay=0、R_s=0）
- buyer 3台のofficial paymentも0、payment total=0、compensation total=0、payment balance成立

**本取引の確認結果**

- 同一inlink内のbuyer順序逆転なし
- buyer 3台はBaseline順位2・3・4からCandidate順位1・2・3へ移動
- Candidate P=Actual P、Candidate Node連続順位=Actual順位
- buyer全3台でpasses_positive_buyer_value_condition
- 全4行limited check pass
- 明確な保存値・算術・role契約上の矛盾なし

#### 全参加referenceとの比較

比較値の正本は `ORDER_EXCHANGE_TIME_VALUE_TRANSACTION_DESIGN_NOTES_4.md` の **## 15. 修正後の西側複数buyer成立取引5件** を参照する。旧実装の誤ったclearance処理下のT=310観察を比較値に使用しない。比較値の5取引は、詳細設計第4巻の修正後正本である。

**全参加reference**（西側交差点・同一inlink上の複数buyerを含む成立取引5取引）

- T=310: buyer 2、seller 1
- T=316: buyer 3、seller 1
- T=331: buyer 3、seller 1
- T=338: buyer 2、seller 1
- T=344: buyer 4、seller 1

全5取引で次を確認済みである: west_intersection、buyerは同一inlink上、Candidateでも同一inlink内相対順を維持、production FIFO inspection合格、診断側の再比較でもFIFO違反0。

**nonparticipating約20％混入trial**

- 同じ条件に該当する成立取引は1取引（T=367、buyer 3台、同一inlink内相対順維持）

**比較結果**

- 全参加reference: 5取引
- nonparticipating約20％混入: 1取引

今回の2 trial間では5取引から1取引へ減少したが、ゼロにはならなかった。

#### 比較の限定付き解釈

**当初の予想**

nonparticipating Vehicleが同一inlinkのparticipating prefixを途中で遮断するため、同一inlink複数buyer取引は発生しにくくなると予想した。

**今回の結果**

- 全参加reference=5取引、nonparticipating約20％混入=1取引
- 今回の比較では減少したが、T=367でbuyer 3台の取引が成立し、ゼロにはならなかった

**限定付き解釈**

- nonparticipatingは同一inlinkのparticipating prefixを途中で停止させるため、複数buyer候補を減らす方向へ作用し得る
- しかし、参加属性の変更により他の取引の成立・不成立、順位確定、実World交通状態も連鎖的に変化する
- 別の時点では、同一inlink上にparticipating Vehicleが連続して並び、複数buyerとして成立する条件が生じ得る
- 発生はnonparticipating率だけでは決まらない。到着時刻、inlink上の物理順、参加車両の連続配置、VOT、Baseline P、Candidate P、seller必要補償額、既往の順位確定、交通状態などの具体的な組合せに依存する
- 利用者の表現でいう「車両間の偶然の巡り合わせ」の影響を受ける。研究記録では「偶然」だけで終わらせず、上記の構成要因を併記する
- **各条件1 trial** のため、一般則や統計的傾向とはしない
- 「nonparticipatingを約20％にすると必ず5分の1になる」とは結論づけない
- 「nonparticipating率に対して単調に減少する」とも結論づけない
- 複数seedまたは複数nonparticipating率の感度分析なしに単調性を評価しない

#### 今回の分割追記状態

§16.6の記録時点に加え、今回までにメモ記録が完了した範囲:

- trial設計
- trial全体結果
- 63取引抽出
- nonparticipating順位保護
- payment balance
- 取引別review CSV
- 人間レビュー28取引
- 同一inlink追加条件抽出
- T=367横並びレビュー
- 全参加reference 5取引対1取引の比較
- 限定付き解釈

メモへの後続追記として残る範囲:

- difference=1境界候補反証
- 3 Visitから4候補の正確な構造
- difference=1の限定付き結論
- §16全体の最新再開地点
- 進捗メモへの短い要約

### 16.11 difference=1境界候補の疑問とproduction原典

検索用の問い（境界候補・不当除外の疑い）: 最後のbuyerの到着が権利保有車両の通過直前になる候補がないのではないか。権利保有車両のBaseline Pと最後のbuyerのBaseline Aの差が1（**difference=1**、**P−A=1**、**差1**）にならないのではないか。**difference=1**候補が実装で**不当除外**されているのではないか（**実装ミス**）。

#### 選択済み63取引でのdifference分布

選択済み63取引について、次を計算した。

difference = 権利保有車両のBaseline P − 選択候補の**最後のbuyer**のBaseline A

- difference=2: 47取引
- difference=4: 16取引
- difference=1: 0取引
- difference=3: 0取引

#### 成立130取引全体でのdifference分布

- difference=2: 103取引
- difference=4: 17取引
- difference=6: 10取引
- difference=1: 0取引

#### 疑問

正式仕様では、Baseline Aが権利保有車両のBaseline Pより1 timestep以上前であればcandidate Visitになり得る。すなわち、**difference=1**は許容されるはずなのに、選択された成立取引には1件も現れなかった。

#### 検討中に生じた誤説明と訂正

**誤説明**: Baseline Aが2 timestep刻みだからdifference=1が発生しない可能性がある。

**訂正**:

- 東側交差点のVehicle departureは各方向とも毎timestepである
- departure間隔だけではdifferenceが2・4に限定される理由を説明できない
- この仮説は撤回した

#### production原典: candidate Visit形成

条件（権利保有車両のBaseline Pを `p` とする）:

- `baseline_arrival_timestep <= p - 1`

実装:

```text
if baseline_arrival_timestep > p - 1:
    continue
```

したがって、**difference=1**のVisitは **candidate_visits** へ正式に入る。

#### buyer候補形成契約（prefix・同一inlink・nonparticipating）

- 権利保有車両とは**別inlink**がbuyer候補の対象
- 各inlinkの物理先頭から連続するparticipating Visitをprefixとして扱う
- **nonparticipating**が現れた位置で、そのinlinkのparticipating **prefix停止**
- 空prefixから最大prefixまでの各prefix長を候補化する
- 複数inlinkのprefixを組み合わせる
- **difference=1**そのものを理由にbuyer候補から排除する条件はない

#### candidate選択順

1. economically feasibleな候補だけを残す
2. surplus最大の候補を残す
3. 同率ならbuyer数最大
4. さらに同率なら固定局所乱数で選ぶ

### 16.12 difference=1全候補診断

**診断スクリプト**

- `research_scripts/diagnose_tvt_mp_nonparticipating_20_boundary_difference_one_candidates.py`

**出力directory**

- `research_outputs/trial/tvt_mp_two_cross_intersections_downstream_spillback_extended_south_pulse_seed_1_nonparticipation_seed_3_boundary_difference_one_diagnostic/`

**出力CSV**

- `difference_one_candidate_audit.csv`

**診断範囲**

- decision T=0〜599、全対象Node
- candidate Visitが存在したdecision=233
- 成立・不成立を問わず、生成されたconcrete buyer candidateを追跡
- candidate形成、FIFO、Candidate局所計算、経済評価、最終選択を対応付けた

**段階別結果（difference=1・境界候補）**

| 段階 | 件数 |
|------|------|
| candidate_visits内のdifference=1 Visit | 44 |
| concrete buyer候補へ入った一意なdifference=1 Visit | 3 |
| difference=1を含むconcrete candidate | 4 |
| FIFO通過 | 4 |
| Candidate局所計算resolved | 4 |
| economic resultあり | 4 |
| economically feasible | 0 |
| maximum surplus候補 | 0 |
| final selected | 0 |

**4候補共通の不成立理由**

- `total_buyer_value_below_required_compensation`
- すなわち全4候補で **G < R**（**economically infeasible**）

**44 Visitの内訳**

- 40 Visit: 権利保有車両と**same inlink**（**同一inlink**）に属したため、buyer候補の対象外
- 1 Visit: **nonparticipating**であり、その位置でparticipating prefixが停止
- 3 Visit: 正式にbuyer候補へ入った

保存済みparticipating prefixとconcrete buyer集合の不一致: 0。**不当なcandidate欠落**: 0。

**重要な因果関係**

difference=1 Visitが存在しなかったのではない。**candidate_visits内に44** Visit存在した。そのうち一意なdifference=1 buyer Visitは3であり、**4 concrete candidate**が生成された。4候補はFIFOと局所計算を通過して経済評価へ到達したが、申告VOTと予測時間短縮から得られるbuyer価値Gがseller必要補償Rを下回った（**G < R**）ため、経済条件不成立となった。結果だけでなく、この原因を本節の正式記録とする。

### 16.13 3つの一意なVisitから4候補になる構造

「一意なdifference=1 buyer Visitが3つなのに、difference=1を含む候補が4つある」という疑問（**3 Visitから4候補が生成される理由**）を、曖昧さなく記録する。

異なるdecisionに属する3 Visitが相互に組み合わされたのではない。「3つのVisitがすべて別decisionに存在した」「バラバラの3 Visitから4候補が作られた」とは記録しない。

#### T=12 east_intersection

**権利保有車両**

- `veh_es_1:1`、Baseline P=19

同じdecisionにdifference=1のbuyer Visitが2台存在した。

1. `veh_ee_1:1` — Baseline A=18、difference=1
2. `veh_en_1:1` — Baseline A=18、difference=1

この2台はそれぞれbuyer候補になり、複数inlinkの**buyer prefix**組合せにより次の3候補が生成された。

**候補1** — buyers=`veh_ee_1:1`

- G=1.0442185618892235、R=2.2003144786876243、surplus=−1.1560959167984008

**候補2** — buyers=`veh_en_1:1`

- G=2.136995013982228、R=3.2445330405768478、surplus=−1.1075380265946198

**候補3** — buyers=`veh_ee_1:1`|`veh_en_1:1`

- G=2.1127160688803377、R=4.400628957375249、surplus=−2.287912888494911

#### T=227 west_intersection

**権利保有車両**

- `veh_ws_51:1`、Baseline P=235

**difference=1のbuyer Visit**

- `veh_wn_83:1` — Baseline A=234、difference=1

**生成された候補4** — buyers=`veh_wn_83:1`

- G=0.3075075394111136、R=0.41327156443610596、surplus=−0.10576402502499238

#### 正確な関係の要約

- **一意なdifference=1 buyer Visitは3**
- T=12の同一decisionに2 Visit存在した
- T=12では単独2候補と2 Visitを含む複数buyer候補1つを生成し、T=12で合計3候補
- T=227で1 Visitから1候補
- 全体で **4候補**

### 16.14 限定付き結論と最新再開地点

#### difference=1の限定付き結論

今回のtrialでは、difference=1を**不当に排除する実装ミスは確認されなかった**。

**根拠**

- candidate Visit形成はdifference=1を許容する
- difference=1 Visitはcandidate_visits内に44 Visit存在した
- 3 Visitは正式なbuyer候補になった
- それらを含む4 concrete candidateが生成された
- 4候補すべてFIFOを通過した
- 4候補すべてCandidate局所計算resolvedだった
- 4候補すべて経済評価へ到達した
- 4候補すべて **G < R** だった
- 不成立理由は `total_buyer_value_below_required_compensation` だった
- economically feasible候補が0だったため、surplus最大比較へ残らなかった
- final selected候補は0だった

したがって、成立130取引の最終選択候補にdifference=1が存在しなかった直接原因は、difference=1のbuyer候補が経済条件を満たさなかったことである。

**限定**

- 今回のnetwork、需要、seed、nonparticipating抽出、VOT実現値に対する結論である
- 一般にdifference=1候補が常に経済条件不成立になるとは結論づけない
- 他network、他seed、他VOT分布、他需要ではdifference=1候補が選択される可能性がある
- 「difference=1は構造的に成立不可能」とは記録しない

#### §16全体の記録完了状態

§16へ記録済み:

- trial設計
- trial全体結果
- 63取引抽出
- nonparticipating 24件の順位保護
- payment balance
- review CSV
- 人間レビュー28取引
- 同一inlink追加条件
- T=367
- 全参加reference 5取引対1取引
- difference=1境界反証
- 3 Visitから4候補の構造
- 限定付き結論

この時点で、チャット上で完了した今回の技術調査は§16へ記録済みである。

既存§16.6および§16.10末尾にある「後続追記予定」は、当時の分割記録状態として削除しない。ただし本§16.14において、現在はdifference=1を含む技術記録まで完了したことを明記する（進捗メモ `ORDER_EXCHANGE_PROGRESS_3.md` への要約追記は別作業・**未完了**）。

#### 最新再開地点

**完了**

- nonparticipating約20％混入trial設計・実行
- 機械的限定検査63取引・233行
- nonparticipating順位保護24/24
- payment balance 63/63
- T順27取引の横並びレビュー
- 同一inlink条件による全63取引抽出
- T=367の追加横並びレビュー
- 人間レビュー合計28取引
- 全参加reference 5取引対nonparticipating条件1取引の比較
- difference=1全候補反証

**残る35取引**

- 今回の同一inlink追加条件には該当しない
- 現時点では追加の人間レビュー対象外
- **未完了35取引とは位置づけない**
- 新たな明確な疑問または条件が生じた場合にreview CSVから再抽出する

**次の作業**

1. §16の独立確認
2. `ORDER_EXCHANGE_PROGRESS_3.md`へ短い再開用要約を別作業で追記
3. 作業ツリーと検証状態の整理
4. 文書・trial・診断を含む保存対象の確認
5. `document`を含むコミット名の検討
6. 文書保存後、複雑network検証へ進むか判断

#### 2026-10-20後日完了注記

- §16.1〜§16.14の全文通読と独立確認を完了した
- 主要な数値関係を、既存のTerminal結果、review CSV、difference=1診断結果、詳細設計第4巻§15の全参加reference記録と照合した
- 次の算術関係を確認した
  - 150 buyer + 193 seller + 24 nonparticipating = 367 party
  - Candidate PとActual Pの双方観測360 + Actual P未観測7 = 367 party
  - 83 buyer + 126 seller + 24 nonparticipating = 233 party
  - 44 buyer 1台取引 + 19複数buyer取引 = 63取引
  - 40 same-inlink対象外 + 1 nonparticipating prefix停止 + 3正式buyer候補 = difference=1 Visit 44
  - T=12の3候補 + T=227の1候補 = difference=1を含む4候補
  - T順27取引 + T=367の追加1取引 = 人間レビュー28取引
  - 63取引 - 28取引 = 今回の追加条件に該当しない35取引
- §16に記録した主要数値、T=367のparty別情報、difference=1の因果関係、全参加reference 5取引対nonparticipating条件1取引の比較に、**独立確認上の矛盾は確認されなかった**
- `ORDER_EXCHANGE_PROGRESS_3.md` 末尾への短い再開用要約の追記も完了した
- 進捗メモ末尾の次の節が、現在の最新再開地点である

  `# nonparticipating約20％混入trial・順位保護・difference=1境界反証・同一inlink複数buyer比較完了（2026-10-20）`

§16.6、§16.10末尾、§16.14内にある「後続追記予定」「進捗メモ要約は未完了」「次の作業1・2」は、それぞれの作成時点における分割記録状態として削除しない。ただし、それらは現在の未完了事項ではなく、本後日完了注記によって完了済みへ更新された。

**現在の次の作業**

1. 作業ツリーと保存対象ファイルを確認する
2. trial・診断スクリプトの検証状態を整理する
3. 保存対象を確定する
4. `document`を含むコミット名を検討する
5. コミット結果と残存変更を確認する
6. pushはコミット確認後の別指示で行う
7. 文書保存後、複雑network検証へ進むか判断する

### 16.15 西側・東側NodeのC順位連続性と2回目Visitの順位台帳登録確認（2026-10-21）

本節（2026-10-21）は、nonparticipating約20％混入trialの評価終了時点における **C順位（連続）**（`assigned_rank`）と **順位台帳**（**rank ledger**）の整合を確認した記録である。`actual_node_passage_rank` の全件連続性監査ではない。

検索用の問いの例: **C順位が1から最後まで連続しているか**。**C順位に数字の抜けがないか**（**欠番**）。**二つ目の交差点**へ来るVehicleにもC順位が付いているか。**西側交差点**通過後に**東側交差点**へ来るVehicleの順位。**2回目Visit**が順位台帳から**欠落**していないか（**未登録**・**欠落**0）。

#### 確認目的

- ある対象Nodeについて、**C順位**（連続）が1から最終確定順位まで**欠番**なく連続しているか
- 同じC順位が複数Visitへ**重複**していないか
- 同じ **VisitKey** へ複数のC順位が割り当てられていないか
- **西側交差点**通過後に**東側交差点**へ向かう、対象交差点Visitが**2回目Visit**となるVehicleについても、東側Nodeの順位台帳へ漏れなく登録されているか
- **Visit ID=1** と **Visit ID=2** が混同されていないか
- 評価終了時点でC順位未確定のVisitが、消失せず未確定集合として保持されているか

#### 検証方法

- 成立取引のpartyだけを保存した `tvt_mp_visits.csv` では、trade scope外Visit、baseline fallback確定Visit、先行確定Visitなどが含まれないため、Node全体のC順位連続性確認には使用しなかった
- nonparticipating約20％混入trialを、既存研究出力を上書きせず、研究出力を新規保存しない方法で再実行した
- simulation終了時のWorldにあるNode別順位台帳を直接監査した
- 対象属性: `world.order_control_tvt_rank_states_by_node_name`
- 各Nodeの `OrderControlTvtNodeRankState.export_state()` から `confirmed_visits`、`undetermined_visits`、`assigned_rank`、`vehicle_name`、`visit_id` を取得した
- 検査項目: 最小・最大C順位、1から最大までの欠番、C順位重複、VisitKey重複、想定範囲外順位、`confirmed_visits` の保存順と `assigned_rank` 順の一致、`k_confirmed()` と確定Visit件数の一致、期待Visit集合と確定済み・未確定・未登録Visit集合の照合
- productionコード、trialスクリプト、診断スクリプト、研究出力は変更していない

#### rank ledger（順位台帳）の意味

**rank ledger** は対象Nodeごとに次を保持する。

- どのVisitのC順位が確定したか
- 各Visitへ何位を割り当てたか（`assigned_rank`）
- まだC順位未確定の登録済みVisitはどれか

管理単位はVehicle単体ではなく **VisitKey** `(vehicle_name, visit_id)` である。同一Vehicleの1つ目の対象交差点Visitと **2回目Visit**（**複数交差点**）を区別できる。

#### 西側交差点の需要構成

西側交差点へ向けて発生させたVehicleは合計 **251台**。

| 発生元 | 台数 |
|--------|------|
| `west_north` | 150台 |
| `west_south` | 101台 |
| 合計 | **251台** |

**`west_north`**

- T=15〜114に各timestep 1台（100台）
- T=115〜219は発生なし
- T=220〜269に各timestep 1台（50台）
- 合計150台、同一timestepでの複数台発生なし

**`west_south`**

- T=15〜113の奇数timestepに各1台（50台）
- T=115〜219は発生なし
- T=220〜320の偶数timestepに各1台（51台）
- 合計101台、同一timestepでの複数台発生なし

このnetworkでは西側交差点へ向かうVehicleは西側通過後に同交差点へ戻らないため、**西側交差点**については1 Vehicleにつき対象Visitは最大1回である。

#### 西側交差点のC順位結果

評価終了時点: `world_T=600`、Node=`west_intersection`。

| 項目 | 結果 |
|------|------|
| `k_confirmed` | 251 |
| confirmed Visit | 251 |
| unique VisitKey | 251 |
| unique assigned rank | 251 |
| 最小C順位 | 1 |
| 最大C順位 | 251 |
| 欠番 | 0 |
| C順位重複 | 0 |
| VisitKey重複 | 0 |
| 想定範囲外順位 | 0 |
| export保存順とassigned rank順の一致 | True |
| undetermined Visit | 0 |
| `assigned_rank_sequence_is_continuous` | True |

西側交差点へ向けて発生させた **251台** と、C順位確定Visit 251件が一致した。

**限定付き結論（西側）**: 北側・南側から発生させた251台すべてについて、**C順位1〜251** が1 Visitにつき1つ、欠番・重複なく確定した。確認したのはC順位（`assigned_rank`）であり、251台すべての実Node通過完了をこの結果だけから結論づけない。

#### 西側交差点の最後の成立取引

- 意思決定時刻 T=367、Node=`west_intersection`
- buyer 3台、seller 1台、nonparticipating 0台

当事者（C順位と **VisitKey**）:

- C順位216: `veh_ws_94:1`、buyer
- C順位217: `veh_ws_95:1`、buyer
- C順位218: `veh_ws_96:1`、buyer
- C順位219: `veh_wn_123:1`、seller

この取引以後にもC順位220〜251の32 Visitが確定しているが、西側交差点でT=367より後に成立したTVT取引はない。「C順位220〜251が実際に通過済み」とは、本順位台帳確認だけからは記録しない。

#### 東側交差点の期待Visit集合

**Visit ID=1** — 東側で発生し、東側交差点が最初の対象交差点となるVehicle

- `east_north`: 100台
- `east_outer`: 100台
- `east_south`: 100台
- 合計 **300** Visit

**Visit ID=2** — 西側北側から発生し、西側交差点通過後に東側交差点へ進むVehicle

- orig=`west_north`、dest=`east_outer`、planned_movement=`left`
- **99台**（東側交差点では **Visit ID=2**）

東側交差点の期待Visit合計: Visit ID=1が300 + Visit ID=2が99 = **399 Visit**。

次のVehicleは東側交差点へ進まない: `west_north → west_south` 51台、`west_south → west_outer` 101台。

#### 東側交差点の順位台帳結果

評価終了時点: `world_T=600`、Node=`east_intersection`。

| 区分 | Visit ID=1 | Visit ID=2 | 合計 |
|------|------------|------------|------|
| 期待 | 300 | 99 | **399** |
| confirmed | 240 | **76 confirmed** | **316 confirmed** |
| undetermined | 60 | **23 undetermined** | **83 undetermined** |

照合:

- Visit ID=1: 240 confirmed + 60 undetermined = 300 expected
- Visit ID=2: **76 confirmed + 23 undetermined = 99 expected**
- 全体: **316 confirmed + 83 undetermined = 399 expected**

欠落・想定外:

- expected Visit ID=1の未登録・欠落=0
- expected Visit ID=2の未登録・欠落=0
- 想定外のconfirmed Visit=0
- 想定外のundetermined Visit=0

西側交差点通過後に東側交差点へ向かう99台すべてが、東側Nodeの順位台帳へ **Visit ID=2** として登録されていた（C順位確定済み76、登録済みだがC順位未確定23、**未登録・欠落=0**）。

#### 東側交差点の確定済みC順位連続性

- `k_confirmed=316`
- 最小C順位=1、最大C順位=316
- unique assigned rank=316
- 欠番=0、C順位重複=0、VisitKey重複=0、想定範囲外順位=0
- export保存順とassigned rank順の一致=True
- `assigned_rank_sequence_is_continuous=True`

東側交差点で評価終了時点までに確定したC順位は **1〜316** まで欠番・重複なく連続している。未確定83 Visitに対して、確定済みC順位列の途中へ予約順位や穴を設けていない。

**未確定83 Visitの意味**

未確定83 Visitは消失・未登録ではない。評価終了時点までにC順位が確定しなかったため、順位台帳の `undetermined_visits` として保持されている。将来の順位付与を実際に継続実行して確認したわけではないため、「未確定83 Visitは必ず317位以降へ確定する」「評価期間を延長すれば全件確定する」とは断定しない。

#### 限定付き結論

- **西側交差点**では、期待Vehicle **251台** とC順位確定Visit 251件が一致し、C順位1〜251は欠番・重複なしだった
- **東側交差点**では、期待 **399 Visit** の全件が、確定316または未確定83として順位台帳に存在した
- 東側で確定済みのC順位1〜316は欠番・重複なしだった
- 西側通過後に東側へ進む2回目Visit 99件は、確定76、未確定23として全件登録され、未登録・欠落0だった
- **Visit ID=1** と **Visit ID=2** の期待集合との不一致はなかった
- 同一Vehicleの複数対象交差点Visitを、VisitKeyにより区別して管理できていた
- **複数交差点**を通るVehicleについても、東側Nodeの順位台帳登録とC順位確定済み部分の連続性に明確な不整合は確認されなかった

**限定**

- 確認したのはC順位である `assigned_rank`。`actual_node_passage_rank` の全件連続性監査ではない
- C順位確定は実Node通過完了と同義ではない
- 東側の未確定83 Visitについて、将来の最終C順位までは確認していない
- 今回のnetwork、需要、seed、nonparticipating抽出、評価終了時点T=600に対する結果である

#### 最新再開地点

**今回追加で完了**

- 西側交差点のC順位1〜251の連続性確認
- 西側期待Vehicle 251台との照合
- 東側交差点の期待399 Visitとの照合
- 東側C順位1〜316の連続性確認
- Visit ID=2の99件について、確定76・未確定23・未登録0の確認
- 複数交差点Visitの順位台帳登録確認

**次の作業**

1. 本§16.15の独立確認
2. `ORDER_EXCHANGE_PROGRESS_3.md`へ短い再開用要約を別作業で追記
3. 必要なら今回の監査を再実行可能な診断スクリプトとして保存するか判断
4. 保存する場合は、既存trialを変更せず新規診断スクリプトとする
5. 記録・検証完了後、複雑network検証へ進むか判断する

#### 再実行可能な順位台帳診断の作成と本体実行完了

Terminalへ貼り付けた一時監査だけで終わらせず、再実行可能な新規診断スクリプトを作成した。

- 新規ファイル: `research_scripts/diagnose_tvt_mp_nonparticipating_20_node_rank_ledger_continuity.py`
- 既存trialの `main()` は、既存出力directory拒否と研究出力書込みを行うため使用しない
- trialのWorld構築・Vehicle追加・simulation実行経路だけを再利用する
- 研究CSVを書き出さない。`research_outputs` を新規作成・上書きしない
- simulationは1回だけ実行する。追加World.copyは行わない
- spillback observation hookは `run_simulation_once()` 内の `finally` で **1回だけ** 復元する
- Python recursion limitは `main()` の `finally` で復元する
- **二重restore解消**: 実装前独立確認で `main()` の `finally` にも `restore` があり二重実行となる構造を発見し、`main()` 側の余分な `restore_real_world_spillback_observation()` を削除した（restore関数の冪等性には依存しない）
- 出力は標準出力だけである

**静的検証**

- `py_compile` 成功
- `--static-validate-only` 成功
- 出力: `Static contract validation passed.`

**本体実行**

- nonparticipating約20％混入trialを630 timestep実行
- simulation終了時 `world_T=600`
- 実行時間は出力上、約1737秒（約29分）
- 終了コード0
- 最終出力: `final_overall_status=passed`、`Node rank ledger continuity diagnostic passed.`

**西側再現結果**

- expected=251、confirmed=251、undetermined=0
- missing_unregistered=0、unexpected_confirmed=0、unexpected_undetermined=0
- rank min=1、rank max=251
- missing ranks=0、duplicate ranks=0、duplicate VisitKeys=0
- **west continuity=True**

**東側再現結果**

- Visit ID=1: expected=300、confirmed=240、undetermined=60、missing=0
- Visit ID=2: expected=99、confirmed=76、undetermined=23、missing=0
- 全体: expected=399、confirmed=316、undetermined=83
- unexpected confirmed=0、unexpected undetermined=0
- rank min=1、rank max=316
- missing ranks=0、duplicate ranks=0、duplicate VisitKeys=0
- **east continuity=True**

**結論**

- §16.15へ記録した一時監査結果は、新規診断スクリプトの本体実行でも再現された
- 西側・東側とも、確定済みC順位の連続性監査に合格した
- 東側の **Visit ID=2** についても、期待99件が確定76・未確定23として全件登録され、欠落0だった
- 確認対象は `assigned_rank` であり、`actual_node_passage_rank` の全件監査ではない
- production、trial、既存診断、研究出力は変更していない

#### 最新再開地点（診断スクリプト本体実行後）

**完了**

- 順位台帳監査の診断スクリプト化判断は完了
- 新規診断スクリプトのstatic validationと本体実行は完了

**次の作業**

1. `ORDER_EXCHANGE_PROGRESS_3.md`へ短い完了要約を別作業で追記する
2. 保存対象と作業ツリーを確認する
3. `document`を含むコミット名を検討する
4. pushはコミット確認後の別指示で行う
5. 保存後、複雑network検証へ進むか判断する

## 17. 4交差点複雑network検証、baseline進路不一致（baseline route mismatch）、および到着時進路・通過時進路の二field設計（2026-10-22）

### 17.1 本節の位置づけと旧契約との関係

本節は、**4交差点**・**複雑network**（2×2格子の中央4十字路交差点＋外周8 OD）におけるTVT-MP全参加trialの結果、**600台**版実行時の **baseline進路不一致**（**baseline route mismatch**）、原因調査、および **実装未完了** の修正設計を記録する。

検索用キーワード: 4交差点、複雑network、baseline route mismatch、baseline進路不一致、到着時進路、通過時進路、route_next_link再選択、baseline_passage_route_next_link_name、physical passage route、T−1以前のC順位確定済み先行Visit、過去formal route fallback、非拘束後続Vehicle、DETERMINISTIC_VIRTUAL_ROUTE、TVT検討不可、unresolved candidate passages、実装未完了。

**旧契約（当時の設計記録として維持）**

第5巻内の12台中央交差点trial記録（§17「candidate予測とactual結果」付近、行番号は版により変動）には、次の旧記述が残っている。

- 同一baseline仮想計算の同一Visitでは、Node到着時に決まった`route_next_link`に従って通過する。
- 到着記録の`route_next_link_name`と通過時のlive `route_next_link`の一致検査は、この同一Visit内の整合性検査である。

上記は **当時の設計記録** である。本節では削除・書換えしない。

**4交差点network検証による見直し**

4交差点・長時間・多経路・長い終端待機条件下では、UXsim通常機能による **route_next_link再選択** が起こり、到着時にcollectorへ保存した進路と、物理通過直前のlive outlinkが一致しない事例が確認された。その結果、未確定かつsnapshot登録済みVisit向けの「到着時進路＝通過時進路」前提と、到着記録とlive outlinkの一致検査は、現行production契約と矛盾する。

**最新契約の参照先**

到着時進路と **baseline物理通過時進路**（**physical passage route**）を分離し、Visit区分別の進路優先規則を適用する設計の正本は **本節（§17）** である。旧記述は歴史的経緯の参照用とし、実装・再開時は本節を優先する。

### baseline到着後の進路再抽選とCandidateへ渡す進路の訂正（2026-11-16）

上記 §17.1 に引用した旧契約（「同一baseline仮想計算の同一Visitでは、Node到着時に決まった`route_next_link`に従って通過する。」）および、第5巻内の同趣旨の記述（§17「candidate予測とactual結果」付近の「同一baseline仮想計算の同一Visitでは、Node到着時に決まったroute_next_linkに従って通過する。」を含む）は、**古い記述の訂正**の対象である。これらは**当時の記録**として削除・書換えしない。以下を **2026-11-16 時点の原典確認に基づく最新正本** とする。

- 上記の「Node到着時に決まったroute_next_linkに従って通過する」という過去記述は、baseline全Worldの実際の通常UXsim更新処理を正確に表していない。
- **baseline進路**は、単一の到着時点スナップショットだけでは決まらない。baseline全Worldでは、VehicleがNodeへ到着して通過待ちしている間も、各timestepの通常の`Vehicle.update()`でLink終端処理へ入り、`route_next_link_choice()`が再実行され得る（**待機中の再抽選**）。
- したがって、同じVisitでも、最初のNode到着時に選ばれた`route_next_link`と、実際に物理通過するときの`route_next_link`は異なり得る。
- baseline collectorは両者を別々に保存する。
  - `route_next_link_name`: **到着時進路**。最初のNode到着時点の進路。到着再登録では上書きしない。
  - `baseline_passage_route_next_link_name`: **通過時進路**。実際の物理通過時点の進路。待機中の再抽選を経た最終進路になり得る。
- **Candidate進路**（Candidate局所仮想計算で使用するbaseline由来進路）は、`select_current_baseline_route()`の契約により次の優先順位で選ぶ。
  1. baseline物理通過時進路（**通過時進路**）
  2. snapshot時点で到着済みだった場合の進路（**到着時進路**）
  3. baseline内で新たにNodeへ到着した時点の進路（**到着時進路**）
- baseline horizon内で物理通過まで観測できたVisitについては、通過時進路を到着時進路より優先する。
- horizon内で到着したが物理通過しなかったVisitについては、到着時進路を使用する。
- `CONFIRMED_BEFORE_THIS_BASELINE`のVisitで、今回のbaselineから到着時進路も通過時進路も取得できない場合に限り、順位台帳に保存された進路へ**formal route fallback**する。
- Candidate局所仮想計算自身は`route_next_link_choice()`を呼ばず、binding Visitには上記の優先順位で選ばれたbaseline由来の正式進路を割り当てる。
- binding外でbaseline進路がない未決定Vehicleには、空きのあるacceptable outlinkをID順に並べ、real Vehicle ID modulo acceptable outlink数による決定的代替進路を使用する。そこでは通常のroute-choice乱数を使わない。
- この訂正は、異なるbaseline計算間で進路を固定するものではない。各意思決定時刻Tから開始するbaseline全Worldは、そのbaseline内の通常UXsim処理により進路を選ぶ。
- 今後の**RNG改善**では、実Worldだけでなくbaseline全Worldの到着時抽選および待機中の再抽選も対象候補となる。**common random numbers**（CRN）と**keyed randomization**は検討中であり、**未採用・未実装**である。乱数改善方式の採用はまだ確定していない。
- Candidate局所計算には新しいroute-choice乱数を一律導入しない。Candidateは改善後のbaselineで得られた進路を既存契約どおり利用する。
- 本追記は進路契約の記述訂正のみである。productionコード・既存テスト・Candidate計算実装は変更しない。

### 17.2 4交差点複雑networkの設計

**topology**

- 中央4つの十字路交差点を **2×2格子** に配置
- 周囲に **8つの外周OD Node**
- 合計 **12 Node**
- 方向別 **24 Link**
- **中央4 Node** のみTVT-MP対象（`order_control_type=time_value`）
- 全Link **200 m**
- 自由流速度 **60 km/h** 相当
- **単車線**
- **UXsim既定容量**
- **signalなし**
- **specified_routeなし**
- **taxi modeなし**
- TVT対象Nodeでの **trip-endなし**
- network構造上のループは禁止しない
- 同一Node再訪を今回の必須条件にはしない

**trialスクリプト（ファイル名は変更せず維持）**

- `research_scripts/run_tvt_mp_four_cross_intersections_grid_medium_all_participating_trial.py`
- 新規trialは **現在のproduction** `run_tvt_mp_driver` を呼び出す。古いdriverのtrial側複製ではない。
- spillback観測wrapperはbaseline fork中に無効化され、元のproduction driverとLink.updateへ戻る。wrapperが経路不整合の原因である証拠はない。

**需要の経緯**

- 初回は主OD **8種類**、基礎需要400台＋pulse100台＝ **500台**、評価 **T=0〜449**、internal TSIZE **480**、実World終了 **T=450**
- 初回500台trialで、内部方向別8 Linkのうち次の2 Linkが **最大Vehicle数0**（未使用）だった。
  - `northeast_intersection_to_northwest_intersection`
  - `southwest_intersection_to_northwest_intersection`
- 上記を直接利用する主ODを各50台追加した。
  - `north_east_od` → `west_north_od`
  - `south_west_od` → `north_west_od`
- 既存8主ODとpulse需要（`west_north_od`→`east_north_od`、`north_west_od`→`south_west_od`、各50台、T=160..258 step 2）は維持

**修正後需要・評価（600台版、trialスクリプト上の確定条件）**

| 項目 | 値 |
|------|-----|
| 主OD数 | 10 |
| 基礎需要 | 500台 |
| pulse需要 | 100台 |
| Vehicle総数 | 600台 |
| 参加 | 全車 `participates_in_order_exchange=True` |
| 評価期間 | T=0〜899 |
| internal TSIZE | 930 |
| 実World終了 | T=900 |
| horizon | 30 |
| clearance | 1 |
| candidate上限 | 10 |
| TRAFFIC_SEED | 0 |
| VOT_SEED | 1 |

**scenario・出力（600台版）**

- scenario名: `tvt_mp_four_cross_intersections_grid_medium_all_participating_600_vehicle_eval_900_timestep_trial`
- 出力directory: `research_outputs/trial/tvt_mp_four_cross_intersections_grid_medium_all_participating_600_vehicle_eval_900_timestep_seed_1_initial`
- 500台版出力 `…_seed_1_initial`（評価449・500台）は上書きしない

### 17.3 初回500台trial（評価T=0〜449）の結果

初回500台・評価T=0〜449のtrialは **正常終了** した。主要結果は次のとおり（当該runの`run_summary.txt`等に基づく観察事実）。

- 12 Node、24 Link、500台
- 4対象Nodeすべてで取引成立
- 成立 **227** 取引
- Node別取引数: `northwest_intersection` 56、`northeast_intersection` 29、`southwest_intersection` 88、`southeast_intersection` 54
- buyer延べ274、seller延べ336
- Candidate PとActual Pの双方観測 **603**
- Candidate P=Actual P **603**、不一致 **0**
- Actual P未観測 **7**
- Visit ID件数: Visit ID 1が463、Visit ID 2が396、Visit ID 3が **84**
- 最大Visit ID **3**
- 内部Link最大Vehicle数 **38**
- trip完了 **324/500**、trip未完了 **176/500**
- 実行時間約 **738秒**（約12分18秒）

内部8方向Linkのうち、次の2方向は最大Vehicle数 **0** だった（取引当事者CSVとspillback要約の双方で未使用）。

- `northeast_intersection_to_northwest_intersection`
- `southwest_intersection_to_northwest_intersection`

`north_east_od` → `west_south_od` について、**確認可能な取引当事者** は `northeast_intersection` → `southeast_intersection` → `southwest_intersection` の南回りを使用していた。これは全50台の完全経路監査ではなく、取引当事者に限定した確認である。全車両について断定した結果ではない。

### 17.4 600台・評価900 timestep版の停止（正式結果としない）

`py_compile` 成功、`--static-validate-only` 成功後、600台版の本体simulationを実行した。実Worldの **T≈600** でbaseline fork内に停止した。

| 項目 | 値 |
|------|-----|
| Node | `northwest_intersection` |
| Vehicle | `veh_wn_se_base_042` |
| Visit ID | 1 |
| collector到着時 `route_next_link_name` | `northwest_intersection_to_southwest_intersection` |
| 停止箇所 | `uxsim/order_control_tvt_mp_physical_transfer.py` の `_copy_validated_baseline_rank_fields()` |
| 例外 | `RuntimeError: Node northwest_intersection: vehicle veh_wn_se_base_042 visit_id 1 baseline field route_next_link_name is missing or inconsistent; got 'northwest_intersection_to_southwest_intersection'.` |

例外メッセージには **live outlink名は含まれない**。例外時のlive outlinkが具体的にどのLinkだったかは **未確認** である。

**本異常終了runは正式trial結果として扱わない。** 研究出力directoryは生成途中であっても、完走・検証済みのbaselineとして採用しない。

### 17.5 原因（確認済み事実と推測）

**確認済み事実（production原典に基づく）**

- VehicleがLink終端（`x == link.length`）にいる場合、`Vehicle.update()` から `route_next_link_choice()` が呼ばれる
- Nodeを通過できずLink終端で待機すると、後続timestepでも `route_next_link_choice()` が呼ばれ、**route_next_link再選択** が起こり得る
- `hard_deterministic_mode=False` では、現在の `route_pref` に基づく確率選択である（研究条件として **Falseを維持**）
- baseline collectorの既存 `route_next_link_name` は、snapshot時既到着ならsnapshot時点、snapshot後にbaseline内で到着したなら **到着時点** に一度保存される
- 待機中の再選択では collector の `route_next_link_name` は **更新されない**
- baseline物理通過成功時には `baseline_passage_timestep` だけが保存され、実際に通過に使用したoutlink名は **保存されない**
- 未確定かつsnapshot登録済みVisitでは、到着時 `route_next_link_name` と現在のlive outlinkの **一致を要求** していた（`_copy_validated_baseline_rank_fields()`）
- そのため、到着後の待機中に進路が変化すると、**物理通過前** に不一致として停止する（**baseline route mismatch**）
- spillback観測wrapperが原因である証拠はない
- 新規trialは現在のproduction TVT-MP driverを使用している

**推測（断定しない）**

- 500台・評価449版で同種の経路再選択が **一度も起きなかったとは断定しない**
- 600台・評価900・複数経路・長時間spillback待機により、終端待機中の再選択が表面化した **可能性** がある。500台版で再選択がなかったことは確認していない

### 17.6 OrderControlBaselineVisitRecordの二field設計

**到着時進路（既存field）: `route_next_link_name`**

- snapshot時既到着ならsnapshot時点の進路
- snapshot後にbaseline仮想World内で到着したなら到着時点の進路
- 到着済みVisitが最低限持つbaseline進路情報
- **通過時進路で上書きしない**

**baseline物理通過時進路（新規field候補）: `baseline_passage_route_next_link_name`**

- baseline仮想Worldで当該Visitが対象Nodeを **物理通過** した際に使用した `outlink.name`
- baseline horizon内に物理通過できたVisitだけが持つ
- 未通過なら `None`
- 途中の **route_next_link再選択** 履歴は保存しない
- **物理通過成功後にだけ** 保存する

`baseline_passage_timestep` と `baseline_passage_route_next_link_name` は、**同じ物理通過事実** に由来する値として **同時保存** する。

**保存API（推奨）**

既存の `apply_baseline_passage_timestep(record, baseline_passage_timestep)` を、次へ置き換える設計とする。

```text
apply_baseline_passage_result(
    record,
    baseline_passage_timestep,
    baseline_passage_route_next_link_name,
)
```

保証する性質:

- 通過 **成功後** にだけ呼ぶ（prepareでは通過時進路を書かない）
- skip、clearance stop、容量不足、入口空間不足では呼ばない
- 到着時 `route_next_link_name` を上書きしない
- 二重適用を拒否する
- 通過時刻だけ、または通過時進路だけが存在する **部分記録** を重大不整合として拒否する

成功経路は少なくとも次に到達させる: TVT-MP confirmed / unconfirmed（`_transfer_one_vehicle_between_links`）、FCFS clearance、BATCH service queue（pendingに移動時のoutlink名を保持し、成功分だけapply）。

### 17.7 TVT検討可否（変更しない）

今回の経路field追加によって、**TVT検討可否の既存条件は変更しない**。

- candidate visits（最大trade scope候補に必要な全Visit）について `baseline_passage_timestep` が揃う → TVT候補検討へ進む
- 必要な `baseline_passage_timestep` が揃わない → TVTを検討しない → candidate局所仮想計算を行わない → baseline順位でC順位を確定する（**TVT検討不可** / **unresolved candidate passages**）

`baseline_passage_route_next_link_name` を、TVT検討可否の **新しい追加条件にしない**。

ただし、`baseline_passage_timestep` があるのに通過時進路がない、またはその逆は、正常なunresolvedではなく **コード不整合** として停止する。情報完備の候補集合では、同じ成功applyから通過時進路も揃う構造にする。

### 17.8 拘束Visitの進路優先規則（今回baselineの意思決定窓内）

対象には次を含む。

- trade scope内Visit
- trade scope外の意思決定窓内Visit
- 現在Tで既到着として先行確定されるVisit
- 現在Tでleading nonparticipatingとして先行確定されるVisit

進路優先順:

1. 今回baselineの `baseline_passage_route_next_link_name`
2. 通過時進路がなければ今回baselineの `route_next_link_name`

両方なければ不整合として停止する。**DETERMINISTIC_VIRTUAL_ROUTEは使用しない。**

現在Tで **新たにC順位と正式進路を確定** するVisitの `formal_route_next_link_name` も、同じ優先順（通過時進路があるのに到着時進路を正式進路として保存してはいけない）。

### 17.9 T−1以前にC順位確定済みの先行Visit（局所仮想計算用）

対象は **順位台帳の全履歴ではない**。次をすべて満たすVisitに限定する。

- 検討時点Tで対象Nodeへのinlink上にいる
- 対象Nodeをまだ実通過していない
- T−1以前にC順位確定済み
- 今回の局所順位列で、既到着先行確定Visitおよびleading nonparticipating先行確定Visitを含む意思決定窓内Visitより **前** に位置する

局所仮想計算用進路の優先順:

1. 今回baselineの通過時進路
2. なければ今回baselineの到着時進路
3. 今回baselineで両方得られなければ、rank ledgerに保存済みの過去の `formal_route_next_link_name`（**過去formal route fallback**）

3番目は **rank ledgerへの更新ではない**。今回の局所仮想計算に必要な拘束進路を補う **読み取りfallback** である。別baselineのlive routeを過去進路へ拘束する意味でもない。

**T−1以前のrank ledger entryは、今回baselineの結果で上書きしない。**

実装上は、既存のpartition 1（`k_confirmed_before` prefix、collector snapshotが存在するVisitのみ）がこの集合に対応する。すでに実通過済みでinlink上にいない古いVisitは処理対象に含めない。

### 17.10 FCFS処理される後続の非拘束Vehicle（専用3段階）

**非拘束後続Vehicle** のみ、次の専用規則を用いる（意図した確定仕様）。

1. `baseline_passage_route_next_link_name`
2. なければ `route_next_link_name`（baseline到着時進路）
3. 両方なければ既存の **DETERMINISTIC_VIRTUAL_ROUTE**（容量・入口空間を満たすoutlinkをID順に並べ、`real_vehicle_id % acceptable outlink数`）

**DETERMINISTIC_VIRTUAL_ROUTE** の選択アルゴリズム自体は変更しない。拘束Vehicleには適用しない。

### 17.11 実World・別baseline・局所仮想計算

**実World**

- formal routeへ拘束しない
- UXsimのlive `route_next_link` を使用する
- `hard_deterministic_mode=False` を維持する

**各baseline仮想World**

- そのWorld内でUXsimが進路選択・再選択する
- 実World進路へ固定しない
- 過去baseline進路へ固定しない
- 到着後の待機中の再選択を許容する

**続く局所仮想計算**

- 今回baselineから優先規則で選ばれた進路を **拘束Vehicle** へ固定適用する
- **非拘束後続Vehicle** だけは§17.10の3段階を用いる

**過去から引き継ぐもの**: 確定 **C順位** のみ。過去baselineの進路を別baselineのlive `route_next_link` として引き継がない。

### 17.12 不整合検査の移動（単なる削除ではない）

- 未通過候補形成時に、到着時進路と現在のlive outlinkの **一致を要求しない**
- live outlinkが対象Nodeの有効なoutlinkであること、VisitKey・Node・inlink・到着時刻・tiebreaker等の既存整合性検査は **維持** する
- 通過成功時に、実際に使用した `outlink.name` を通過時進路として保存する
- 局所仮想計算では、選択された正式進路とlive進路の整合性検査（binding transfer等）を **維持** する
- rank ledger確定後のformal route上書きを **拒否** する（既存契約）

### 17.13 名称・enum（設計上）

| 名称 | 役割 |
|------|------|
| `route_next_link_name` | 到着時進路（上書きしない） |
| `baseline_passage_route_next_link_name` | baseline物理通過時進路 |
| `formal_route_next_link_name` | rank ledger上の確定時正式進路 |
| `BASELINE_PHYSICAL_PASSAGE_ROUTE`（新規route origin候補） | 通過時fieldを採用したbinding/final rankの由来 |
| `SNAPSHOT_ROUTE_ALREADY_DECIDED` | snapshot時既到着の到着時進路由来（維持） |
| `BASELINE_TARGET_NODE_ARRIVAL_ROUTE` | baseline内到着の到着時進路由来（維持） |
| `RANK_LEDGER_FORMAL_ROUTE` | T−1先行Visitの3段階fallbackの台帳読み取り（台帳更新ではない） |
| `DETERMINISTIC_VIRTUAL_ROUTE` | 非拘束後続のみ、到着時進路も無い場合 |

### 17.14 設計上のproduction変更対象と変更しない処理順

**変更対象（報告済み）**

- `uxsim/order_control_baseline_collector.py`
- `uxsim/uxsim.py`
- `uxsim/order_control_tvt_mp_physical_transfer.py`
- `uxsim/order_control_tvt_arrived_undetermined_confirmation.py`
- `uxsim/order_control_tvt_leading_nonparticipating_confirmation.py`
- `uxsim/order_control_tvt_mp_local_binding_rank_sequence.py`
- `uxsim/order_control_tvt_mp_final_rank.py`
- `uxsim/order_control_tvt_mp_final_consistency_validation.py`
- `uxsim/order_control_tvt_mp_candidate_unbound_fcfs_transfer.py`
- 関連unit test

**変更しない既存処理順（例）**

到着済み確認 → inlink物理先頭確認 → clearance → clearance未充足時の当該Node処理終了 → 通常物理制約 → 一時スキップ → 次timestep再評価

**変更しない意味**

C順位、baseline passage timestep、candidate passage timestep、actual passage、payment、compensation、transaction selection、`hard_deterministic_mode`、`specified_route`、taxi、trip-end、BATCHの順位・形成契約

### 17.15 未確定事項・実装後検証

**未確定**

- 600台trial例外時のlive outlink名は未確認
- 500台trialで同種の経路再選択がなかったとは断定しない
- research outputの `predicted_route_next_link_name`、`formal_route_next_link_name`、局所仮想計算で実際に拘束した進路の対応は、**実装時に原典確認** する
- **production実装は未着手**（本節記録時点）
- unit test追加・更新は未着手
- 600台trial再実行は未実施
- nonparticipating条件の4交差点trialは、全参加600台版が正常完了した後に行う

**実装後の検証順（予定）**

1. collectorの同時保存・部分記録拒否・到着時field非上書きのunit test
2. 未確定候補が到着時/live不一致だけでは停止しないこと
3. Visit区分別優先順・台帳非更新・非拘束3段階
4. 既存関連回帰test
5. 小規模integration
6. 4交差点600台・T=0〜899の再実行

#### 最新再開地点（4交差点baseline進路設計確定後）

**完了**

- 4交差点500台trial完走結果の記録
- 600台版停止と原因の整理
- 到着時進路と通過時進路の二field設計確定
- Visit区分別進路優先規則・TVT検討可否非変更の確定
- 設計・反証レビュー（実装前）

**次の作業**

1. 本節（§17）と `ORDER_EXCHANGE_PROGRESS_3.md` の進捗節を読む
2. 確定設計に基づきproductionとunit testを実装する（Cursorには実装のみを依頼し、検証はTerminalで行う）
3. `py_compile`、unit test、static validation、simulationはユーザーがTerminalで実行する
4. Git操作はユーザーがTerminalで行う
5. 600台trial再実行後、nonparticipating版4交差点trialを検討する

**本節が、4交差点複雑networkにおけるbaseline進路契約の最新正本である。**

## 18. baseline物理通過時進路のproduction実装、局所仮想計算の初期拘束進路修正、および4交差点600台trial完走（2026-10-22）

本節は、§17で確定した到着時進路・通過時進路の二field設計について **production実装完了** 後の事実、関連 **unit test完了** 結果、**candidate local virtual calculation** における **initial arrived binding Vehicle** 修正、および **4交差点600台trial** の正式完走を記録する。

全取引・全候補診断、横並び表示、`arrival_tiebreaker` 追加は本節では記録しない（別指示で §19 とする）。

### 18.1 到着時進路と物理通過時進路の二field production実装

`OrderControlBaselineVisitRecord` に次のfieldを追加した。

- `baseline_passage_route_next_link_name: str | None`

既存field `route_next_link_name` は **到着時進路**（baseline到着時進路）として維持する。

新field `baseline_passage_route_next_link_name` は、そのbaseline仮想Worldで当該Visitが対象Nodeを **物理通過** する際に実際に使用した `outlink.name` である（**baseline physical passage route** / **通過時進路**）。

設計上の区別:

| field | 意味 |
|-------|------|
| `route_next_link_name` | baseline到着時進路（**到着時進路**） |
| `baseline_passage_route_next_link_name` | baseline物理通過時進路（**通過時進路**） |

- 到着時進路は通過時進路で上書きしない
- 途中の `route_next_link` 再選択履歴は保存しない
- 通過時進路は物理通過成功後にだけ保存する
- 未通過Visitの通過時進路は `None`

collectorのplain dict出力にも新fieldを含めた。対象:

- `get_baseline_visit_snapshot()`
- `export_node_baseline_visits()`
- `_visit_record_to_plain_dict()`

### 18.2 passage結果保存API（`apply_baseline_passage_result`）

既存API `apply_baseline_passage_timestep()` を廃止し、次へ置き換えた。

```text
apply_baseline_passage_result(
    record,
    baseline_passage_timestep,
    baseline_passage_route_next_link_name,
)
```

このAPIは、通過時刻と通過時進路を、同じ物理通過事実に由来する値として **同時保存** する。**partial passage record**（片側だけの記録）は拒否する。

拒否する例:

- boolまたは無効なpassage timestep
- 空文字列または非文字列の通過時進路
- `baseline_passage_timestep` だけが存在する部分記録
- `baseline_passage_route_next_link_name` だけが存在する部分記録
- 二重apply

到着時 `route_next_link_name` は変更しない。

次の物理通過成功経路を新APIへ接続した。

- TVT-MP confirmed passage
- TVT-MP unconfirmed passage
- 通常merge
- generic baseline fork
- FCFS clearance
- BATCH

BATCHでは、apply時に `vehicle.route_next_link` を読み直していない。物理移動へ実際に使用した `outlink.name` をpending recordとともに保持し、成功後に保存した。

次の場合はpassage結果を保存しない。

- 物理通過失敗
- 一時skip
- clearance stop
- inlink物理先頭ではない
- 容量不足
- 入口空間不足

baseline passage timestepの計算式と意味は変更していない。

### 18.3 baseline到着時進路とlive進路の一致検査変更（baseline route mismatch / baseline進路不一致）

未確定baseline Visitについて、次の完全一致要求を **削除** した。

```text
baseline到着時 route_next_link_name == 現在の live vehicle.route_next_link.name
```

削除理由:

baseline仮想Worldでは、VehicleがNode終端で待機している間も、UXsim通常機能による `route_next_link` 再選択が起こり得る。到着時進路と、実際の物理通過時進路が異なることは正常に発生し得る。

維持した整合性検査:

- VisitKey
- Node名
- Vehicle名
- `vehicle_id`
- inlink
- `baseline_arrival_timestep`
- `arrival_tiebreaker`
- 到着時 `route_next_link_name` が有効な非空文字列であること
- live outlinkが `None` ではないこと
- live outlinkが対象Nodeの登録outlinkであること

物理通過には、そのtimestepのlive outlinkを使用する。通過成功後、その `outlink.name` を `baseline_passage_route_next_link_name` へ保存する。

この変更は一致検査を単純に弱めたものではない。正式進路として使用する値の取得時点を、到着時から **実際の物理通過成功時** へ移したものである。

### 18.4 Visit区分別の進路優先規則

今回baselineで扱う意思決定窓内拘束Visit:

- trade scope内Visit
- trade scope外の意思決定窓内Visit
- 現在Tで既到着として先行確定されるVisit
- 現在Tでleading nonparticipatingとして先行確定されるVisit

**局所仮想計算用進路** および **現在Tで新規確定するformal route** の優先順:

1. `baseline_passage_route_next_link_name`（baseline通過時進路）
2. それがなければ `route_next_link_name`（baseline到着時進路）

両方なければ不整合として停止する。拘束Visitへ `DETERMINISTIC_VIRTUAL_ROUTE` は適用しない。

**T−1以前にC順位確定済みの先行Visit**（partition 1対象に限定）の局所仮想計算用進路:

1. 今回baselineの通過時進路
2. 今回baselineの到着時進路
3. 今回baselineで両方得られなければ、rank ledgerに保存済みの過去 `formal_route_next_link_name`

3番目は、今回の局所仮想計算に必要な拘束進路を補う **読取りfallback** である。rank ledgerの更新・確定済みVisitの再確定・過去進路の `Vehicle.route_next_link` への代入・別baseline仮想Worldの進路拘束を意味しない。

**FCFS処理される後続の非拘束Vehicle**（3段階）:

1. baseline通過時進路
2. baseline到着時進路
3. 両方なければ既存 `DETERMINISTIC_VIRTUAL_ROUTE`

新しいroute origin:

- 拘束側: `OrderControlTvtMpLocalBindingRouteOrigin.BASELINE_PHYSICAL_PASSAGE_ROUTE`
- 非拘束側: `OrderControlTvtMpUnboundRouteClassification.BASELINE_PHYSICAL_PASSAGE_ROUTE`

### 18.5 TVT検討可否は変更していない

`baseline_passage_route_next_link_name` の追加によって、TVT検討可否の既存条件は変更していない。

引き続き、candidate visits（最大trade scope候補に必要な全Visit）について `baseline_passage_timestep` が揃う場合だけTVT候補検討へ進む。必要なbaseline passage timestepが揃わない場合は、TVTを検討せず、candidate局所仮想計算を行わず、baseline順位でC順位を確定する。

`baseline_passage_route_next_link_name` は新しいunresolved条件ではない。ただし次の片側記録は正常なunresolvedではなく、production内部不整合として停止する。

- `baseline_passage_timestep` あり、通過時進路なし
- 通過時進路あり、`baseline_passage_timestep` なし

### 18.6 実World・baseline・局所仮想計算の契約

**実World**

- UXsimのlive `route_next_link` を使用する
- formal routeへ拘束しない
- baseline通過時進路へ拘束しない
- `hard_deterministic_mode=False` を維持する

**各baseline仮想World**

- そのWorld内の交通状態に基づきUXsimが進路を選択・再選択する
- 実Worldの進路へ固定しない
- 過去baselineの進路へ固定しない
- Node終端待機中の再選択を許容する

**続くcandidate局所仮想計算**

- binding Visitに保存された正式進路を拘束Vehicleへ固定適用する
- 非拘束後続Vehicleだけが専用3段階fallbackを使用する

過去から引き継ぐものは確定C順位である。過去baselineの進路は、別baselineのlive進路として引き継がない。

### 18.7 実装後の検証（unit test完了）

**py_compile**: 変更productionおよび関連testについて成功。

主なunit test（いずれも成功）:

| 領域 | 結果 |
|------|------|
| baseline collector tests | 成功 |
| baseline collector UXsim connection tests | 成功 |
| TVT-MP physical transfer | 82 tests passed |
| local binding rank sequence | 49 tests passed |
| final rank | 50 tests passed |
| unbound FCFS transfer | 28 tests passed |
| candidate local virtual calculation | 二field実装後 85 tests passed → 初期拘束進路修正後 **90 tests passed** |
| local virtual calculation set | 41 tests passed |
| arrived undetermined confirmation | 40 tests passed |
| leading nonparticipating confirmation | 33 tests passed |
| final consistency validation | 57 tests passed |
| candidate visit set | 22 tests passed |
| inlink candidate physical order | 25 tests passed |
| candidate binding transfer | 初期拘束進路修正後 21 tests passed |

4交差点600台trialのstatic contract validationも成功した。

検証中に、今回のproduction実装とは別の既存テスト問題を確認・修正した（productionは変更していない）。

1. 古いBATCH単一Visit契約を期待したテストを、現在の複数Visit契約へ更新。登録済みVehicle名でも指定VisitKeyがsnapshot固定集合外なら `prepare_baseline_passage_recording()` は `None` を返し物理通過を許可し、collectorに保存済みの別Visitは変更しない。
2. `order_control_batch_service_queue` は `deque` である。空確認を `queue == []` から `len(queue) == 0` に変更。
3. 複数の物理通過テストで、Vehicleの正式Visit IDとsnapshot取得時Visit IDのfixture参照ミスを修正。
4. 到着時進路とlive進路の不一致を `RuntimeError` として期待していた旧テストを、新契約に合わせて成功テストへ分離（到着時進路保持・live outlinkで物理通過・通過時進路へlive outlink名保存・passage timestep保存）。
5. 新route origin追加に伴い、enum全件列挙テストへ `baseline_physical_passage_route` を追加。
6. 到着時進路だけを前提とした旧エラーメッセージ期待を、「baseline passage route または arrival route の両方欠損」を表す新期待へ更新。

### 18.8 2回目の600台trial停止（binding route mismatch）

baseline通過時進路修正後に600台trialを再実行した。前回の **baseline route mismatch** は解消した。

しかし実World T≈600の **candidate local virtual calculation** で次の例外が発生した。

| 項目 | 値 |
|------|-----|
| Node | `northeast_intersection` |
| Vehicle | `veh_ne_wn_base_032` |
| 局所コピーVehicleのlive `route_next_link` | `northeast_intersection_to_northwest_intersection` |
| binding route | `northeast_intersection_to_southeast_intersection` |

例外（要旨）: live `route_next_link` が binding route と一致しない（**binding route mismatch**）。

この異常終了runは正式trial結果としない。出力ディレクトリは履歴保存のため次へリネーム済み。

`research_outputs/trial/tvt_mp_four_cross_intersections_grid_medium_all_participating_600_vehicle_eval_900_timestep_seed_1_failed_before_initial_binding_route_fix`

### 18.9 candidate局所仮想計算の初期拘束進路適用漏れ（initial arrived binding Vehicle / stale live route）

**原因**

局所仮想計算中に新たに対象Nodeへ到着する拘束Vehicleには、既存の `_apply_current_target_binding_route()` によりbinding進路が適用されていた。

一方、局所仮想計算 **開始時点** で既に `target_node.incoming_vehicles` に入っている拘束Vehicleにはbinding進路が適用されていなかった。処理順ではoffset 0でbinding passage scanがVehicle advanceより先に行われるため、開始時点で到着済みの拘束Vehicleはコピー元の **stale live route** を保持したままscanへ入り、binding routeとの一致検査で停止した。

**修正**

`initialize_tvt_mp_candidate_local_virtual_calculation_state()` で初期化検証完了後、stateを返す前に、開始時点で既に対象Nodeへ到着済みの拘束Vehicleへbinding進路を一度適用した（`apply_initial_arrived_binding_routes`）。

対象条件:

- `binding_visit_local_vehicle_pairs` に含まれる
- current VisitKeyがbinding Visitと一致する
- `target_node.incoming_vehicles` に存在する
- 対象inlink上にいる
- binding routeが対象Nodeのlocal World登録outlinkである
- 局所計算で未通過

複数Vehicleは全件検証後に明示的なループで進路を代入する。一件でも検証失敗した場合、他Vehicleへ部分適用しない。

未到着拘束Vehicleは初期化時に変更せず、既存どおり新規到着時にbinding進路を適用する。非拘束Vehicleへbinding進路を適用しない。実World、baseline collector、rank ledgerは変更しない。

binding transfer直前の一致検査（局所Vehicleのlive `route_next_link` == binding Visitから与えられた拘束進路）は **削除していない**。拘束進路適用後の適用漏れ・予期しない上書きを検出する重大不整合検査として維持する。

追加unit test: initial arrived binding Vehicleがbinding outlinkを使用、初期化後の意図的route破損で一致検査拒否、未到着binding Vehicleの新規到着時適用、非拘束Vehicle非変更、複数Vehicle時の検証失敗で部分適用しない。

### 18.10 4交差点600台trial正式完走

初期拘束進路修正後、600台・評価T=0〜899版を再実行し、正常完了した。

正式出力先:

`research_outputs/trial/tvt_mp_four_cross_intersections_grid_medium_all_participating_600_vehicle_eval_900_timestep_seed_1_initial`

主な結果:

| 項目 | 値 |
|------|-----|
| World.T after simulation | 900 |
| trip完了 | 600台中600台、incomplete 0 |
| 成立取引 | 307件 |
| northwest_intersection | 124 |
| northeast_intersection | 48 |
| southwest_intersection | 91 |
| southeast_intersection | 44 |
| buyer Visit | 361 |
| seller Visit | 486 |
| Candidate PとActual Pの双方観測 | 847 |
| Candidate P=Actual P | 842 |
| Candidate P!=Actual P | 5 |
| actual unobserved | 0 |
| 全4 Node undetermined Visit | 0 |
| Visit ID 1〜8件数 | 600, 600, 162, 12, 6, 6, 1, 1（最大Visit ID 8） |
| 内部Link最大Vehicle数 | 38 |
| `northeast_intersection_to_northwest_intersection` | 最大38台、entrance blocked 370 timestep |
| `northwest_intersection_to_southwest_intersection` | 最大34台、entrance blocked 107 timestep |
| 実行時間 | 約2028秒（約33分48秒） |

### 18.11 Candidate PとActual Pの不一致（Candidate P Actual P mismatch / route mismatch）

**Vehicle単位847件**

| 区分 | 件数 |
|------|------|
| route一致・passage一致 | 840 |
| route一致・passage不一致 | 2 |
| route不一致・passage一致 | 2 |
| route不一致・passage不一致 | 3 |

**取引単位307件**

| 区分 | 取引数 |
|------|--------|
| route mismatchなし・passage mismatchなし | 302 |
| route mismatchなし・passage mismatchあり | 0 |
| route mismatchあり・passage mismatchなし | 2 |
| route mismatchあり・passage mismatchあり | 3 |

passage mismatchを含む3取引: T=600・T=619・T=661、いずれも `northeast_intersection`。3取引すべてで少なくとも1台のpredicted routeとactual routeが異なった。

route mismatchがあってもpassage時刻が一致した取引が2件あるため、**route mismatchはpassage mismatchの十分条件ではない**。今回のtrialでは、passage mismatchがある全3取引にroute mismatchが含まれたが、直接因果は未確定である。

assigned rank順序違反はこの3取引から確認されていない。実Worldはformal routeへ拘束されないため、candidate予測とactual実績が分岐した可能性がある。現時点ではproduction欠陥と断定しない。

### 18.12 §18の最新状態（記録日: 2026-10-22）

- baseline物理通過時進路の **production実装完了**
- 関連 **unit test完了**
- **initial arrived binding Vehicle** へのbinding進路適用（**stale live route** 対策）完了
- 関連 **unit test完了**
- **4交差点600台trial** 全参加・評価T=0〜899で正常完走
- **Candidate P Actual P mismatch** 5 Visit・passage mismatch関連3取引を確認
- 不一致は即座にproduction欠陥とは判断していない
- 全取引・全候補診断は別の **§19** で記録予定
- 横並び形式と同着順位監査も別の **§19** で記録予定
- nonparticipating 4交差点trialは未着手
- Git commit・pushは未実施

## 19. 4交差点600台trialの全取引・全候補診断、横並び表示契約、および同着順位監査（2026-10-22）

本節は、§18で正常完走した **4交差点600台trial** に対し、**all transactions** と **all candidates**（**considered candidates**）を1回のsimulationからread-only収集する診断、**横並び**表示の正式契約、**同着順位**監査用field追加、および **runtime validation** 停止と **validation修正完了** までを記録する。

### 19.1 全取引・全候補診断を必要とした理由

4交差点600台全参加trialは正常完了した。成立取引307件、buyer Visit 361件、seller Visit 486件について、production標準出力には baseline／candidate／actual passage、assigned rank、actual passage rank、formal／predicted／actual route、VOT、payment、compensation、realized value 等が保存されていた。

一方、既存 `tvt_mp_visits.csv` には横並びレビューに必要な次が **保存されていなかった**。

- **baseline arrival**（`baseline_arrival_timestep`）
- **actual arrival**（`actual_arrival_timestep`）
- **baseline_arrival_tiebreaker**
- 同着順位監査用 **vehicle_id**

baseline arrivalは各意思決定時点のbaseline collectorに存在する。actual arrivalは実World実行中に取得できる。simulation終了後の標準CSVだけから到着時刻を通過時刻等で **推測・逆算してはならない**。

そこで、既存 selected transaction fundamentals 診断方式を4交差点600台trialへ移植し、simulation実行中に必要情報をread-only保存する診断を作成した。

### 19.2 新規診断スクリプト

| 項目 | 内容 |
|------|------|
| スクリプト | `research_scripts/diagnose_tvt_mp_four_cross_intersections_all_transactions_and_candidates.py` |
| 目的 | 元trialと同じ600台simulationを **1回だけ** 実行し、通常処理中の正式objectをread-only保存（取引・候補ごとの再実行なし） |
| 制約 | production・元trial・既存診断を変更しない。元trialの `main()` は呼ばない |
| 出力先 | `research_outputs/trial/tvt_mp_four_cross_intersections_grid_medium_all_participating_600_vehicle_eval_900_timestep_seed_1_all_transactions_and_candidates_diagnostic` |
| 既存dir | 存在時は上書き・削除・再利用せず停止 |

### 19.3 情報捕捉方法

成立取引および **considered candidates** の情報は、実Worldに対する `run_tvt_mp_driver()` の返却結果から保存する。元関数を一度呼び、その直後に正式driver結果をread-onlyで読む。

保存対象の例: candidate visit set、baseline fork result、baseline collector、right-of-entry selection、concrete buyer candidate、local virtual calculation、general trade rank、economic evaluation、candidate selection、payment and compensation、final rank、predicted traffic observation。

**baseline arrival**: 各意思決定時点のbaseline collector snapshotから取得。

**actual arrival**: `Vehicle.record_order_control_node_arrival()` をread-only wrapper化。key `(node_name, vehicle_name, visit_id)`、値は実Worldで当該Visitが **最初に** 対象Nodeへ到着した `World.T`。`vehicle.W` と `GATE.real_world` のobject identityを確認。baseline fork・candidate局所Worldの到着は記録しない。元関数を先に一度だけ呼んでから観測値を保存。全hookは `try/finally` で復元。

### 19.4 成立取引と全候補の保存範囲

- **established transaction parties**: 全成立取引の取引内全party
- **all candidates**: selected／not selected を問わず、driver結果に正式に存在する全候補（FIFO等で局所計算objectに無い候補は診断側で再構成しない）

候補保存項目の例: buyers／sellers／nonparticipating、candidate評価順、candidate identity、baseline arrival、baseline／candidate passage、baseline／candidate順位、binding補助順位、predicted route、inlink、VOT、経済record、G/R/surplus、feasible／infeasible、**feasible not selected**、unresolved、selection reason。

不成立候補について推測・新規計算しないもの: actual arrival、actual passage、actual rank、actual route、payment、compensation、仮想payment／compensation。未解決候補で candidate passage が `None` のとき、baseline passageで補完しない。

### 19.5 固定出力ファイル（7ファイル）

1. `all_established_transactions_summary.csv`（1成立取引1行）
2. `all_established_transaction_parties.csv`（1party1行、全成立取引）
3. `all_considered_candidates_summary.csv`（1候補1行、selected含む）
4. `all_considered_candidate_parties.csv`（1候補1party1行、不成立含む）
5. `special_established_transaction_parties.csv`（特殊成立取引の全party。元の全party CSVは削除・縮小しない）
6. `diagnostic_summary.txt`
7. `manifest.json`

### 19.6 初回診断の成功結果

- py_compile成功
- `--static-validate-only` 成功
- 600台simulation正常完了
- 新規診断出力先へ固定7ファイルを書き出し

**成立取引**

| 項目 | 値 |
|------|-----|
| established transactions | 307 |
| buyer visits | 361 |
| seller visits | 486 |
| nonparticipating visits | 0 |
| multiple buyer | 48 |
| multiple seller | 152 |
| multiple buyer and seller | 15 |
| multiple buyer or seller | 185 |
| same inlink multiple buyer | 1 |
| same inlink multiple seller | 3 |
| same inlink multiple buyer and seller | 0 |
| route mismatch | 5 |
| passage mismatch | 3 |
| route and passage mismatch | 3 |
| special transactions | 188 |

**全検討候補（considered candidates）**

| 項目 | 値 |
|------|-----|
| considered candidates | 1251 |
| resolved | 1251 |
| unresolved | 0 |
| economically feasible | 649 |
| economically infeasible | 602 |
| selected | 307 |
| not selected | 944 |
| feasible not selected | 342 |
| multiple buyer（候補） | 502 |
| multiple seller（候補） | 489 |
| same inlink multiple buyer（候補） | 34 |
| same inlink multiple seller（候補） | 5 |

infeasibility reasons: `buyer_nonpositive_value` 118、`total_buyer_value_below_required_compensation` 506。

selection reasons: `economically_infeasible` 602、`feasible_not_selected` 342、`selected` 307。

**出力行数**

| ファイル | 行数 |
|----------|------|
| all_established_transactions_summary.csv | 307 |
| all_established_transaction_parties.csv | 847 |
| all_considered_candidates_summary.csv | 1251 |
| all_considered_candidate_parties.csv | 3698 |
| special_established_transaction_parties.csv | 609 |
| special成立取引 unique | 188 |
| special CSVの `tvt_decision_timestep` 欠損 | 0 |

### 19.7 特殊成立取引の抽出条件

`special_established_transaction_parties.csv` は次のいずれかを満たす成立取引の **全party** を含める。

- **multiple buyer**（2 Visit以上）
- **multiple seller**（2 Visit以上）
- **same inlink multiple buyer**
- **same inlink multiple seller**
- 取引内に predicted route mismatch と candidate／actual passage mismatch の **両方**

初回: 複数buyerまたは複数seller 185取引、routeかつpassage mismatch 3取引、重複0、special 188取引。

### 19.8 横並び表示の正式契約

今後の **横並び** は次とする。

- 表見出しに **tvt_decision_timestep**（TVT意思決定時点T）、対象Node、candidate identityを明記
- **1行1Visit**、縦軸に取引当事者全員（権利保有車両含む）、横軸に各Visitの属性と結果
- 当事者の一部だけを抜き出さない
- **表示順は `baseline_local_rank` 昇順**

横軸に含める項目（要旨）: role、VisitKey、inlink、right-of-entry；baseline／actual arrival と tiebreaker・vehicle_id；baseline／candidate／actual passage；baseline_local_rank、post_trade_local_rank、assigned C rank、actual passage rank、binding補助順位；formal／predicted／actual route；VOT、経済条件、payment、compensation、realized、satisfaction。

項目を縦軸・Vehicleを横軸に置く形式は、今回の正式 **横並び** ではない。

### 19.9 baseline順位とtrade scope外Visit（rank欠番）

`baseline_local_rank` は成立取引partyだけで圧縮した順位 **ではない**。`candidate_visits` 全体の保存順における正式順位である。**trade scope外Visit** が含まれ得るため、成立取引partyだけを表示すると **rank欠番** が正常に生じる。

例（candidate visits全体 1=trade scope外、2=seller、3=trade scope外、4=buyer、5=seller）→ 横並びpartyは rank 2・4・5。**2・4・5を1・2・3へ圧縮・再計算してはいけない**。trade scope外Visitを成立取引 **party row** へ追加しない。

`baseline_order_visit_keys` は candidate_visits全体の順序。`transaction["parties"]` は trade-scope当事者のみ。両者を同一視しない（後述 **runtime validation** 修正の要点）。

### 19.10 同着順位監査（baseline_arrival_tiebreaker・vehicle_id）

初回party CSVには `baseline_arrival_timestep` はあったが、`baseline_arrival_tiebreaker` と `vehicle_id` が不足していた。例: T=189で `baseline_arrival_timestep=199` のsellerが2 Visit—到着時刻だけでは正式baseline順位の根拠を説明できない。

追加field:

| field | 正式取得元 |
|-------|------------|
| `baseline_arrival_tiebreaker` | 同意思決定のbaseline collector snapshotの `arrival_tiebreaker` |
| `vehicle_id` | 同snapshotの `vehicle_id`（candidate traffic observationの `vehicle_id` と一致を検査） |

同着順位監査用の組:

`(baseline_arrival_timestep, baseline_arrival_tiebreaker, vehicle_id, baseline_local_rank)`

表示順は引き続き `baseline_local_rank` 昇順。tiebreakerやvehicle_idで診断側が順位を **再計算・再ソートしない**（順位根拠の監査表示用）。

追加対象: `all_established_transaction_parties.csv`、`all_considered_candidate_parties.csv`、`special_established_transaction_parties.csv`。

更新後: py_compile成功、`--static-validate-only` 成功。初回診断出力は履歴としてリネーム:

`..._all_transactions_and_candidates_diagnostic_before_tiebreaker_fields`

### 19.11 更新版診断のruntime validation停止（診断停止・simulation本体正常完了）

tiebreaker／vehicle_id追加後の更新版診断を再実行。**600台simulation本体は正常完了**した。停止したのはsimulation後の診断 **runtime validation**。

```
RuntimeError: T=46 southwest_intersection:
baseline_order visit veh_nw_sw_base_002:2 has no party row.
```

停止箇所: `_validate_established_transaction_baseline_ranks(transaction)`。

原因: validationが次の2集合を誤って同一視した。

- **A** `transaction["baseline_order_visit_keys"]` — candidate_visits全体の保存順（**trade scope外Visit** を含み得る）
- **B** `transaction["parties"]` — 成立取引のtrade-scope当事者のみ（trade scope外を含まない）

誤った要求: partyの `baseline_local_rank` が1から連続；`baseline_order_visit_keys` の全Visitに **party row** が存在すること。

T=46の `veh_nw_sw_base_002:2` は正常な **trade scope外Visit** の可能性が高い。**productionまたはsimulation本体の異常ではない**。

### 19.12 runtime validation修正（validation修正完了）

`_validate_established_transaction_baseline_ranks()` を修正。

**削除した誤契約**

- party rankが `1..len(parties)` で連続
- `baseline_order_visit_keys` の全Visitにparty row必須

**修正後の検査**

1. `baseline_order_visit_keys` がtuple、重複なし
2. party VisitKey重複なし
3. 各party VisitKeyが `baseline_order_visit_keys` に存在
4. party `baseline_local_rank` は正のint（bool拒否）
5. `baseline_order_visit_keys` の1始まり正式位置と保存済みrankが一致
6. partyを `baseline_local_rank` 昇順に並べたときrankが **厳密増加**（連続性は要求しない）
7. trade scope外Visitにparty rowがないことをエラーにしない

`baseline_local_rank` を再計算・圧縮・上書きしない。表示順・tiebreaker／vehicle_id保存契約は維持。候補当事者側に同種の連続性要求は **存在せず変更不要**。

修正後: py_compile成功、`--static-validate-only` 成功。出力ディレクトリは NOT_FOUND（不完全出力なし）。**修正後の更新版600台診断simulation再実行は未開始**（**診断再実行未完了**）。

### 19.13 初回抽出した同一inlink複数buyer・seller取引

**same inlink multiple seller（3取引）**

1. T=189、`northeast_intersection`、candidate index=1、buyer `veh_en_sw_base_032:1`、seller `veh_se_ne_base_024:2` と `veh_se_ne_base_025:2`
2. T=217、同上パターン、buyer `veh_en_sw_base_034:1`、seller `veh_se_ne_base_032:2`・`033:2`
3. T=241、buyer `veh_en_sw_base_036:1`、seller `038:2`・`039:2`・`040:2`

**same inlink multiple buyer（1取引）**

4. T=275、`northwest_intersection`、candidate index=4、buyer `veh_ne_wn_base_008:2` と `veh_ne_ws_base_008:2`（inlink `northeast_intersection_to_northwest_intersection`）

T=189の正式横並びレビューは、tiebreaker／vehicle_idを含む更新版正式出力が未生成のため **未完了**。

### 19.14 §19の最新状態（記録日: 2026-10-22）

**完了**

- 全成立取引・全検討候補を収集する診断スクリプト作成
- 初回 py_compile／static validation／600台診断simulation正常完了／固定7出力生成
- 成立307・全候補1251・special188を保存
- same inlink multiple buyer 1・same inlink multiple seller 3を抽出
- 横並び正式形式確定、`baseline_arrival_tiebreaker`・`vehicle_id` 追加
- 更新後 py_compile／static validation成功、更新版 **simulation本体正常完了**
- baseline rank **validation** 原因確定、trade scope外による **rank欠番** 許容修正、修正後 py_compile／static validation成功
- 不完全出力ディレクトリなしを確認

**未完了**

- 修正後の更新版600台診断simulation **再実行**（正式7ファイル生成）
- T=189・217・241・275、T=600・619・661の正式横並びレビュー
- **feasible not selected** 候補の抽出レビュー
- `ORDER_EXCHANGE_PROGRESS_3.md` への今回進捗反映
- nonparticipating 4交差点trial
- Git commit・push

**次の作業**

1. 修正後の更新版600台診断simulationを1回実行する
2. tiebreaker／vehicle_idを含む正式出力を確認する
3. T=189・217・241・275の横並びレビュー
4. T=600・619・661の横並びレビュー
5. 必要に応じて feasible not selected 候補を抽出する
6. 検証結果を§19と進捗メモへ追記する
7. Git commit・push
8. nonparticipating 4交差点trialへ進む

### 19.15 validation修正後の更新版診断正常完了と同着順位監査

**validation修正後**、次の診断スクリプトを再実行した。

`research_scripts/diagnose_tvt_mp_four_cross_intersections_all_transactions_and_candidates.py`

600台simulation本体は正常完了した。終了後の **runtime validation正常通過** も確認した。**更新版診断正常完了** として、**正式7ファイル** を次の正式出力先へ生成した。

`research_outputs/trial/tvt_mp_four_cross_intersections_grid_medium_all_participating_600_vehicle_eval_900_timestep_seed_1_all_transactions_and_candidates_diagnostic`

今回の正常完了により、次を確認した。

- **trade scope外Visit** による `baseline_local_rank` **rank欠番** を正常に許容できた
- 各partyの保存済み `baseline_local_rank` と `baseline_order_visit_keys` 内の正式位置との一致検査は維持できた
- `baseline_local_rank` を再計算・圧縮・上書きしていない
- simulation本体と diagnostic runtime validation の双方が完了した
- 不完全出力ではなく **正式7ファイル** を生成できた

**固定7ファイル**（すべて存在）

1. `all_established_transactions_summary.csv`
2. `all_established_transaction_parties.csv`
3. `all_considered_candidates_summary.csv`
4. `all_considered_candidate_parties.csv`
5. `special_established_transaction_parties.csv`
6. `diagnostic_summary.txt`
7. `manifest.json`

**party CSVの行数と追加field**

| ファイル | 行数 | `baseline_arrival_tiebreaker` | `vehicle_id` |
|----------|------|-------------------------------|--------------|
| `all_established_transaction_parties.csv` | 847 | あり | あり |
| `all_considered_candidate_parties.csv` | 3698 | あり | あり |
| `special_established_transaction_parties.csv` | 609 | あり | あり |

成立取引party 847行について、`baseline_arrival_tiebreaker` 欠損 **0件**、`vehicle_id` 欠損 **0件**。全成立取引partyで **同着順位** 監査に必要な次の組を確認可能になった。

`(baseline_arrival_timestep, baseline_arrival_tiebreaker, vehicle_id, baseline_local_rank)`

**T=189の同着順位監査**

T=189、`northeast_intersection` の成立取引で、`baseline_arrival_timestep=199` のsellerが2 Visit存在した。

| Visit | baseline_arrival_timestep | baseline_arrival_tiebreaker | vehicle_id | baseline_local_rank |
|-------|---------------------------|-----------------------------|------------|---------------------|
| `veh_wn_en_base_012:2` | 199 | 0.1906589774700369 | 118 | **3** |
| `veh_se_ne_base_025:2` | 199 | 0.6234657220942288 | 245 | **4** |

両Visitはbaseline到着時刻が同じである。`arrival_tiebreaker` が小さい `veh_wn_en_base_012:2` が **baseline_local_rank 3**、`arrival_tiebreaker` が大きい `veh_se_ne_base_025:2` が **baseline_local_rank 4** となっている。したがって、この2 Visitの正式baseline順位は `arrival_tiebreaker` によって説明できる。

今回の2 Visitでは `arrival_tiebreaker` が異なるため、`vehicle_id` による追加tie-breakは使用されていない。`vehicle_id` は `arrival_tiebreaker` まで同一の場合の追加順位根拠を監査できるよう、引き続き横並び表示へ保持する。

診断側で `arrival_tiebreaker` または `vehicle_id` を使って順位を再計算したものではない。productionが保存した `baseline_local_rank` を表示し、その順位根拠をsnapshot値で監査した結果である。

#### 最新状態（§19.15、記録日: 2026-10-22）

**完了**

- validation修正後の更新版600台診断simulation正常完了
- diagnostic runtime validation正常通過
- 正式7ファイル生成
- party CSVへ `baseline_arrival_tiebreaker` と `vehicle_id` を保存
- 成立取引party 847行で両fieldの欠損0
- T=189の同着seller 2 Visitについて順位根拠を確認
- trade scope外Visitによるrank欠番を許容しつつ、正式baseline位置との一致検査を維持

**未完了**

- T=189取引全当事者の正式 **横並びレビュー未完了**
- T=217、241、275の同一inlink取引の正式横並びレビュー
- T=600、619、661の進路・時刻不一致取引の正式横並びレビュー
- feasible not selected候補の抽出レビュー
- `ORDER_EXCHANGE_PROGRESS_3.md` への今回完了結果の反映
- nonparticipating版4交差点trial
- Git commit・push

**次の作業**

1. `ORDER_EXCHANGE_PROGRESS_3.md` へ今回の正常完了結果を反映する
2. T=189から正式横並びレビューを再開する
3. T=217、241、275を確認する
4. T=600、619、661を確認する
5. 必要に応じて feasible not selected 候補を抽出する
6. レビュー結果を§19と進捗メモへ追記する
7. Git commit・push
8. nonparticipating版4交差点trialへ進む

### 19.16 Candidate／Actual通過時刻差の規模、T=600差異の原因、および局所予測誤差として維持する設計判断

**記録日: 2026-10-24。** 本小節は、4交差点600台全参加trialにおける **Candidate passage Actual passage 不一致** の全体集計、**T=600** 成立取引の原因確定、関連診断の整理、**baseline passageとCandidate passageの混同訂正**、および **現行方式維持**（**production変更なし**）の設計判断を、§19.1〜§19.15を当時の記録として残したうえでの **最新状態** として記録する。

#### 19.16.1 Candidate passageとActual passageの全体集計（847 Visit）

比較対象は、**Candidate passage** と **Actual passage** の双方を観測できた成立取引partyである。件数は **847 Visit**（§19.15の成立取引party行数と一致）。

| 区分 | 件数 | 比率 |
|------|------|------|
| 一致 | **842一致** | 約99.41% |
| **5不一致** | 5 Visit | 約0.59% |

5 Visitは **3成立取引** に属する。成立取引307件に対する該当取引率は約0.98%である。

**差の定義（Actual minus Candidate）**

```
actual_minus_candidate_passage_timesteps
    = actual_passage_timestep - candidate_passage_timestep
```

符号の意味:

- **正**: Actualの方がCandidate予測より遅い
- **負**: Actualの方がCandidate予測より早い
- **0**: 一致

今回の不一致分布（**Candidate passage Actual passage 不一致** 5件のみ）:

| actual_minus_candidate | 件数 |
|------------------------|------|
| **+1 timestep** | **4件** |
| **+4 timestep** | **1件** |
| 負方向 | 0 Visit |
| 最大絶対差 | 4 timestep |

今回観測された不一致は、すべてActualがCandidateより遅い方向であった。ただし、次の理由から **一般的な一方向バイアスとは断定しない**。

- 不一致は **5不一致** のみである
- **selected** された成立取引partyだけの集計である
- Candidateが遅めに予測した候補は、経済評価と候補選択を経て成立取引へ現れにくい可能性がある（選択バイアス）
- 現行 **局所仮想計算の誤差** は、進路別 **entry space**、容量、**clearance**、**車列伝播** によって、早める方向にも遅める方向にも作用し得る

**不一致5 Visitの一覧**

1. **T=600**、`northeast_intersection` — `veh_wn_en_base_042:2`（seller）— Candidate 608 / Actual 609 / Actual−Candidate **+1** — predicted routeとactual routeは一致 — **unsatisfied**
2. **T=600**、`northeast_intersection` — `veh_ne_wn_base_034:1`（buyer）— Candidate 606 / Actual 607 / **+1** — predicted: `northeast_intersection_to_southeast_intersection` / actual: `northeast_intersection_to_northwest_intersection` — **satisfied**
3. **T=619**、`northeast_intersection` — `veh_ne_wn_base_039:1`（seller）— Candidate 625 / Actual 629 / **+4** — predicted: northwest / actual: southeast — **unsatisfied**
4. **T=661**、`northeast_intersection` — `veh_ne_wn_base_042:3`（seller）— Candidate 670 / Actual 671 / **+1** — predicted routeとactual routeは一致 — **unsatisfied**
5. **T=661**、`northeast_intersection` — `veh_ne_ws_base_047:1`（buyer）— Candidate 668 / Actual 669 / **+1** — predicted: southeast / actual: northwest — **satisfied**

**T=619横並び確認済み（既存記録との関係）:** 本ファイル §18.11 に、passage mismatchを含む3取引（T=600・T=619・T=661）の言及がある。**T=619横並び確認済み** は、別作業記録上 **正式横並びレビュー既実施** とする。§19.1〜§19.15内にT=619専用の横並び全文は見当たらないため、次を明記する。**T=619の正式横並びレビューは既実施との作業記録がある。詳細参照先の整理は未完了であり、未確認へ戻すものではない。** T=600事例の機構（**進路先取り**、**binding進路**）をT=619・661の原因へ **自動的に一般化しない**。

**T=661確認状況:** §19.1〜§19.15および §18.11 ではT=661はpassage mismatch関連3取引の一つとして言及されるのみで、**T=661** 専用の正式横並びレビュー記録は本巻内で **見つからなかった**。したがって **T=661の横並び詳細確認は未完了** として残す（必要ならT=661だけを再確認する）。

#### 19.16.2 T=600成立取引の横並び確認

| 項目 | 内容 |
|------|------|
| 意思決定T | **T=600** |
| Node | `northeast_intersection` |
| candidate identity | `T=600\|northeast_intersection\|index=1\|veh_ne_wn_base_034:1` |

**buyer `veh_ne_wn_base_034:1`**

| 項目 | baseline | Candidate | Actual |
|------|----------|-----------|--------|
| passage | 609 | **Candidate passage T=606** | **Actual passage T=607** |
| 短縮（baseline比） | — | 3 timestep | 2 timestep |
| route | — | predicted: southeast | actual: northwest |
| rank | assigned 208 / actual passage 208 | — | **satisfied** |

**seller `veh_wn_en_base_042:2`**

| 項目 | baseline | Candidate | Actual |
|------|----------|-----------|--------|
| passage | 607 | 608 | 609 |
| 遅延（baseline比） | — | 1 timestep | 2 timestep |
| route | predicted＝actual: `northeast_intersection_to_east_north_od` | — | — |
| rank | assigned 209 / actual passage 209 | — | **unsatisfied**（1 timestep分の補償のみ、実現遅延2 timestep） |

buyerとsellerのC順位・A順位の相対順は一致している。したがって順位制御の逆転失敗ではなく、**Candidate予測誤差** としての **Candidate passage** と **Actual passage** の時刻差である。

#### 19.16.3 T=600実World時系列診断

| 項目 | 内容 |
|------|------|
| スクリプト | `research_scripts/diagnose_tvt_mp_four_cross_intersections_t600_route_divergence_trace.py` |
| 正式出力先 | `research_outputs/trial/tvt_mp_four_cross_intersections_grid_medium_all_participating_600_vehicle_eval_900_timestep_seed_1_t600_route_divergence_trace` |

実WorldのT=598〜610について、対象buyer・sellerと対象Nodeの物理通過状態をread-onlyで記録した。

**buyer `veh_ne_wn_base_034:1`**

- T=606のNode通過走査時点では対象Nodeへ未到着。`inlink.vehicles`には存在、inlink物理先頭、`in_target_incoming_before_attempt=False`
- current link: `north_east_od_to_northeast_intersection`、position x: 196.66666666666666
- live routeは未生成。**clearance**、容量、**entry space** の通過判定へはまだ進んでいない
- T=606中に対象Nodeへ到着、**T=607** に通過

**seller `veh_wn_en_base_042:2`**

- T=608に **clearance** 未充足、T=609に通過

実World内では、buyerのT=607通過後にclearance履歴が更新され、sellerがT=608にclearance未充足となった。ただし、この実World診断だけでは、CandidateでbuyerがT=606に通過しActualではT=607になった **根本原因** までは説明できなかった。

診断作成中の停止要因は **production異常ではなく診断wrapper**（`route_next_link` 未生成時の直接参照、wrapper signature不一致、hook対象Worldの限定不足）であった。修正後、simulationとruntime validationは正常完了した。

#### 19.16.4 Candidate／Actual paired trace（common origin・after_timestep）

| 項目 | 内容 |
|------|------|
| スクリプト | `research_scripts/diagnose_tvt_mp_four_cross_intersections_t600_candidate_actual_paired_trace.py` |
| 正式出力先 | `research_outputs/trial/..._t600_candidate_actual_paired_trace` |
| 旧出力（比較phase修正前） | `..._t600_candidate_actual_paired_trace_before_common_origin_phase_fix` |

旧出力のT=600 **before_node_passage** 差を正式なfirst divergenceとして **使用してはいけない**（**before_node_passage比較無効**）。Candidate側は実Worldコピー後の局所計算内処理、Actual側は全Link更新・全Node更新・先行 `northwest_intersection` のtransfer完了後であり、同じWorld.Tでも同じ処理時点ではなかった。

**修正後の正式比較phase**

1. **common origin** — Candidate: `real_world.copy()` 直後・**binding進路**適用前。Actual: T=600 driver入口・original driver呼出前。
2. **after_timestep** — Candidate: virtual timestepのadvanceとoutlink boundary完了後。Actual: real timestep全体完了後、次timestep driver入口で直前状態として保存。

**common origin** 確認: Vehicle 67、Node 1、Link 8、unexpected common origin difference **0件**。CandidateとActualのコピー開始状態は一致。

Candidate局所計算と実Worldでは、開始後の対象inlink上流端への新規流入などが異なり得る。これは **局所仮想計算** の設計上正常な差である。ただし、設計上正常であることと、後続の車列・容量・到着・通過時刻へ因果的に寄与し得ることは別である。設計上正常な差を、正常であるだけを理由に **Candidate予測誤差** の原因候補から機械的に除外してはならない。

#### 19.16.5 baseline passageとCandidate passageの混同訂正（`veh_ne_wn_base_032:1`）

先行Visit **`veh_ne_wn_base_032:1`** について、当初Candidate局所計算での通過T=601を **baseline passage T=601** と誤認した。これは誤りである（**baseline passageとCandidate passageの混同訂正**）。

T=600 baseline collectorの正式snapshot（短時間mode出力 `t600_baseline_target_snapshot.json` を正本）:

| field | 値 |
|-------|-----|
| vehicle_name | `veh_ne_wn_base_032` |
| visit_id | 1 |
| visit_key | `veh_ne_wn_base_032:1` |
| baseline_arrival_timestep | 595 |
| arrival_tiebreaker | 0.4269186398497614 |
| **baseline到着時進路** `route_next_link_name` | `northeast_intersection_to_northwest_intersection` |
| **baseline passage T=602** `baseline_passage_timestep` | 602 |
| **baseline物理通過時進路** `baseline_passage_route_next_link_name` | `northeast_intersection_to_southeast_intersection` |

正しい整理:

- baseline仮想Worldの到着時進路は **northwest**（**baseline到着時進路**）
- baseline仮想WorldはT=601の **route choice** でsoutheastへ変更
- baseline仮想WorldはT=602にsoutheast方向へ物理通過（**baseline物理通過時進路**）
- Candidate局所計算はbaseline物理通過時進路southeastを **binding進路** として引き継ぐ
- Candidate局所計算では **Candidate passage T=601** にsoutheast方向へ物理通過
- 実WorldはT=601までにsoutheastへ進路変更し、T=602にsoutheast方向へ物理通過

**baseline passage T=602** とActual passage T=602は、この先行Visitについて一致している。Candidate局所計算だけがT=601に1 timestep早く通過した。`veh_ne_wn_base_032:1` のbaseline passageとActual passageを不一致とみなす中間解釈は **訂正済み** とする。

#### 19.16.6 baseline route choice正式確認

| 項目 | 内容 |
|------|------|
| スクリプト | `research_scripts/diagnose_tvt_mp_four_cross_intersections_t600_baseline_actual_route_choice_trace.py` |
| 短時間mode | `--stop-after-t600-baseline` |
| 短時間mode出力先 | `research_outputs/trial/..._t600_baseline_route_choice_early_stop` |

baseline内の対象Visit **route choice**（`veh_ne_wn_base_032:1`）:

| world.T | route_next_link_before | route_next_link_after | route_changed |
|---------|------------------------|----------------------|---------------|
| 600 | northwest | northwest | False |
| 601 | northwest | southeast | True |

条件: specified routeなし、homogeneous_DUO、`hard_deterministic_mode=False`、`links_prefer`／`links_avoid`なし、4 outlinkのroute preferenceは空または0相当、normalized probability各0.25、uniform RNG selection。`W.rng`は各route choice呼出しで変化、`order_control_rng`は変化していない。

完全実行modeには baseline passage T=601 という誤った固定期待値が残っている（診断validationのみ、**production影響なし**）。短時間modeでは固定期待値を使わず正式snapshot取得まで **完了**。

#### 19.16.7 T=600 Candidate **進路先取り**誤差（**future route information**）

T=600 Candidate局所計算では、拘束Visitについて **baseline物理通過時進路** を局所計算開始時から **binding進路** として適用する。

先行Visit `veh_ne_wn_base_032:1`:

- baseline開始時／到着時進路: northwest
- baseline物理通過時進路: southeast（T=601 **route choice** で変更、T=602物理通過）

Candidate局所計算はsoutheastを開始時からbindingし、T=601に **entry space** が利用可能な状態で物理通過する。

baseline／Actualでは、T=601のNode通過走査時点ではnorthwest方向。northwest方向の **entry space** 不足（`veh_ne_ws_base_031` が入口、`entry_open=False`）によりT=601には通過できず、T=601中にsoutheastへ進路変更、T=602に通過する。

Candidate局所計算では、baselineで将来の物理通過時に使用する進路を開始時から固定したことで **進路変更を1 timestep先取り** した。この先行Visitの1 timestep差が **車列伝播** し、後続のCandidate／Actual passage差へ波及した。

| Visit | Candidate passage | Actual passage |
|-------|-------------------|----------------|
| `veh_ne_wn_base_032:1` | 601 | 602 |
| `veh_ne_ws_base_032:1` | 602 | 603 |
| `veh_ne_wn_base_033:1` | 603 | 604 |
| `veh_ne_ws_base_033:1` | 604 | 605 |
| buyer `veh_ne_wn_base_034:1` | 606 | 607 |
| seller `veh_wn_en_base_042:2` | 608 | 609 |

buyerのT=607通過後、sellerはT=608にclearance未充足、T=609に通過。このT=600事例では、**baseline物理通過時進路** の開始時適用がCandidate passageを **早める方向**へ作用した。

Actual側の入口空間不足だけをCandidate／Actual差の **唯一の根本原因** とみなす中間解釈は **使用してはいけない**（先取り誤差と車列伝播の方が本事例の確定原因である）。

#### 19.16.8 誤差の方向性（局所仮想計算の近似）

**binding進路**／**future route information** の近似は、コード構造上一方向にだけ作用するとは限らない。

- **早める方向**: baseline物理通過時進路の入口が早い時点でも開いている一方、到着時またはlive進路側は塞がっている → **進路先取り**
- **遅める方向**: live進路側は早く開いている一方、baseline物理通過時進路側は早い時点では塞がっている → 将来進路へ最初から拘束され待たされる

対象Visit自身の差は後続Vehicle・**clearance**・容量へ波及するため、取引全体への符号は単純ではない。今回の成立取引partyではActualが遅い方向だけが5件観測されたが、§19.16.1と同様、一般的な一方向バイアスとは断定しない。

#### 19.16.9 確定した設計判断（**現行方式維持**・**production変更なし**）

局所仮想計算を完全に正確にすることはできず、TVT-MP研究で構築した予測機構には複数の **Candidate予測誤差**（**局所仮想計算の誤差**）が不可避に含まれる。**baseline物理通過時進路** をCandidate局所計算開始時から **binding進路** として適用することで生じる **進路先取り** または進路固定誤差は、そのうちの一つと位置付ける。

この誤差を除去するには、baseline内の進路変更時刻・変更前後の全履歴・Node通過走査との前後関係・Candidate側での時刻同期再生・複数回進路変更の再生などが必要になる。しかし **進路変更履歴再生は実装しない** という現時点の方針である。追加すると実装・保存・計算負荷が増え、baselineとCandidateの交通状態が異なる中でbaseline時刻どおりに進路変更を再生するという **別種の人工的仮定** が入り、別の近似誤差を生む。

**採用する確定方針**

- **productionを変更しない**
- Candidate局所仮想計算の **現行方式維持**
- baseline物理通過時進路を開始時からbinding進路として適用する契約を維持
- baseline進路変更履歴の再生機構は追加しない
- 本現象を局所仮想計算の予測誤差要因として扱い、発生頻度・符号・差の大きさ・**車列伝播**・取引feasibility・支払・補償・満足度への影響を研究結果として分析・提示する

これは「誤差が存在しない」または「誤差が必ず小さい」とみなす判断ではない。完全再現のために実装を複雑化するより、現行機構の誤差を定量化して研究結果として示す方が現実的である、という判断である。

#### 19.16.10 診断中の訂正事項（中間解釈の禁止）

最終結論として **使用してはいけない** 誤った中間解釈:

- Candidate T=601通過をbaseline passage T=601とみなす
- `veh_ne_wn_base_032:1` のbaseline passageとActual passageを不一致とみなす
- Actual側の入口空間不足だけをCandidate／Actual差の根本原因とみなす
- T=600中に実Worldだけで対象inlink上流端へ流入したVehicleを「交差点通過Vehicle」と表現する
- 局所仮想計算の上流流入差を、設計上正常であることだけを理由に因果候補から除外する
- phaseの異なるT=600 before_node_passage差を正式first divergenceとみなす

正しい整理は §19.16.5〜§19.16.7 に記載。**正式比較は common origin と after_timestep で行う。**

#### 19.16.11 完了事項（本小節まで）

- T=189、217、241、275の同一inlink複数当事者取引の横並びレビュー
- T=275で `northwest_intersection` のA順位が1〜440で連続し、最終順位440が実通過Visit数440と一致することを確認
- **T=600** 取引の横並びレビュー
- T=600実World時系列診断
- T=600 Candidate／Actual paired trace、**common origin** 比較phaseの修正、Vehicle 67・Node 1・Link 8の一致確認
- T=600 baseline collector正式snapshot取得、**baseline到着時進路**と**baseline物理通過時進路**の分離確認
- Candidate局所計算の1 timestep **進路先取り**原因の確定
- **Candidate passage Actual passage 不一致** の全体集計（**847 Visit**、**842一致**、**5不一致**）
- **現行方式維持**の設計判断

T=619: §19.16.1のとおり、未確認へ戻さない。**T=661確認状況**: 横並び詳細は未完了（§19.16.1）。

#### 19.16.12 未完了事項

- baseline／Actual route choice診断の完全実行modeに残る誤った固定期待値601の整理（production影響なし。短時間modeによる正式snapshot取得は完了）
- **feasible not selected未完了** — 候補の抽出レビュー
- Candidate／Actual passage差5件について必要な範囲で分析結果を整理
- 今回追加した診断スクリプトのGit対象判断
- Git commit・push
- **nonparticipating車両20%を含む4交差点ネットワークtrial** の設計・実行・診断（次の主作業）

**T=661成立取引（未完了作業には含めない — 意図的に追加横並び検証しない判断）**

- T=661成立取引の **追加横並び検証は行わない**（検証済みとは記録しない。「検証しない」判断と「検証済み」を混同しない）
- T=661ではCandidate passageとActual passageが1 timestep異なるbuyer・sellerが確認されている
- T=661専用の正式横並びレビューを **実施済みとは扱わない**。T=661の差異原因は **未確定**（T=600の **進路先取り** 誤差をT=661へ自動一般化しない）
- 全体では **847 Visit** 中 **842一致**・**5不一致**であり、**T=600** では誤差機構を具体的に確認済み。全参加4交差点trialの検証は現時点で区切る
- 追加の個別原因分析より、**nonparticipating車両20%** を含む4交差点trialへ進むことを優先する
- 将来、研究結果の解釈上必要になった場合に限りT=661へ戻る

（production修正および進路変更履歴再生の実装は、本小節の **確定方針により実装しない** ため、未完了事項には含めない。）

#### 19.16.13 最新再開地点（作業順）

1. `ORDER_EXCHANGE_PROGRESS_3.md` へ、T=661追加検証を行わずnonparticipating車両20%の4交差点trialへ進む判断を別作業として反映する
2. 進捗メモの追記をTerminalで独立確認する
3. baseline／Actual route choice診断の完全実行modeに残る誤った固定期待値601を整理する
4. 今回追加した診断スクリプトのGit対象を整理する
5. 必要な文書・診断修正を完了してGit commit・pushする
6. nonparticipating車両20%を含む4交差点ネットワークtrialの既存仕様・スクリプト・出力要件を確認する
7. 既存のproductionと全参加trialを変更せず、nonparticipating 20% trialの実行準備へ進む
8. trial実行後、nonparticipatingを含む候補形成、取引成立、順位、予測対実績、外部効果を診断する
9. feasible not selected候補の抽出レビューとCandidate／Actual passage差5件の追加分析は、nonparticipating trialの検証優先度と合わせて再配置する

## 23. 4交差点nonparticipating 20％ trial・T=382取引の初回到着訂正、物理一致、通過差、および順位確定源確認完了（2026-10-26）

本節は、4つの十字路交差点を含む medium grid network の **nonparticipating 20% trial**（Vehicle 総数 600 台、participating 480 台、nonparticipating 120 台、nonparticipation seed 3）において、**T=382** の **northwest_intersection** で成立した **1 取引の 4 party** を対象に実施した一連の read-only 反証確認の **最新技術正本** である。production、既存 trial、全参加 trial は変更していない。診断スクリプトの追加と read-only hook による確認のみである。旧診断が報告していた Actual arrival 差は交通現象ではなく診断記録上の誤りであったこと、T=382 取引 4 party の Baseline 初回到着と Actual 初回到着の全件一致、nonparticipating Visit の Candidate／Actual passage 差 1 timestep の原因、後続 decision における新規 C 順位の正式確定源までを本節で確定する。

**検索語（本節）:** T=382、northwest_intersection、4交差点、nonparticipating 20％、初回Actual arrival、Actual arrival上書き、再登録、record_order_control_node_arrival、arrival_time、Baseline arrival、Candidate passage、Actual passage、first divergence、物理一致、T=402、一時skip、entry space、clearance、C順位183、Actual通過順位177、selected=False、Baseline fallback、leading nonparticipating、順位確定源、旧診断訂正、完了、再開地点。

### 23.1 対象 trial と対象取引

- **trial script:** `research_scripts/run_tvt_mp_four_cross_intersections_grid_medium_nonparticipating_20_trial.py`
- **scenario:** `tvt_mp_four_cross_intersections_grid_medium_nonparticipating_20_600_vehicle_eval_900`
- **既存 trial 出力 directory:** `research_outputs/trial/tvt_mp_four_cross_intersections_grid_medium_nonparticipating_20_600_vehicle_eval_900_timestep_seed_1_nonparticipation_seed_3_initial`
- **対象 decision:** T=382
- **対象 Node:** `northwest_intersection`

**対象 4 party:**

| # | Visit | role | formal inlink | assigned C rank |
|---:|---|---|---|---:|
| 1 | `veh_sw_nw_base_037:2` | seller | `southwest_intersection_to_northwest_intersection` | 175 |
| 2 | `veh_nw_sw_base_047:1` | seller | `north_west_od_to_northwest_intersection` | 177 |
| 3 | `veh_wn_se_base_024:1` | nonparticipating | `west_north_od_to_northwest_intersection` | 176 |
| 4 | `veh_en_sw_base_025:2` | buyer | `northeast_intersection_to_northwest_intersection` | 174 |

**T=382 selected Candidate:**

- selected=True
- selected_candidate_evaluation_index=2
- buyer=`veh_en_sw_base_025:2`

**T=382 で新規確定した Node 連続 C 順位:**

- `veh_en_sw_base_025:2` = C174
- `veh_sw_nw_base_037:2` = C175
- `veh_wn_se_base_024:1` = C176
- `veh_nw_sw_base_047:1` = C177

### 23.2 旧 Actual arrival 値の誤り

**旧診断:** `research_scripts/diagnose_tvt_mp_four_cross_intersections_nonparticipating_20_t382_rank_and_passage_trace.py`

旧診断が Actual arrival として表示していた値（**正式な初回 Actual arrival ではない**）:

| Visit | 旧診断の Actual arrival 列 |
|---|---:|
| `veh_sw_nw_base_037:2` | T=395 |
| `veh_nw_sw_base_047:1` | T=407 |
| `veh_wn_se_base_024:1` | T=403 |
| `veh_en_sw_base_025:2` | T=397 |

**原因:** production の `Vehicle.record_order_control_node_arrival()` は、同一 Visit について `current_visit["arrival_time"]` が `None` のときだけ初回到着時刻を設定する。以降の再呼出しでは production の `arrival_time` は初回値を維持する。旧 `rank_and_passage_trace` の wrapper は production 呼出し後に `GATE.actual_arrivals[(vehicle.name, visit_id)] = vehicle.W.T` と **無条件上書き** していたため、初回到着ではなく **最後に** `record_order_control_node_arrival()` が再呼出しされた timestep が旧診断の Actual arrival 列に残った。これは production の到着記録欠陥ではなく、**旧診断の観測・保存方法の欠陥** である。

旧診断スクリプトと旧出力は削除しない。上記 4 値を正式な Actual arrival として今後使用してはならない。

### 23.3 正式な初回 Actual arrival

新診断では、production 呼出し後の `current_visit["arrival_time"]` を読み、Node 名・Vehicle 名・Visit ID を key として **初回値だけ** を保存した。同一 Visit の後続再呼出しでは初回値を上書きせず、production の `arrival_time` が初回値を維持していることを検証した。

| Visit | Baseline arrival | 正式な初回 Actual arrival | Actual−Baseline |
|---|---:|---:|---:|
| `veh_sw_nw_base_037:2` | 388 | 388 | 0 |
| `veh_nw_sw_base_047:1` | 390 | 390 | 0 |
| `veh_wn_se_base_024:1` | 392 | 392 | 0 |
| `veh_en_sw_base_025:2` | 394 | 394 | 0 |

**到着メソッド呼出し監査:**

| Visit | 呼出し回数 | 初回記録 T | 後続再呼出し T |
|---|---:|---:|---|
| `veh_sw_nw_base_037:2` | 8 | 388 | 389〜395 |
| `veh_nw_sw_base_047:1` | 18 | 390 | 391〜407 |
| `veh_wn_se_base_024:1` | 12 | 392 | 393〜403 |
| `veh_en_sw_base_025:2` | 4 | 394 | 395〜397 |

全後続再呼出しで production `arrival_time` は初回値を維持した。旧診断で到着差とされた 7、17、11、3 timestep は **交通予測誤差ではない**。4 party すべてについて、T=382 baseline fork の Baseline arrival と Actual 実 World の正式な初回 arrival は一致した。

### 23.4 Baseline と Actual の物理状態比較

**比較した系列:**

1. T=382 baseline fork
2. Actual 実 World
3. Actual T=382〜407 の `northwest_intersection` で selected された Candidate の正式結果

**追跡 phase:** `common_origin`、`before_link_update`、`after_link_update`、`before_node_transfer`、`after_node_transfer`、`after_vehicle_update`、`after_timestep`

**対象 4 Vehicle の主な field:** `current_link_name`、`physical_index`、`leader_vehicle_name`、`follower_vehicle_name`、`position_x`、`speed_v`、`move_remain`、`x_next`、`in_incoming`、`route_next_link_name`

**対象 4 inlink の主な項目:** Vehicle 数、Vehicle 順、position 順、speed 順、cum departure、capacity out

**結果:**

- `t382_baseline_actual_first_differences.csv` はデータ行 0 件
- `t382_baseline_actual_front_vehicles.csv` はデータ行 0 件
- 対象 4 Vehicle について first divergence なし
- 対象 4 inlink についても比較可能範囲で差なし

**first divergence の定義:** 同一 timestep・同一 phase の Baseline と Actual について、対象 Vehicle または対象 inlink の物理状態が **最初に** 異なった時点と field。今回は first divergence は存在しなかった。

**結論:** T=382 から各対象 Visit の正式な初回 Node 到着まで、対象 Vehicle の inlink 上の物理進展について Baseline fork と Actual 実 World の差は確認されなかった。

### 23.5 T=392 後続 selected decision の位置付け

T=392 に `northwest_intersection` で別の selected Candidate が成立した。

- selected=True
- selected_candidate_evaluation_index=5
- buyers: `veh_wn_en_base_025:1`、`veh_nw_sw_base_048:1`、`veh_wn_se_base_025:1`

**T=392 で新規確定した C 順位:**

- `veh_wn_en_base_025:1` = C179
- `veh_nw_sw_base_048:1` = C180
- `veh_wn_se_base_025:1` = C181
- `veh_en_sw_base_026:2` = C182
- `veh_sw_nw_base_039:2` = C183
- `veh_sw_nw_base_040:2` = C184

処理順上、T=392 driver は T=392 の Link・Node・Vehicle 更新より **前** に実行される。対象 nonparticipating Visit `veh_wn_se_base_024:1` は、その後の T=392 内の走行処理で正式到着した。したがって **T=392 の後続 decision は、同 Visit の T=392 初回到着時刻を変えた原因ではない**。一方、T=392 decision で確定した C182〜C184 等は、その後の Node 通過走査へ影響し得る。この区別を維持する。

### 23.6 T=402〜404 の nonparticipating 通過差

**対象 nonparticipating Visit:** `veh_wn_se_base_024:1`（assigned C rank=176）

**正式時刻:**

- Baseline arrival=T=392
- Actual first arrival=T=392
- Baseline passage=T=404
- Candidate passage=T=403
- Actual passage=T=404

Candidate T=403 対 Actual T=404 の 1 timestep 差は、**到着予測差ではない**。

**T=402 の正式な C 順位走査:**

- **C176**（対象 nonparticipating Visit）: 到着済み、clearance 充足、outlink 入口空間不足、一時 skip
- **C177**: outlink 入口空間不足、一時 skip
- **C178**: T=400 に通過済み
- **C179〜C181**: T=402 時点の incoming snapshot に不在（未到着、物理通過走査対象外）
- **C182**: outlink 入口空間不足、一時 skip
- **C183** `veh_sw_nw_base_039:2`: 別 inlink から通過可能、T=402 に通過

**T=403:** 対象 nonparticipating Visit の entry space は利用可能だが clearance 未充足。TVT-MP 拘束順位列走査契約により、その時刻の対象 Node 通過処理を終了。対象 Visit は通過しない。

**T=404:** clearance 充足。対象 Visit が Actual 通過順位 178 で通過。

**結論:** Candidate／Actual passage 差 1 timestep は、到着誤差ではなく、T=402 の入口空間不足による一時 skip、別 inlink の C183 Visit 通過、その後の T=403 clearance 未充足によって発生した。

### 23.7 C 順位と Actual 通過順位の区別

**`veh_sw_nw_base_039:2`:**

- T=392 で新規確定
- assigned Node 連続 C 順位=**183**
- Actual Node 連続通過順位=**177**
- Actual passage=T=402

C 順位 183 と Actual 通過順位 177 は **異なる概念** である。C 順位は rank ledger 上で確認された拘束順位。Actual 通過順位は実 World で対象 Node を物理通過した順序。診断の `wrapped_move()` が通過時に保存した `assigned_rank` は Actual 通過順位ではなく、通過時点の rank ledger 上の C 順位である。`KNOWN_LATER_CONFIRMATIONS` では `veh_sw_nw_base_039:2` の `assigned_rank` を 177 ではなく **183** とする。

**`veh_wn_en_base_025:1`:**

- T=392 で新規確定
- assigned C 順位=179
- Actual passage=T=406

この Visit では C 順位と Actual 通過順位が偶然ともに 179 だが、**概念は同一ではない**。

### 23.8 selected=False の新規 C 順位確定源

T=382〜407 の `northwest_intersection` decision は **26 件**。selected Candidate が成立したのは T=382 と T=392 のみ。それ以外は selected=False。ただし **selected=False は「順位を何も確定しない」という意味ではない**。selected=False は、取引による順位変更案が採用されなかったことを意味する。

正式な診断により、次の 3 件の確定源を確認した。

| decision | Visit | 参加属性 | selected | assigned C | confirmation source | final_rank_status | finalization_source |
|---:|---|---|---|---:|---|---|---|
| T=390 | `veh_sw_nw_base_038:2` | participating | False | 178 | `baseline_fallback_final_rank` | `baseline_fallback_ranks` | `baseline` |
| T=404 | `veh_sw_nw_base_041:2` | participating | False | 185 | `baseline_fallback_final_rank` | `baseline_fallback_ranks` | `baseline` |
| T=406 | `veh_nw_sw_base_049:1` | nonparticipating | False | 186 | `leading_nonparticipating_confirmation` | （leading 列） | （leading 列） |

1〜2 は非技術的には、取引案は採用されなかったが Baseline 予測順で順位を確定した。3 は意思決定窓の先頭 nonparticipating Visit として先行確定された。T=390、T=404、T=406 のいずれも production の正式な順位確定経路と整合した。**既確定 Visit へ新しい C 順位を再付与した事例ではない**。

### 23.9 診断スクリプトと正式出力

**1.** `research_scripts/diagnose_tvt_mp_four_cross_intersections_nonparticipating_20_t382_baseline_actual_inlink_arrival_divergence.py`

- 主目的: T=382 baseline fork と Actual 実 World の物理比較、Actual 初回 arrival 記録、arrival 再登録監査、T=382〜407 selected Candidate 記録、driver 前後 rank ledger 差、first divergence、前方 Vehicle、新規 C 順位

**正式出力 directory:** `research_outputs/trial/tvt_mp_four_cross_intersections_grid_medium_nonparticipating_20_600_vehicle_eval_900_timestep_seed_1_nonparticipation_seed_3_t382_baseline_actual_inlink_arrival_divergence`

**出力ファイル:** `t382_actual_arrival_registration_calls.csv`、`t382_baseline_actual_arrival_divergence_summary.txt`、`t382_baseline_actual_first_differences.csv`、`t382_baseline_actual_front_vehicles.csv`、`t382_baseline_actual_target_inlink_snapshots.csv`、`t382_baseline_actual_target_inlink_vehicle_snapshots.csv`、`t382_baseline_actual_target_vehicle_snapshots.csv`、`t382_to_t407_newly_confirmed_ranks.csv`、`t382_to_t407_selected_candidate_parties.csv`、`t382_to_t407_selected_decisions.csv`、`manifest.json`

**主要行数:** arrival registration calls=42、first differences=0、front vehicles=0、target inlink snapshots=944、target inlink Vehicle snapshots=25,840、target Vehicle snapshots=944、newly confirmed ranks=13、selected Candidate parties=24、selected decisions=26

**2.** `research_scripts/diagnose_tvt_mp_four_cross_intersections_nonparticipating_20_rank_confirmation_sources.py`

- 主目的: selected=False で新規 C 順位を得た 3 Visit について、正式 upstream result object から確定源を判定

**正式出力 directory:** `research_outputs/trial/tvt_mp_four_cross_intersections_grid_medium_nonparticipating_20_600_vehicle_eval_900_timestep_seed_1_nonparticipation_seed_3_rank_confirmation_sources`

**出力:** `rank_confirmation_sources.csv`、`rank_confirmation_sources_summary.txt`、`manifest.json`

T=406 driver 完了後、対象 3 Visit を全件記録して早期終了した。

### 23.10 診断実装中に発見・修正した事項

production の問題と診断実装の問題を混同しない。今回、診断側で発見・修正した事項:

- selected party 全件保存の間接呼出しを static validation が認識しなかった
- `current_visit.get("arrival_time")` を Subscript 形式だけの static validation が認識しなかった
- `GATE.actual_arrivals` 等の `ast.Attribute` を `ast.Name` だけで検査していた
- dynamic arrival 情報 `GATE.party_arrival_by_vehicle` を `ast.Name` だけで検査していた
- C 順位 183 と Actual 通過順位 177 を混同した期待値
- `World.VEHICLES` 辞書を直接反復して Vehicle object と誤認した
- built-in `getattr` を `ast.Attribute` として検査した static validation 誤判定
- `wrapped_driver` 内の original driver 呼出しをコード上 1 か所へ統合

上記は新規診断または static validation の問題であり、production の交通処理異常ではない。

### 23.11 production 評価

今回の確認範囲で、production について次を確認した。

- Visit 単位の初回 `arrival_time` を正しく保存する
- 同一 Visit の再登録呼出しで `arrival_time` を変更しない
- T=382 baseline fork の arrival 予測が対象 4 Visit すべてで Actual 初回 arrival と一致
- selected Candidate による C 順位確定
- selected=False 時の Baseline fallback 順位確定
- leading nonparticipating 先行確定
- 既確定 C 順位を後続 decision で上書きしない
- 通常物理制約で一時 skip し、後続 Visit を試す
- clearance 未充足時にその timestep の Node 走査を終了する
- C 順位と Actual 通過順位を別管理する

今回の範囲では、production 変更が必要な欠陥は確認されなかった。

### 23.12 今回維持される取引評価

| Visit | role | Baseline passage | Candidate passage | Actual passage |
|---|---|---:|---:|---:|
| `veh_en_sw_base_025:2` | buyer | 408 | 398 | 398 |
| `veh_sw_nw_base_037:2` | seller | 396 | 396 | 396 |
| `veh_wn_se_base_024:1` | nonparticipating | 404 | 403 | 404 |
| `veh_nw_sw_base_047:1` | seller | 398 | 408 | 408 |

**解釈:** buyer は予測どおり 10 timestep 短縮。seller `veh_sw_nw_base_037:2` は遅延なし。seller `veh_nw_sw_base_047:1` は予測どおり 10 timestep 遅延。buyer と seller の Candidate passage は Actual passage と一致。buyer と seller は全員 satisfied。nonparticipating だけ Candidate T=403 に対して Actual T=404。nonparticipating の 1 timestep 差は到着差ではなく、到着後の物理通過過程による。既存の支払・補償・満足度評価は変更しない。

### 23.13 完了判断

今回の T=382 取引について、次を完了とする。

- 4 party 初回 arrival の正式確認
- 旧到着差の誤記録原因特定
- Baseline／Actual 物理比較
- first divergence 確認
- selected Candidate 記録
- 新規 C 順位記録
- T=402〜404 の nonparticipating 通過差確認
- C 順位と Actual 通過順位の区別
- selected=False での新規順位確定源確認
- production と診断問題の切り分け
- production 変更不要判断

今回の T=382 取引周辺の一連の確認は、現時点で **完了** とする。

### 23.14 未完了事項と次の作業

今回の T=382 取引確認そのものには未完了の技術確認を残さない。研究全体として次は別作業として残る。

- 旧 `rank_and_passage_trace.py` を Git 上で修正するか、歴史的診断として残し最新正本参照を付けるかの整理
- 今回追加した 2 診断スクリプトと正式出力の Git 対象判断
- 詳細設計メモと新しい進捗第 4 巻の保存
- commit・push
- 4 交差点 nonparticipating 20% trial に関する次の研究分析へ進むかの判断

進捗メモについては、`ORDER_EXCHANGE_PROGRESS_3.md` が 6,708 行に達しており、今回の確認完了を境界として `ORDER_EXCHANGE_PROGRESS_4.md` を新規作成する予定である。本作業では `ORDER_EXCHANGE_PROGRESS_3.md` も `ORDER_EXCHANGE_PROGRESS_4.md` も編集しない。

### 23.15 最新参照先と古い記録の扱い

第 5 巻内に、旧診断の T=395、T=407、T=403、T=397 を正式な Actual arrival として記載した箇所が **将来** 存在する場合は、古い本文を削除せず、当時の診断結果であること、同一 Visit 再登録時の無条件上書きによる値であり初回 Actual arrival ではなかったこと、最新正本として **本 §23** を参照することを追記する。本追記時点（2026-10-26）では、第 5 巻本文に上記 4 値を正式 arrival として記載した箇所は見当たらなかったため、既存節への個別訂正注記は追加していない。今回の追記以外の古い節を大規模に書換えない。

旧 `rank_and_passage_trace.py` の扱い、eval_1000 延長、成立取引全体の inlink・最大当事者・nonparticipating 構成、T=392 最大取引監査、T=392 buyer 到着差、T=457 の C 順位と Actual 通過順の逆転については、**§23.14 に列挙した未完了のうち該当する事項の後続状態を本 §24 に記録する**。§23.14 の文言は歴史的記録として残し、最新参照先は **本 §24**（とくに §24.2、§24.15、§24.17）とする。

## 24. 4交差点nonparticipating 20％ trialの成立取引構成、最大当事者取引、同一inlink、および物理通過順監査（2026-10-27）

### 24.1 検証目的と対象trial

- 対象は 4 交差点 nonparticipating 20% trial
- Vehicle 600 台
- participating 480 台
- nonparticipating 120 台
- 評価期間 T=0..899
- internal TSIZE=930
- traffic seed 0
- VOT seed 1
- nonparticipation seed 3
- 成立取引 228 件
- buyer Visit 263
- seller Visit 324
- nonparticipating Visit 39
- 成立取引 party 合計 626
- 今回の検証は production を変更せず、read-only 診断で実施した

今回の目的は、個別 T=382 取引だけでなく、成立取引全体の構成、正式 inlink、最大当事者取引、nonparticipating を含む特殊構成、および **C 順位**（assigned rank）と **Actual 通過順位**（actual node passage rank）の関係を確認することである。

### 24.2 旧T=382 rank-and-passage診断の修正

対象: `research_scripts/diagnose_tvt_mp_four_cross_intersections_nonparticipating_20_t382_rank_and_passage_trace.py`

- 旧診断は同一 Visit の arrival 再登録ごとに `World.T` で `GATE.actual_arrivals` を上書きしていた
- 修正版は production が保存した `current_visit["arrival_time"]` を **original method 呼出し後**に読む
- key 未登録時だけ初回値を保存
- 再登録時は上書きせず、production `arrival_time` が初回値を維持していることを照合
- T=382 対象 4 party の正式初回 Actual arrival:
  - `veh_sw_nw_base_037:2` = 388
  - `veh_nw_sw_base_047:1` = 390
  - `veh_wn_se_base_024:1` = 392
  - `veh_en_sw_base_025:2` = 394
- 旧値 395、407、403、397 は正式初回 arrival ではない
- static validation が `current_visit.get("arrival_time")` を誤認識した問題も修正した
- **runtime の `wrapped_arrival` 本体**と **static validation** を区別して記録する（到着記録の正本は runtime 修正、AST 検査の正本は static 修正）

### 24.3 eval_1000延長診断と全600台trip完了

- 元 trial の production や正式 trial は変更していない
- 診断専用 World だけを 100 timestep 延長
- diagnostic evaluation T=0..999
- internal TSIZE=1030
- simulation 後 World.T=1000
- 詳細な T=382 周辺 trace は T=382..408 のまま
- `completed_trip_count`=600
- `incomplete_vehicle_count`=0
- `incomplete_vehicle_names`=[]
- 元の eval_900 終了時に未完了だった 3 台も完走した
- 延長後も成立取引数等は eval_900 と同じだった:
  - transaction 228
  - buyer Visit 263
  - seller Visit 324
  - nonparticipating Visit 39
  - Candidate と Actual の両方を観測 626
  - passage 一致 611
  - passage 不一致 15
  - Actual passage 未観測 0
- T=900..999 に新しい成立取引は増えなかった
- 出力 directory 名を eval_1000 として eval_900 結果と区別した

対象出力 directory: `research_outputs/trial/tvt_mp_four_cross_intersections_grid_medium_nonparticipating_20_600_vehicle_eval_1000_timestep_seed_1_nonparticipation_seed_3_t382_rank_and_passage_trace`

### 24.4 成立取引228件の正式inlink全件診断

対象診断: `research_scripts/diagnose_tvt_mp_four_cross_intersections_nonparticipating_20_established_party_inlinks.py`

正式 inlink 取得元:

- selected Candidate の保存済み traffic observation record の `inlink_name`
- binding visit の `inlink_name`
- Vehicle 名、OD 名、現在 Link、終端状態から推測していない

確認値:

- 成立取引 228
- party 626
- buyer 263
- seller 324
- nonparticipating 39
- 複数 buyer 取引 32
- 複数 seller 取引 83
- nonparticipating 含有取引 37
- 最大当事者数 6
- 最大 6 当事者取引 1 件

同一 inlink 分類:

- 同一 inlink に複数 buyer がいる成立取引は 1 件
- 同一 inlink に複数 seller がいる成立取引は 2 件
- 重複を除く該当取引は T=226 と T=392 の 2 件
- buyer または seller と nonparticipating が同一 inlink にいる成立取引は 0 件
- buyer と nonparticipating 同一 inlink は 0 件
- seller と nonparticipating 同一 inlink は 0 件

正式出力 directory: `research_outputs/trial/tvt_mp_four_cross_intersections_grid_medium_nonparticipating_20_600_vehicle_eval_900_timestep_seed_1_nonparticipation_seed_3_established_party_inlinks`

### 24.5 最大6当事者取引T=392の構造

- T=392
- `northwest_intersection`
- selected Candidate evaluation index 5
- buyer 3
- seller 3
- nonparticipating 0
- trade scope 6

Baseline 局所順位順:

1. `veh_en_sw_base_026:2` seller
2. `veh_sw_nw_base_039:2` seller
3. `veh_sw_nw_base_040:2` seller
4. `veh_wn_en_base_025:1` buyer
5. `veh_nw_sw_base_048:1` buyer
6. `veh_wn_se_base_025:1` buyer

Candidate 局所順位順:

1. `veh_wn_en_base_025:1` buyer
2. `veh_nw_sw_base_048:1` buyer
3. `veh_wn_se_base_025:1` buyer
4. `veh_en_sw_base_026:2` seller
5. `veh_sw_nw_base_039:2` seller
6. `veh_sw_nw_base_040:2` seller

同一 inlink:

- seller `veh_sw_nw_base_039:2` と `veh_sw_nw_base_040:2`: `southwest_intersection_to_northwest_intersection`
- buyer `veh_wn_en_base_025:1` と `veh_wn_se_base_025:1`: `west_north_od_to_northwest_intersection`

Vehicle 名中の `wn_en` 等は OD 組合せを表し、走行中の正式 inlink を表すものではない。正式 inlink は selected Candidate の保存済み `inlink_name` を使う。

### 24.6 T=392最大取引の交通・順位横並び正本

| Visit | role | formal inlink | Baseline arrival | Actual first arrival | Baseline passage | Candidate passage | Actual passage | Baseline local rank | Candidate local rank | assigned C rank | Actual node passage rank |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `veh_en_sw_base_026:2` | seller | northeast_intersection_to_northwest_intersection | 398 | 398 | 412 | 420 | 420 | 1 | 4 | 182 | 186 |
| `veh_sw_nw_base_039:2` | seller | southwest_intersection_to_northwest_intersection | 400 | 400 | 402 | 402 | 402 | 2 | 5 | 183 | 177 |
| `veh_sw_nw_base_040:2` | seller | southwest_intersection_to_northwest_intersection | 402 | 402 | 406 | 410 | 410 | 3 | 6 | 184 | 181 |
| `veh_wn_en_base_025:1` | buyer | west_north_od_to_northwest_intersection | 404 | 404 | 410 | 406 | 406 | 4 | 1 | 179 | 179 |
| `veh_nw_sw_base_048:1` | buyer | north_west_od_to_northwest_intersection | 408 | 408 | 416 | 412 | 412 | 5 | 2 | 180 | 182 |
| `veh_wn_se_base_025:1` | buyer | west_north_od_to_northwest_intersection | 410 | 406 | 420 | 416 | 416 | 6 | 3 | 181 | 184 |

- Candidate passage と Actual passage は 6 台全件一致
- **C 順位**（assigned rank）と **Actual 通過順位**（actual node passage rank）は別概念
- C 順位差合計（rank difference total）は 0
- C 順位と Actual 通過順位の個別不一致だけで production 欠陥と判断しない

### 24.7 T=392最大取引の経済条件

| Visit | role | declared VOT | G_b / R_s | payment / compensation | realized gain | satisfaction |
|---|---|---:|---:|---:|---:|---|
| `veh_wn_en_base_025:1` | buyer | 0.18457821807591362 | G_b=0.7383128723036545 | payment=0.5223440098669386 | 0.21596886243671587 | satisfied |
| `veh_nw_sw_base_048:1` | buyer | 0.4697501221448203 | G_b=1.8790004885792813 | payment=1.3293614219186634 | 0.5496390666606179 | satisfied |
| `veh_wn_se_base_025:1` | buyer | 0.5177082253347336 | G_b=2.0708329013389344 | payment=1.4650796458075128 | 0.6057532555314216 | satisfied |
| `veh_en_sw_base_026:2` | seller | 0.18888373867285319 | R_s=1.5110699093828255 | compensation=1.5110699093828255 | 0 | satisfied |
| `veh_sw_nw_base_039:2` | seller | 1.7810814861898907 | R_s=0 | compensation=0 | 0 | satisfied |
| `veh_sw_nw_base_040:2` | seller | 0.45142879205257236 | R_s=1.8057151682102894 | compensation=1.8057151682102894 | 0 | satisfied |

取引全体:

- total_G=4.688146262221871
- total_R=3.316785077593115
- surplus=1.3713611846287557
- total official payment=3.3167850775931145
- total official compensation=3.316785077593115
- balance difference=-4.440892098500626e-16
- buyer satisfied 3、unsatisfied 0
- seller satisfied 3、unsatisfied 0
- buyer realized gain total=1.3713611846287552
- seller realized gain total=0

seller `veh_sw_nw_base_039:2` の R_s=0 は、申告 VOT が 0 だからではない。Baseline passage と Candidate passage がともに T=402 で、予測遅延が 0 timestep であるため R_s=0 である。nonparticipating の VOT 欄が空であることと混同しない。

保存済み正式値の範囲で矛盾は確認されなかった。production 全体の完全な正当性証明ではない。

対象診断: `research_scripts/diagnose_tvt_mp_four_cross_intersections_nonparticipating_20_t392_maximum_party_transaction_review.py`

### 24.8 T=392 buyer到着差の原因

対象: `veh_wn_se_base_025:1`

- Baseline arrival=410
- Actual first arrival=406
- Actual−Baseline=−4
- Baseline passage=420
- Candidate passage=416
- Actual passage=416

記録:

- Actual 406 は production `arrival_time` の初回値から取得したものであり、診断辞書の上書き値ではない
- Baseline 410 は T=392 collector snapshot と Baseline fork 内の到着観測の双方に基づく
- T=392 common origin で対象 Vehicle と対象 inlink `west_north_od_to_northwest_intersection` の物理状態は一致
- 最初の単純 field 差は assigned_rank だったが、これは物理状態差ではない
- Actual 実 World には選択された T=392 取引の C 順位 C179〜C184 が登録される
- 取引判断用 Baseline fork には、その取引結果を遡って登録しない
- T=392 時点では位置、速度、physical index（inlink の先頭は physical index 0、先頭から 2 台目は physical index 1）、leader、follower、車列順は一致
- 最初の確認済み物理差は T=406 の `after_node_transfer` phase

直接確認した時系列:

- 同一 inlink 前方 buyer `veh_wn_en_base_025:1`:
  - Baseline local rank 4、Candidate local rank 1
  - Baseline passage 410、Candidate passage 406、Actual passage 406
- Actual では前方 buyer が T=406 に通過
- 後続の `veh_wn_se_base_025:1` がその inlink の先頭（physical index 0）になり、T=406 に正式到着
- Baseline では前方 buyer が T=410 まで残るため、対象 buyer の arrival は T=410
- したがって、arrival 差は診断エラーではなく、同一 inlink 前方 buyer の取引による早期通過が後続 buyer の先頭化を早めた物理的効果である
- production arrival 記録欠陥ではない
- この確認範囲では production 変更不要

対象診断: `research_scripts/diagnose_tvt_mp_four_cross_intersections_nonparticipating_20_t392_veh_wn_se_base_025_arrival_divergence.py`

### 24.9 nonparticipatingを含む成立取引37件の構成監査

- nonparticipating を含む成立取引=37
- buyer または seller が欠ける成立取引=0
- buyer 0・seller あり・nonparticipating あり=0
- seller 0・buyer あり・nonparticipating あり=0
- buyer 0・seller 0・nonparticipating のみ=0
- 全 37 件で buyer 1 件以上かつ seller 1 件以上
- buyer と seller は必ずセットで存在する正式候補条件を全件で満たした
- production 候補形成のこの契約に矛盾なし

### 24.10 nonparticipating含有取引の最大当事者数

- nonparticipating を含む 37 件に限定した最大 trade scope=4
- 最大 4 当事者取引=13 件

構成別:

- B1・S2・N1 = 9 件
- B2・S1・N1 = 2 件（T=172 `northwest_intersection`、T=232 `northwest_intersection`）
- B1・S1・N2 = 2 件（T=150 `northwest_intersection`、T=457 `northwest_intersection`）

| T | Node | buyer数 | seller数 | nonparticipating数 |
|---:|---|---:|---:|---:|
| 64 | northeast_intersection | 1 | 2 | 1 |
| 64 | northwest_intersection | 1 | 2 | 1 |
| 124 | northeast_intersection | 1 | 2 | 1 |
| 133 | northwest_intersection | 1 | 2 | 1 |
| 150 | northwest_intersection | 1 | 1 | 2 |
| 172 | northwest_intersection | 2 | 1 | 1 |
| 183 | northeast_intersection | 1 | 2 | 1 |
| 232 | northwest_intersection | 2 | 1 | 1 |
| 364 | northwest_intersection | 1 | 2 | 1 |
| 382 | northwest_intersection | 1 | 2 | 1 |
| 420 | northwest_intersection | 1 | 2 | 1 |
| 457 | northwest_intersection | 1 | 1 | 2 |
| 683 | northwest_intersection | 1 | 2 | 1 |

### 24.11 B1・S1・N2のT=150取引

| Visit | role | formal inlink | Baseline passage | Candidate passage | Actual passage | Baseline local rank | Candidate local rank | assigned C rank | Actual node passage rank | 経済（該当時） |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| `veh_wn_en_base_010:1` | seller | west_north_od_to_northwest_intersection | 164 | 169 | 169 | 1 | 4 | 73 | 73 | declared VOT 0.03636473732976284; R_s=0.1818236866488142; compensation 同額; satisfied |
| `veh_sw_nw_base_014:2` | nonparticipating | southwest_intersection_to_northwest_intersection | 166 | 165 | 165 | 2 | 2 | 71 | 71 | — |
| `veh_en_sw_base_010:2` | nonparticipating | northeast_intersection_to_northwest_intersection | 168 | 167 | 167 | 3 | 3 | 72 | 72 | — |
| `veh_nw_sw_base_022:1` | buyer | north_west_od_to_northwest_intersection | 170 | 163 | 163 | 4 | 1 | 70 | 70 | declared VOT 0.25825455928608954; G_b=1.8077819150026269; payment=0.1818236866488142; realized gain=1.6259582283538125; satisfied |

取引全体: Candidate／Actual passage 全 4 件一致。2 nonparticipating の局所順位維持。C 順位と Actual 順位全 4 件一致。payment と compensation 一致。buyer、seller とも satisfied。rank difference total=0。

### 24.12 B1・S1・N2のT=457取引

| Visit | role | formal inlink | Baseline passage | Candidate passage | Actual passage | Baseline local rank | Candidate local rank | assigned C rank | Actual node passage rank | 経済（該当時） |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| `veh_wn_se_base_029:1` | seller | west_north_od_to_northwest_intersection | 471 | 477 | 477 | 1 | 4 | 215 | 215 | R_s=1.3473322342780971; satisfied |
| `veh_nw_sw_pulse_004:1` | nonparticipating | north_west_od_to_northwest_intersection | 475 | 475 | 475 | 2 | 2 | 213 | 214 | — |
| `veh_sw_nw_base_050:2` | nonparticipating | southwest_intersection_to_northwest_intersection | 473 | 472 | 472 | 3 | 3 | 214 | 213 | — |
| `veh_ne_ws_base_012:2` | buyer | northeast_intersection_to_northwest_intersection | 477 | 470 | 470 | 4 | 1 | 212 | 212 | G_b=8.06619113354825; payment=1.3473322342780971; realized gain=6.718858899270153; satisfied |

取引全体: Candidate／Actual passage 全 4 件一致。2 nonparticipating の取引内局所順位は維持。2 nonparticipating の Actual 通過順だけが C 順位と逆（C213 が Actual 214、C214 が Actual 213）。rank difference は +1 と −1 で相殺し rank difference total=0。payment と compensation 一致。buyer、seller とも satisfied。

### 24.13 T=457のC213／C214通過順逆転の正式理由

対象診断: `research_scripts/diagnose_tvt_mp_four_cross_intersections_nonparticipating_20_t457_nonparticipating_passage_order_trace.py`

対象 nonparticipating:

- C213 `veh_nw_sw_pulse_004:1`（assigned C rank 213、Actual node passage rank 214、Candidate／Actual passage T=475）
- C214 `veh_sw_nw_base_050:2`（assigned C rank 214、Actual node passage rank 213、Candidate／Actual passage T=472）

正式時系列（timestep を省略して理由を混同しない）:

**T=472**

- C213 を先に判定
- Candidate 判定=`outlink_entry_space_unavailable`（進路先 Link 入口空間不足／outlink entry space unavailable）
- Actual 判定=`outlink_entry_space_unavailable`
- clearance 未充足ではない。通常物理制約による一時 skip
- Node 走査は終了しない
- 後続 C214 へ走査継続
- C214 は Candidate／Actual 双方で passed
- C214 が T=472 に通過。Actual node passage rank=213

**T=473**

- C213 は Candidate／Actual 双方で `clearance_not_satisfied`
- この T=473 の Node 走査は終了する
- **T=472 の通過順逆転を発生させた理由ではない**（T=472 では clearance 未充足ではなく入口空間不足の一時 skip だった）

**T=474**

- C213 は Candidate／Actual 双方で `outlink_entry_space_unavailable`（通常物理制約による一時 skip）

**T=475**

- C213 は Candidate／Actual 双方で passed
- C213 が T=475 に通過。Actual node passage rank=214

重要な解釈:

- **C 順位**は拘束された走査優先順位である
- **Actual node passage rank**は実際の物理通過順である
- C 順位は、通常物理制約を無視して強制通過させる順位ではない
- C213 は先に判定されたが、T=472 に進路先 Link 入口空間不足（outlink entry space unavailable）で一時 skip された
- C214 は通過可能だったため後続試行で先に通過した
- Candidate 局所仮想計算と Actual 実 World が T=472〜475 の各時刻で同じ正式判定となった
- そのため C 順位と Actual 通過順位は逆転した一方、Candidate passage と Actual passage は全 4 party で一致した
- 設計どおりの挙動であり、今回の確認範囲では production 欠陥は確認されなかった
- ある条件を外した場合の反実仮想は未証明

### 24.14 production評価

今回の全確認をまとめる。

確認済み:

- 初回 Actual arrival 保存
- 再登録時の上書き防止
- eval_1000 で全 600 台完走
- 成立取引 228 件・party 626 件の正式 inlink 取得
- 正式 candidate 形成で buyer と seller が全成立取引に存在
- nonparticipating 含有 37 件でも buyer と seller の必須条件を全件充足
- selected Candidate の最大 6 当事者取引
- 同一 inlink 複数 buyer／seller
- buyer／seller と nonparticipating の同一 inlink 共存 0 件
- C 順位と Actual 通過順位の区別
- 通常物理制約で一時 skip し後続 Visit を試す契約
- clearance 未充足で当該 timestep の Node 走査終了
- Candidate 局所仮想計算と Actual 実 World の判定一致事例（T=457 等）
- 支払・補償の収支一致
- buyer／seller 満足度

今回の確認範囲では production 変更が必要な欠陥は確認されなかった。

ただし:

- 全 production の完全な正当性証明ではない
- 反実仮想を実行していない因果は断定しない
- 保存済み正式値と診断範囲に基づく評価である

### 24.15 新規・修正診断

| # | スクリプト | 目的 | 実行確認 |
|---:|---|---|---|
| 1 | `research_scripts/diagnose_tvt_mp_four_cross_intersections_nonparticipating_20_t382_rank_and_passage_trace.py` | 初回 Actual arrival 修正、eval_1000 延長、全 600 台完走、T=382 rank／passage trace | py_compile 成功、static contract ok、simulation 正常完了、output directory 作成成功 |
| 2 | `research_scripts/diagnose_tvt_mp_four_cross_intersections_nonparticipating_20_established_party_inlinks.py` | 成立取引 228 件・party 626 件の正式 inlink と same-inlink 分類 | 同左 |
| 3 | `research_scripts/diagnose_tvt_mp_four_cross_intersections_nonparticipating_20_t392_maximum_party_transaction_review.py` | 最大 6 当事者取引の交通・順位・経済横並び監査 | 同左 |
| 4 | `research_scripts/diagnose_tvt_mp_four_cross_intersections_nonparticipating_20_t392_veh_wn_se_base_025_arrival_divergence.py` | T=392 buyer の Baseline arrival 410／Actual arrival 406 の物理原因追跡 | 同左 |
| 5 | `research_scripts/diagnose_tvt_mp_four_cross_intersections_nonparticipating_20_t457_nonparticipating_passage_order_trace.py` | T=457 の C213／C214 通過順逆転と Candidate／Actual 判定一致の正式確認 | 同左 |

### 24.16 Git対象と未完了事項

現時点で確定していること:

- 上記 5 診断は今回作業に直接関係する未追跡ファイル
- research_outputs は Git 管理済みファイルが 0 件という既存確認がある
- diagnostic output は再生成可能であり、現時点では Git 対象外候補
- `diagnostics/order_control.zip` は既存未追跡で今回対象外
- single intersection／two intersections 関連未追跡スクリプトは今回対象外
- Git の最終採否、stage、commit、push はまだ行っていない
- Git 操作は利用者が Terminal で実行する
- メモを含む commit 名には `document` を含める

完了済み（文書・検証の一部）:

- `ORDER_EXCHANGE_TIME_VALUE_TRANSACTION_DESIGN_NOTES_5.md` への §24 追記完了
- `ORDER_EXCHANGE_PROGRESS_4.md` への §7〜§9 追記完了
- 今回対象 5 診断の py_compile 一括再確認: 完了（すべて成功）
- 今回対象 5 診断の static validation 一括再確認: 完了（5 本すべて `static contract ok`）
- 2 メモの記載内容の独立確認および発見事項の修正: 完了
  - 詳細設計第 5 巻 §24 と進捗第 4 巻 §7〜§9 を Terminal で独立確認
  - §24.10 の T=382 構成を B1・S2・N1 へ訂正
  - §24.16 の古い状態記述と重複項目を修正
  - 進捗第 4 巻の診断本数と Git 候補を今回の 5 診断＋2 メモへ訂正
  - T=472 の入口空間不足と T=473 の clearance 未充足が明確に区別されていることを確認

未完了:

- 5 診断の最終 Git 採否
- research_outputs を Git 対象外とする最終確認
- Git 差分と status の確認
- 対象 7 ファイルだけの stage（5 診断＋2 メモ）
- staged diff の確認
- commit
- commit 後の status と最新 commit 確認
- 別指示で push
- push 後の status と最新 commit 確認

### 24.17 最新参照先と古い記録

- T=382 初回 arrival の最新正本は §23 と本 §24.2
- 成立取引全体の正式 inlink・最大当事者・nonparticipating 構成の最新正本は本 §24
- T=392 arrival 差の最新正本は §24.8
- T=457 C 順位／Actual 順位逆転の最新正本は §24.13
- 古い出力や旧診断の値を削除せず、必要に応じて当時の診断結果であることと最新参照先を追記する
- Vehicle 名中の `wn_en` 等は OD 組合せを表し、走行中の正式 inlink を表すものではない
- 正式 inlink は selected Candidate の保存済み `inlink_name` を使う

### 24.18 完了判断と次の作業

完了とする技術確認:

- T=382 旧診断の初回 arrival 修正
- eval_1000 全車完走
- 成立取引全件の inlink 分類
- 最大 6 当事者取引監査
- T=392 arrival 差原因
- nonparticipating 含有取引の buyer／seller 必須条件
- 同一 inlink participant＋nonparticipating 0 件
- nonparticipating 含有最大 4 当事者取引 13 件
- T=150／T=457 の B1・S1・N2 確認
- T=457 通過順逆転原因

次作業:

1. `git status` と差分を確認する
2. research_outputs を Git 対象外とする最終確認を行う
3. 今回対象 7 ファイルだけを Git 対象として選別する（5 診断＋2 メモ）
4. `research_outputs`、`diagnostics/order_control.zip`、single intersection／two intersections 関連未追跡ファイルを stage しない
5. 対象 7 ファイルだけを stage する
6. `git diff --cached` で staged 内容を確認する
7. `document` を含む commit 名を確定する
8. commit する
9. commit 後の status と最新 commit を確認する
10. 別指示で push する
11. push 後の status と最新 commit を確認する
12. その後、次の研究分析テーマを決める

研究分析上の次テーマは、上記 Git 完了後に決める。今回完了した確認を、明確な新証拠なしに未完了へ戻さない。

## 25. N=5 Candidate Visit数上限trialの実作動検証、T=392取引差、C184／C185連続性、および対象inlink未進入Visitの扱い（2026-10-28）

本節は、**Candidate Visit数上限**を **N=10** から **N=5**（**trade_scope上限**）へ切り替えた独立 **N=5** trial について、正式object・正式CSV・診断出力に基づく技術正本を記す。推測と診断実装の修正は区別する。**production** および既存 **N=10** trial・既存出力は変更していない。**research_outputs** は再生成可能な診断出力であり、現時点の Git 対象とは確定していない。診断スクリプトの Git 採否も未確定である。

### 25.1 検証目的と変更範囲

- 既存 production、既存 N=10 trial、既存 N=10 出力を変更せず、同じ 600 台、同じ network、同じ seed、同じ nonparticipation seed、同じ評価条件で **Candidate Visit数上限** だけを **N=5** へ変更した独立 trial を作成した。
- 目的は、N=10 の T=392 **最大6当事者取引** が N=5 で消えるか、全成立取引が 5 当事者以下になるか、**N=5** 境界事例、**上限外Visit** の後続順位処理、buyer・seller 必須条件、C 順位連続性を確認することだった。
- N=5 包括 trial は既に全 600 台完走済みであり、今回の追加診断は T=392、T=401、T=404、T=407 周辺の因果関係を深掘りした。
- **production 変更は行っていない。**

### 25.2 N=5 trialの独立性と基本条件

| 項目 | 値 |
|------|-----|
| scenario | `tvt_mp_four_cross_intersections_grid_medium_nonparticipating_20_candidate_limit_5_600_vehicle_eval_900` |
| 車両数 | 600 |
| simulation duration | 930 |
| evaluation end | 899 |
| max Candidate Visit count | **N=5** |
| nonparticipating | 20% |
| seed | 1 |
| nonparticipation seed | 3 |

- 既存 **N=10** trial との差は **Candidate Visit数上限** のみである。
- N=5 trial の production 相当出力は既存の T=900 正式 CSV として保存済みである（正式object）。
- 専用診断の simulation 終了時刻（診断ごとに別 output directory、既存出力は上書きしない）:
  - T=392 最大当事者取引レビュー: T=430 まで
  - C184／C185 順位ギャップ: T=404 まで
  - T=392／T=401 物理順（C184）: T=401 まで
  - `veh_sw_nw_base_041` 実World所在: T=407 まで（Actual northwest **arrival** 観測のため）

### 25.3 T=392におけるP−1上限前6 Visits

**P−1適格列**（Baseline local rank 順）の上限前 6 件。`candidate_visits` は先頭 5 件のみ。**6 件目は正式に Candidate外（上限）。**

| # | VisitKey | formal inlink | Baseline arrival | Baseline passage | N=5 Candidate | selected role | Cand. local rank | Cand. passage | Actual arrival | Actual passage | Node C rank | C rank 確定 |
|---|----------|---------------|------------------|------------------|---------------|---------------|------------------|---------------|----------------|----------------|-------------|-------------|
| 1 | veh_en_sw_base_026:2 | northeast_intersection_to_northwest_intersection | 398 | 412 | 内 | seller | 2 | 416 | 398 | 416 | 180 | T=392 selected Candidate |
| 2 | veh_sw_nw_base_039:2 | southwest_intersection_to_northwest_intersection | 400 | 402 | 内 | seller | 3 | 402 | 400 | 402 | 181 | T=392 selected Candidate |
| 3 | veh_sw_nw_base_040:2 | southwest_intersection_to_northwest_intersection | 402 | 406 | 内 | seller | 4 | 406 | 402 | 406 | 182 | T=392 selected Candidate |
| 4 | veh_wn_en_base_025:1 | west_north_od_to_northwest_intersection | 404 | 410 | 内 | seller | 5 | 410 | 404 | 410 | 183 | T=392 selected Candidate |
| 5 | veh_nw_sw_base_048:1 | north_west_od_to_northwest_intersection | 408 | 416 | 内 | buyer | 1 | 412 | 408 | 412 | 179 | T=392 selected Candidate |
| 6 | veh_wn_se_base_025:1 | west_north_od_to_northwest_intersection | 410 | 420 | **上限外** | Candidate対象外 | 対象外 | 対象外 | 410 | 420 | T=392 なし → **185** | T=404 初回、source **baseline** / **baseline_fallback_ranks** |

- 上限前 P−1 適格件数は **6 件**。
- N=5 **selected trade scope** は buyer 1、seller 4、nonparticipating 0 の 5 当事者。
- buyer・seller 双方が存在する正式 Candidate である。

### 25.4 N=10とN=5のselected取引比較

**N=10** T=392 selected 取引（§24 正本、正式 CSV）:

- evaluation index **5**、**6 当事者**
- buyer: veh_wn_en_base_025:1, veh_nw_sw_base_048:1, veh_wn_se_base_025:1
- seller: veh_en_sw_base_026:2, veh_sw_nw_base_039:2, veh_sw_nw_base_040:2
- Candidate 順位: 1 veh_wn_en_base_025:1, 2 veh_nw_sw_base_048:1, 3 veh_wn_se_base_025:1, 4 veh_en_sw_base_026:2, 5 veh_sw_nw_base_039:2, 6 veh_sw_nw_base_040:2
- total_G = 4.6881462622218702, total_R = 3.3167850775931149, surplus = 1.3713611846287553

**N=5** T=392 selected 取引（正式 CSV）:

- evaluation index **2**、**5 当事者**
- buyer: veh_nw_sw_base_048:1
- seller: veh_en_sw_base_026:2, veh_sw_nw_base_039:2, veh_sw_nw_base_040:2, veh_wn_en_base_025:1
- Candidate 順位: 1 veh_nw_sw_base_048:1, 2 veh_en_sw_base_026:2, 3 veh_sw_nw_base_039:2, 4 veh_sw_nw_base_040:2, 5 veh_wn_en_base_025:1
- total_G = 1.8790004885792813, total_R = 0.7555349546914127, surplus = 1.1234655338878686

差:

- N=10 surplus − N=5 surplus = **0.2478956507408867**
- N=10 surplus / N=5 surplus ≈ **1.2206526531**（N=10 の余剰は N=5 より約 **22.1%** 大きい）
- N=5 でも正の余剰を持つ **別の 5 当事者取引** が成立した。

`veh_sw_nw_base_039:2` と `veh_sw_nw_base_040:2` は **N=5 でも N=10 でも seller**（buyer ではない）。N=5 では両車の Candidate passage は Baseline passage と同じ（039: 402→402、040: 406→406）。

### 25.5 N=5 selected取引の経済評価

**buyer** veh_nw_sw_base_048:1: Baseline passage 416, Candidate passage 412, predicted saving 4 timestep, declared VOT/s 0.4697501221448203, **G_b = 1.8790004885792813**

**seller** veh_en_sw_base_026:2: 412→416, delay 4, VOT/s 0.18888373867285319, **R_s = 0.7555349546914127**

**seller** veh_sw_nw_base_039:2: 402→402, delay 0, **R_s = 0.0**

**seller** veh_sw_nw_base_040:2: 406→406, delay 0, **R_s = 0.0**

**seller** veh_wn_en_base_025:1: 410→410, delay 0, **R_s = 0.0**

selected 取引: total_G = 1.8790004885792813, total_R = 0.7555349546914127, surplus = **1.1234655338878686**（payment balance 満足）。Actual 観測済み当事者 5 件。selected Candidate の C 順位は **C179〜C183**。

### 25.6 N=5 considered Candidatesとselected Candidateの最大余剰

- T=392、northwest_intersection の N=5 **considered Candidate** は **11 件**（診断・正式object）。
- selected Candidate は evaluation index **2**、余剰 **1.1234655338878685** 前後。
- 経済的に feasible な別 Candidate（index **3**）の余剰は約 **0.0560632380**。
- selected index 2 は **feasible Candidate 中で厳密に最大** の余剰。
- ただし「全不成立 Candidate より余剰が厳密に大きい」は成立しない: index 6、10、11 にも同程度の余剰 **1.1234655338878685** 前後があるが、**buyer_nonpositive_value** 等により **feasible ではない**。
- 正確な結論: **selected Candidate は feasible Candidate の中で一意に最大余剰**（全 Candidate 中の最大余剰値への「並び」はあるが feasible ではない）。

不成立例（診断正本）:

- **A** index 1: buyer のみ veh_wn_en_base_025:1、seller 3、total_G = 0.7383128723036545, total_R = 1.8057151682102894, surplus = **-1.0674022959066349**、reason **total_buyer_value_below_required_compensation**（seller veh_sw_nw_base_040:2 の遅延が大きい）。
- **B** index 8: buyer 2（veh_sw_nw_base_039:2, veh_sw_nw_base_040:2）、seller 1、順位上前進するが passage 同じ、G_b = 0、R_s = 0、**buyer_nonpositive_value** で不成立。

### 25.7 上限外Visit veh_wn_se_base_025:1 の後続順位確定

当初仮説（推測）: T=393 以降 **selected Candidate buyer** となり **C184** を譲り **C185** になった。

**正式検証結果（反証）:**

- T=393〜404 に **selected Candidate buyer ではない**（診断: rank gap / maximum party review）。
- **`veh_wn_se_base_025:1` は T=393〜404 に selected Candidate の当事者でもなかった**（buyer に限らない）。
- **selected role は観測されていない**。
- この Visit が **seller** または **nonparticipating** として selected Candidate へ参加した事実もない。
- したがって、後続 **selected 取引** の当事者として順位を譲ったという説明は成立しない。
- T=404 に **right-of-entry**、**selected Candidate なし**、**baseline fallback** で **C185**。
- **C184** と **C185** は同一 decision ではない。

当初仮説が反証された理由は、T=404 まで **buyer ではなかった**ことに加え、**selected Candidate 当事者自体でなかった**こと（seller／nonparticipating としての selected 参加もない）まで含む。C184 は別 Visit（§25.8）が別 decision で取得したものであり、本 Visit が selected 取引の当事者として順位を後続へ譲った因果はない。

**C185** veh_wn_se_base_025:1: 初回 T=404、official source **baseline_fallback**、finalization_source **baseline**、final_rank_status **baseline_fallback_ranks**、T=404 final local rank 1、formal route next link northwest_intersection_to_southwest_intersection（baseline_physical_passage_route）、T=404 Baseline arrival 410 / passage 420、formal inlink west_north_od_to_northwest_intersection。

### 25.8 C184取得Visitの特定

- **C184** 取得 Visit: **veh_sw_nw_base_041:2**、初回 **T=401**、source **baseline_fallback**、finalization_source **baseline**、final_rank_status **baseline_fallback_ranks**。
- **C185** は **T=404**（別 decision）。Node 単位の C 順位に欠番なし。

T=401 Candidate Visits 正式順: 1 veh_sw_nw_base_041:2, 2 veh_wn_se_base_025:1, 3 veh_nw_sw_base_049:1。

T=401: **right-of-entry** = veh_sw_nw_base_041:2、selected Candidate なし、driver 前 undetermined → driver 後 **C184**；veh_wn_se_base_025:1 は T=401 終了後も未確定（**baseline fallback** で ROE 側のみ確定）。

### 25.9 veh_sw_nw_base_041:2のT=392実World所在

**T=392 driver 直前実World**（診断 `..._veh_sw_nw_base_041_real_world_location` 正本）:

- Vehicle veh_sw_nw_base_041、vehicle ID **407**
- current Link: **south_west_od_to_southwest_intersection**（start **south_west_od**、end **southwest_intersection**）
- physical index **1**、vehicle count **20**、x **195.0**、speed **0.0**
- leader veh_sw_es_base_041、follower veh_sw_es_base_042
- current Visit Node **southwest_intersection**、Visit ID **1**（**Northwest 向けではない**）
- current Visit inlink: south_west_od_to_southwest_intersection、earliest arrival **282**
- Northwest rank ledger: **absent**、C 順位なし
- link_position_class: **B_upstream_to_target_inlink_start**（対象 inlink へ正式接続可能）

**T=392 formal snapshot**（fork_result / collector）:

- Visit **veh_sw_nw_base_041:2** は Vehicle 上未登録
- collector に Vehicle 名なし、VisitKey なし、inlink physical order なし、**candidate_visits** なし
- **Candidate外** 直接理由: **not_in_snapshot_fixed_visit_set**（**snapshot固定Visit集合** 外）

T=392 対象 inlink `southwest_intersection_to_northwest_intersection` の physical order（正式）: veh_sw_nw_base_037:2, veh_sw_nw_base_038:2, veh_sw_nw_base_039:2, veh_sw_nw_base_040:2。**041:2 は未存在**のため、T=392 で 039／040 の「後方」は断定しない。

**Link 遷移**: T=397 driver 前に対象 inlink 上で初確認。before south_west_od_to_southwest_intersection → after southwest_intersection_to_northwest_intersection、continuous **True**、進入時 Visit Node **northwest_intersection**、Visit ID **2**。

**T=401 formal**: inlink 上記、physical index **2**、前方 039:2・040:2、Baseline arrival **407**、passage **414**、ROE **True**、Cand. local rank **1**、driver 後 **C184**。

**Actual arrival T=407**（hook 正本）、current Link 対象 inlink、Visit northwest ID 2。**T=401 Baseline arrival 407 と一致。**

**因果（正式objectの整合）:**

- T=392 は Southwest 向け Visit 1 の途中で **Northwest 向け Visit 2 未登録** → **snapshot固定Visit集合**・Baseline 予測対象外（予測の見落としではない）。
- T=397 までに対象 inlink 進入・Visit 2 登録。
- T=401 Baseline arrival **407**、B（veh_wn_se_base_025:1）Baseline **410** より早く **right-of-entry** → **C184**；B は T=404 に **C185**。

### 25.10 対象inlink未進入将来VisitをCandidateへ含めない理由

研究上の位置付け（利用者確定、**production 変更なし**）:

- 意思決定時点で **対象inlink未進入** の **将来Visit** を Candidate 形成に含めない。
- 将来その inlink へ進入するとは限らず、進路は対象 Node 到達まで未確定の場合がある。TVT・他 Node 順位で進入時刻も変わり得る。
- 未進入 **将来Visit** を候補化すると、未確定進路・進入時刻に依存した順位取引となり、局所仮想計算の不確実性と計算量が増える。
- **snapshot固定Visit集合** に載り、対象 inlink 物理順へ登録可能な Visit だけを対象とする現行方式を維持する（コード欠陥ではなく局所化）。
- このため T=392 未登録の A が後続 decision で B より先に C 順位を得ることはあり得る。Node 単位 C 順位は decision をまたいで連続する。

### 25.11 N=5検証のproduction評価

- **Candidate Visit数上限 N=5** は実作動した（6 件目は **Candidate外**、先頭 5 件のみ `candidate_visits`）。
- **上限外Visit** は消失せず後続で評価・確定（例: veh_wn_se_base_025:1 → **C185**）。
- C179〜C183 の後 **C184**（veh_sw_nw_base_041:2）、**C185**（上限外 Visit）。上書き・重複・欠番なし。
- buyer≥1、seller≥1 の正式 Candidate 維持。buyer のみ seller なしの成立 Candidate は確認されず。成立取引は最大 5 当事者。
- **production 変更は不要。N=5 trial は上限 N の実作動検証として成功。**

### 25.12 新規診断と診断実装上の修正事項

| スクリプト | 役割 |
|-----------|------|
| `research_scripts/run_tvt_mp_four_cross_intersections_grid_medium_nonparticipating_20_candidate_limit_5_trial.py` | N=5 包括 trial |
| `research_scripts/diagnose_tvt_mp_four_cross_intersections_nonparticipating_20_candidate_limit_5_t392_maximum_party_transaction_review.py` | T=392 最大当事者・considered / selected・T=430 |
| `research_scripts/diagnose_tvt_mp_four_cross_intersections_nonparticipating_20_candidate_limit_5_t404_c184_c185_rank_gap.py` | C184／C185 イベント・source 分類・T=404 |
| `research_scripts/diagnose_tvt_mp_four_cross_intersections_nonparticipating_20_candidate_limit_5_t392_t401_c184_physical_order.py` | T=392／T=401 inlink 物理順・P−1・仮説 |
| `research_scripts/diagnose_tvt_mp_four_cross_intersections_nonparticipating_20_candidate_limit_5_t392_veh_sw_nw_base_041_real_world_location.py` | T=392 実World・Link 遷移・T=407 Actual arrival |

診断側修正（**production 欠陥ではない**）:

- driver **後** rank state で P−1 列を復元 → T=392 確定 5 件除外の誤り → **driver 前** rank membership snapshot
- T=430 停止と research output API 非呼出し → 既存 T=900 正式 CSV との read-only 結合
- 正式 CSV の role 別空欄を None 扱い
- C184/C185: BASELINE + selected_candidate_ranks vs **baseline_fallback_ranks** 区別
- 物理順診断: mutable rank state 廃止、pre/post plain snapshot；T=392 A が **snapshot** 外は formal inlink 空欄を正式結果
- Baseline World **再帰上限**引上げ
- current Visit: **`node` object → `node.name`**（`node_name` キーは無い）
- Link 遷移: **前 Link の end_node** 保存（start 誤保存の修正）
- 実World所在: sim **T=407**（Actual **arrival**）
- static validation: helper 委譲・`current_visit` 偽 field・pre snapshot getattr を AST で正しく検査
- 重要箇所は Cursor 報告を鵜呑みにせず Terminal で独立確認

### 25.13 完了判断

完了として記録する技術確認:

- N=5 全 600 台完走、成立取引≤5 当事者
- T=392 で N=10 最大 6 当事者取引消失、N=5 で別 5 当事者取引成立
- N=10 余剰 > N=5 余剰、N=5 selected は **feasible 中最大余剰**
- P−1 上限前 6・先頭 5 適用、**上限外Visit** 後続確定
- **C184**／**C185** 取得者・時刻・**baseline fallback**、C 連続性
- veh_sw_nw_base_041:2 の T=392 実World・Visit 2 未登録・T=397 inlink 進入・T=401 Baseline 407・T=407 Actual 407・A が B より先に **C184**
- **対象inlink未進入将来Visit** を Candidate に含めない研究理由
- **production 変更不要**

**以上をもって、N=5 Candidate Visit数上限trialの実作動検証は成就した。**

### 25.14 未完了事項と次のdeparture plus 1 trial

**A. 偶数到着時刻**

- 対象周辺の Baseline／Actual arrival・passage が **偶数** に集中（N=10 でも確認）。Arrival hook で raw arrival_time が 398, 400, 402… の整数偶数であることは確認済み（診断丸めではない）。
- 出発位相 vs 2 timestep 周期（車両更新・Link・Node）は **未確定**。

**B. departure plus 1 trial（当時の記録: 未作成・未実行）**

推奨: `research_scripts/run_tvt_mp_four_cross_intersections_grid_medium_nonparticipating_20_candidate_limit_5_departure_plus_1_trial.py`
変更は全 600 台 **departure time +1 timestep** のみ。固定: 車両数・OD・進路・VOT・participation・seed・nonparticipation seed・**N=5**・network・TVT・需要間隔の相対関係。比較: 旧 T=392 ↔ 新 T=393 の Visit 集合・roles・Candidate 順・経済値・arrival/passage +1・C 順位・奇偶。読み方: 全 +1 で奇数化→出発位相主因；+1 でも偶数→2 timestep 周期；混在→相互作用。**本 §25 執筆時点では未作成・未実行。**

本 B は当時の履歴である。その後、予備 **departure plus 1** trial と aligned **departure shift** 0〜3 trial を作成・実行し、shift 0／3 の最初の成立取引分岐を **arrival tiebreaker** 割当て変化まで確認した。**最新正本は §26。** 予備 plus 1 は evaluation end 899／TSIZE 930 のままなので、全期間比較の最終正本には使わない。

**C. Git（未完了）**

- N=5 trial・診断・本メモの Git 採否未確定、**research_outputs** 採否未確定、stage/commit/push 未実施（利用者が Terminal で実行、commit 名に **document**）。

### 25.15 最新参照先と古い記録の扱い

- **N=5 Candidate Visit数上限** 検証の最新正本: **本 §25**
- N=10 T=392 **最大6当事者取引**: §24.5〜§24.8
- N=5 T=392 selected 比較: 本 §25.3〜§25.6
- **C184**／**C185**: 本 §25.7〜§25.9
- **対象inlink未進入**・**将来Visit**: 本 §25.10
- **次作業**・**departure plus 1**: 本 §25.14 は当時の記録。最新の **departure shift** 0〜3 検証、**arrival tiebreaker** 原因、**production変更未採用**、研究運用は **§26**
- §24.18 の「次作業」は当時の記録；N=5 上限検証の完了判断は **§25.13〜§25.15**
- **departure shift 0〜3**・**arrival tiebreaker**・**同着順位**・**時間平行移動**: **§26**
- **production据置き**と研究運用（**T=0開始**、signalized UXsim／FCFS／BATCH／TVT-MP、複数 seed）: **§26.14〜§26.17**
- 最新再開地点: 進捗第4巻の新しい最新節（§15）
- 古い §24 記述は削除せず歴史として残す
- 本 §25 の古い未完了記述は削除せず、最新参照先を §26 とする

---

## 26. departure shift 0〜3平行移動trial、成立取引差、arrival tiebreaker割当て変化、および方式比較上の扱い（2026-10-29）

本 §26 は、**departure shift** 0〜3 の **時間平行移動** trial、aligned 成立取引差、**arrival tiebreaker** による **同着順位** 反転、FCFS／BATCH／TVT-MP への影響範囲、**production変更未採用**、および研究運用方針に関する**最新の技術的正本**である。

§25.14 の「**departure plus 1** trial は未作成・未実行」は当時の履歴である。本節がその後の作成・実行・原因分析を上書きする。古い記述は削除しない。N=5 Candidate Visit数上限の実作動検証そのものの正本は引き続き **§25**。最新再開地点は進捗第4巻 **§15**。

**検索語:** arrival tiebreaker、fixed tiebreaker、同着順位、departure shift、時間平行移動、T=0開始、偶数時刻、偶奇依存、FCFS、BATCH、TVT-MP、signalized UXsim、乱数消費順、W.rng、order_control_rng、common random numbers、決定論的tiebreaker、乱数源分離、production変更未採用、未完了、最新再開地点。

本節では、**正式確認**、**推測**、**利用者確定方針**、**未確定**を区別する。推測を正式確認として扱わない。

### 26.1 実験目的と維持条件

既存 **N=5** Candidate Visit数上限 trial を **departure shift** 0 とした。全 600 台の departure timestep だけを一律に +1、+2、+3 した trial を作成・実行した。

維持した条件:

- Vehicle 名
- Vehicle 順序
- OD
- VOT
- participation
- nonparticipating 120 台
- seed
- network
- Candidate Visit数上限 **N=5**
- clearance
- baseline horizon

aligned 比較のため、evaluation end、internal TSIZE、expected World.T も shift 分だけ後方へ移動した。

目的:

- 旧 T=392 周辺で Baseline／Actual arrival・passage が **偶数時刻** へ集中していた原因の検証
- **時間平行移動** に対する simulation 結果の不変性の検証

**production は変更していない。**

### 26.2 shift別条件とaligned timestep

| shift | departure shift | evaluation end | internal TSIZE | World.T |
|------:|----------------:|---------------:|---------------:|--------:|
| 0 | 0 | 899 | 930 | 900 |
| 1 | 1 | 900 | 931 | 901 |
| 2 | 2 | 901 | 932 | 902 |
| 3 | 3 | 902 | 933 | 903 |

**aligned timestep の定義:**

aligned timestep = actual timestep − departure shift

旧 T=0..899 は、shift s の actual T=s..(899+s) に対応する。比較キーは aligned timestep である。

### 26.3 trialスクリプトと実行結果

**予備 shift 1 trial:**

`research_scripts/run_tvt_mp_four_cross_intersections_grid_medium_nonparticipating_20_candidate_limit_5_departure_plus_1_trial.py`

予備 shift 1 は evaluation end **899**、TSIZE **930** のままだった。評価窓を shift と一緒に動かしていないため、**全期間比較の最終正本には使わない。**

**aligned shift 1／2／3 共通 trial:**

`research_scripts/run_tvt_mp_four_cross_intersections_grid_medium_nonparticipating_20_candidate_limit_5_departure_shift_trial.py`

CLI `--shift 1|2|3`。shift 0 は既存 N=5 trial を用いる。shift 0 を本共通スクリプトへ渡すことは拒否する。出力名に aligned を含め、予備 plus 1 出力と衝突させない。

**aligned trial の実行結果（正式確認）:**

| shift | 成立取引数 | 完走 | 未完走 |
|------:|----------:|-----:|-------:|
| 0 | 226 | 600 | 0 |
| 1 | 230 | 598 | 2 |
| 2 | 226 | 600 | 0 |
| 3 | 228 | 600 | 0 |

未完走台数は、**正式評価終了時点の trip completion** である。shift 1 の未完走 2 台を、TVT 順位未確定や内部 Link 残存と**断定しない**。原因は本節では未確定である。

### 26.4 shift 0／2の完全一致

正式 CSV の aligned 比較 T=0〜899 で、shift 0 と shift 2 について次が完全一致した（**正式確認**）。

- 成立取引数 226 件
- aligned decision timestep
- Node
- buyers_sorted
- buyer count
- seller count
- nonparticipating count
- trade scope count
- buyer official payment total
- seller official compensation total

総数だけでなく、**226 件の transaction signature が完全一致した。**

ただし、shift 0 と shift 2 の一致が次のどちらかは **未確定** である。

- 実質的な 2 timestep 周期または乱数消費順の構造的一致
- 今回の条件における偶然的一致

**shift 0／3 の原因分析だけから、shift 0／2 一致を周期と断定しない。**

### 26.5 T=0固有説と単純偶奇説の反証

マクロ比較結果（正式確認）:

- shift 0 = shift 2
- shift 0 ≠ shift 1
- shift 0 ≠ shift 3
- shift 1 ≠ shift 2
- shift 1 ≠ shift 3
- shift 2 ≠ shift 3

最初の aligned 成立取引分岐:

| 比較 | 最初の aligned 分岐 |
|------|---------------------|
| shift 0 対 shift 1 | aligned T=621 |
| shift 0 対 shift 2 | 分岐なし |
| shift 0 対 shift 3 | aligned T=602 |
| shift 1 対 shift 2 | aligned T=621 |
| shift 1 対 shift 3 | aligned T=602 |
| shift 2 対 shift 3 | aligned T=602 |

したがって:

- shift 0 だけが特殊で、shift 1／2／3 が一致するという「**T=0固有説**」は**成立しなかった**。
- shift 0＝shift 2、shift 1＝shift 3 となる「単純な絶対時刻**偶奇依存**説」も**成立しなかった**。
- shift 量によって別の有効な **arrival tiebreaker** 実現が発生し得る。

### 26.6 旧T=392対shifted T=392+shift

少なくとも shift 0 の T=392 と shift 1 の T=393 について、次が完全一致した（**正式確認**）。

- Node
- Candidate Visit集合
- buyer／seller role
- trade scope
- C 順位
- Actual passage rank
- payment／compensation
- Baseline／Candidate／Actual passage は全 5 Visits で +1
- 旧偶数 passage は新 trial で奇数へ反転

この局所結果から、時刻が常に **偶数時刻** へ強制される仕組みではないことは確認された。

ただし、全期間では **arrival tiebreaker** 割当て差によって成立取引が変わったため、「全 simulation が単純な +1 **時間平行移動**」とは**結論しない**。

### 26.7 shift 0／3最初の分岐診断

診断:

`research_scripts/diagnose_tvt_mp_four_cross_intersections_nonparticipating_20_candidate_limit_5_departure_shift_0_3_first_divergence_t602_t605.py`

対象:

- shift 0 actual T=602
- shift 3 actual T=605
- aligned T=602
- `northeast_intersection`

最初の成立取引差（**正式確認**）:

**shift 0:**

- selected Candidate なし
- selection status: `no_economically_feasible_candidate`

**shift 3:**

- selected Candidate あり
- buyer: `veh_wn_en_base_041:2`
- seller: `veh_ne_ws_base_031:1`
- buyer 1
- seller 1
- nonparticipating 0
- trade scope 2
- total_G = 5.7009177956295645
- total_R = 0.0
- surplus = 5.7009177956295645

**公式支払・公式補償 0.0 と Candidate economic evaluation の total_G／total_R／surplus は別の値である。** 診断途中で両者を混同して total_G 等へ 0.0 を要求した runtime 期待値は、**診断側バグとして修正済み**であり、**production 欠陥ではない**。

### 26.8 Candidate Visit集合と順位

両 shift で Candidate Visit集合は同一だった。

- `veh_wn_en_base_041:2`
- `veh_ne_ws_base_031:1`

両 Visit の aligned Baseline arrival は **608** だった（**同着**）。

しかし正式順は反転した。

**shift 0:**

1. `veh_wn_en_base_041:2`
2. `veh_ne_ws_base_031:1`

**shift 3:**

1. `veh_ne_ws_base_031:1`
2. `veh_wn_en_base_041:2`

right-of-entry も反転した。

- shift 0: `veh_wn_en_base_041:2`
- shift 3: `veh_ne_ws_base_031:1`

最初の分岐層: `candidate_visit_order_divergence`

詳細原因: `arrival_tiebreaker_assignment_divergence`

### 26.9 正式Baseline alignment sort key

production 原典で、resolved Visit は次の key で sort される。

```
(
    baseline_arrival_timestep,
    arrival_tiebreaker,
    vehicle_id,
)
```

原典: `uxsim/order_control_tvt_baseline_alignment.py`

- `_resolved_visit_sort_key()`
- `resolved_visits.sort(key=_resolved_visit_sort_key)`

aligned 比較では arrival だけを shift 補正する。内部比較用 tuple は次である。

```
(
    aligned_sort_arrival_timestep,
    arrival_tiebreaker,
    vehicle_id,
)
```

`aligned_sort_arrival_timestep` = `baseline_arrival_timestep` − shift。値は collector snapshot の正式 field から取得し、Vehicle 名から推測しない。

各 shift の正式 Candidate 順は、この sort key で再構築した順と一致した。

- `formal_candidate_order_matches_sort_key` = True

したがって、Candidate Visit 順位形成が sort key 契約に反した事実はない。**同着順位** の反転は、sort 実装欠陥ではなく、入力となる **arrival tiebreaker** の大小反転で説明できる。

### 26.10 tiebreaker実値

**shift 0:**

`veh_wn_en_base_041:2`

- aligned arrival 608
- arrival_tiebreaker 0.15385491114815542
- vehicle_id 408
- sort key: `(608, 0.15385491114815542, 408)`

`veh_ne_ws_base_031:1`

- aligned arrival 608
- arrival_tiebreaker 0.3309686535605816
- vehicle_id 303
- sort key: `(608, 0.3309686535605816, 303)`

よって shift 0 では:

`veh_wn_en_base_041:2` < `veh_ne_ws_base_031:1`

**shift 3:**

`veh_wn_en_base_041:2`

- aligned arrival 608
- arrival_tiebreaker 0.4920934727576123
- vehicle_id 408
- sort key: `(608, 0.4920934727576123, 408)`

`veh_ne_ws_base_031:1`

- aligned arrival 608
- arrival_tiebreaker 0.12907910374092646
- vehicle_id 303
- sort key: `(608, 0.12907910374092646, 303)`

よって shift 3 では:

`veh_ne_ws_base_031:1` < `veh_wn_en_base_041:2`

**正式確認:**

- aligned arrival は同一
- Vehicle ID は shift 間で同一
- **arrival tiebreaker** の値が shift 間で変化
- tiebreaker の大小関係が反転
- Vehicle ID 比較まで到達していない
- 正式 sort key に従って Candidate 順が反転した
- Candidate 順実装が sort key に反したのではない
- 別 simulation 間で **arrival tiebreaker** の乱数割当てが **時間平行移動** 不変でないことが直接原因

### 26.11 fixed tiebreakerの意味

**fixed tiebreaker** は、同一 simulation 内の同一 Visit について一度付与後に固定され、上書きされないという意味である。別 simulation 間で、同じ Vehicle・Node・Visit へ同じ乱数値が保証されるという意味ではない。

生成源:

- 初回 Node 訪問: `W.rng.random()`
- 再訪: `W.order_control_rng.random()`

**departure shift** によって到着イベントと乱数消費先の対応が変化し、別の有効な tiebreaker 実現が発生し得る。

今回の直接原因は、正式 snapshot 値で確認した tiebreaker 大小反転である。**乱数消費順** のどのイベント差が最初に割当てをずらしたかまでは、今回の診断では追跡していない（**未確定**）。乱数消費順の推測だけで結論づけない。

### 26.12 FCFS／BATCH／TVTへの影響範囲

**arrival tiebreaker** は TVT 専用ではない。少なくとも次で利用される。

**FCFS:**

- `Vehicle.get_order_control_fcfs_rank_key()`
- key: `(arrival_time, arrival_tiebreaker, vehicle_id)`

**BATCH:**

- `Vehicle.get_order_control_batch_trigger_rank_key()`
- key: `(arrival_time, arrival_tiebreaker, vehicle_id)`
- Level 2 mimic World へ arrival tiebreaker を複製する処理あり

**TVT:**

- Baseline alignment
- Candidate Visit 形成
- Candidate local FCFS transfer
- snapshot／collector
- local binding rank sequence
- physical transfer
- Candidate local World への状態と `order_control_rng` state の保存・復元

保存・複製先:

- `order_control_current_visit`
- legacy `order_control_node_arrival_tiebreakers`
- baseline snapshot
- baseline collector
- Candidate local state
- Level 2 reference／mimic Vehicle

したがって、tiebreaker 生成の変更は TVT-MP 局所の問題ではなく、FCFS／BATCH／TVT 全体の **同着順位** 契約に波及する。

### 26.13 W.rng共有による追加影響

初回 **arrival tiebreaker** は共通の `W.rng` を消費する。`W.rng` は tiebreaker 以外にも少なくとも次で使用される。

- Vehicle color
- route／outlink choice
- outlink shuffle
- merge 時の Vehicle 選択
- OD 生成補助
- analyzer 抽出・描画補助

したがって、制御方式や経路の違いによって **arrival tiebreaker** の生成回数・順序が変わると、後続の `W.rng` 位置も変化する可能性がある（**推測として記録。今回は未実測**）。

これにより、FCFS／BATCH／TVT-MP 間で、方式そのものの効果と **乱数消費順** 差が混在する可能性がある。

ただし、今回の診断で**直接確認したのは arrival tiebreaker の大小反転まで**であり、後続 route choice 等への波及を実測したわけではない。推測と正式確認を混同しない。

### 26.14 production変更の判断（利用者確定）

**利用者確定事項:**

- 現時点では production を変更しない（**production変更未採用**）。
- **決定論的tiebreaker** 化または **乱数源分離** は未採用・未実装。
- 安全に変更する場合、FCFS、BATCH、TVT、再訪 Visit、snapshot、collector、仮想 World、Level 2、乱数列互換性、既存実験再現性を一括検証する必要がある。
- 単純な局所置換ではなく、中規模以上の独立設計変更・回帰検証課題として扱う。
- 初回 tiebreaker 用の `W.rng.random()` 呼出しを単純に削除すると、後続の共通 `W.rng` 列をずらす可能性がある。

現時点では、これらのために production 変更へ進まない。

### 26.15 研究運用方針（利用者確定）

主たる比較対象:

- **signalized UXsim**
- **FCFS**
- **BATCH**
- **TVT-MP**

すべてで次を統一する。

- simulation 開始 **T=0開始**
- 同一 departure schedule
- 同一 Vehicle 生成順
- 同一 OD
- 同一 VOT
- 同一 participation 設定
- 同一 network
- 同一 seed 条件
- 同一評価期間

**T=0開始** は departure 位相の不要な差を避けるために採用する。

ただし、方式間で交通状態、経路、Node 到着イベント順が変われば、tiebreaker の乱数割当てと `W.rng` **乱数消費順** が変わる可能性は残る。したがって、T=0 統一は必要な実験統制だが、方式間乱数対応を完全に保証するものではない。

### 26.16 研究価値と統計評価

**利用者確定方針:**

- **決定論的tiebreaker** 化または **乱数源分離** を行わなくても、平均的な方式性能を評価する研究価値は維持できる。
- ただし、単一 seed での小さな数値差や個別順位・個別取引の差を、方式固有の決定論的効果として厳密に解釈する力は弱くなる。
- 主結論は複数 seed でも安定する集計指標を中心とする。
- 複数 seed で平均、分散、方式間差の不確実性を評価する。
- 同じ seed 番号を方式間で使っても、**乱数消費順** が方式間でずれ得るため、厳密な **common random numbers** の対応が保証されたとは扱わない。
- paired 分析を使う場合は、乱数ストリーム対応が別途確認されていることを条件とする。
- 対応が確認できない間は、方式ごとの独立反復に近い解釈を採用する。
- 個別順位・個別取引の因果分析では **arrival tiebreaker** 依存を明示する。

「必要 seed 数が必ず減る」「何 seed あれば十分」等は現時点で確定していないため、固定数を正本として記載しない。

### 26.17 shift trialの研究上の位置付け

- **departure shift** trial は signalized UXsim／FCFS／BATCH／TVT-MP の**主性能比較には使用しない**。
- **時間平行移動**、**偶数時刻** 集中、**arrival tiebreaker** 割当て依存を調べた感度・反証試験として扱う。
- shift 0、1、2、3 はいずれも、それぞれの simulation 内では正式 sort key に従う**有効な simulation 結果**である。
- 異なる shift の結果差は、直ちに一方が誤りであることを意味しない。
- ただし、departure 位相以外の交通条件を比較したい trial へ tiebreaker 実現差が混入するため、主性能比較には適さない。

### 26.18 未確定事項

**未確定:**

- shift 0 と shift 2 の完全一致が偶然か、2 timestep 構造によるものか
- **arrival tiebreaker** の乱数割当てが最初にずれた正確なイベント
- FCFS／BATCH／TVT 間で、tiebreaker 用乱数消費差が route choice 等へ与える実測影響
- **決定論的tiebreaker** 化の具体設計
- tiebreaker 専用乱数源への **乱数源分離** 設計
- 既存実験との後方互換方針
- paired 統計を可能にする **common random numbers** 設計
- production 変更の採否と実施時期

これらは現在の研究を停止する必須作業ではない。現時点では、これらのために production 変更へ進まない。

### 26.19 診断実装上の修正

今回の診断における修正履歴（いずれも **production 欠陥ではなく診断側の修正**）:

- seller raw passage を shift 補正せず比較していた問題を修正し、aligned seller passage を追加
- target buyer Candidate 件数差を selection 差と誤分類する問題を修正し、candidate local calculation 差へ分類
- Candidate 対応を evaluation index ではなく buyers_sorted＋trade_scope で対応
- 公式支払 0 と Candidate 経済値 0 を混同した runtime 期待値を修正
- Baseline alignment 正式 sort key を snapshot の arrival、tiebreaker、vehicle_id から再構築
- 正式 Candidate 順との一致を独立確認
- static validation の文字列全文検索を AST 検査へ変更
- 既存診断出力は削除せず、`_before_tiebreaker_sort_key_review` の suffix を付けて退避
- 重要確認は Terminal 原典・正式 CSV・正式 snapshot により独立確認した

### 26.20 旧§25記録への最新参照

- N=5 Candidate Visit数上限検証: **§25**（変更しない）
- §25.14 の「**departure plus 1** trial は未作成・未実行」: 当時の履歴。最新は本 **§26**
- **departure shift** 0〜3 検証: 本 **§26**
- **arrival tiebreaker** 原因: 本 **§26.8〜§26.11**
- **production据置き**と研究運用: 本 **§26.14〜§26.17**
- **未完了**: 本 **§26.18**
- 最新再開地点: 進捗第4巻 **§15**

### 26.21 将来のarrival tiebreaker改修候補の目的と非採用状態

本 §26.21〜§26.34 は、将来 **arrival tiebreaker** の **決定論的tiebreaker** 化または **乱数源分離** を再検討するときの技術的叩き台である。影響範囲、設計候補、未決事項、**回帰試験**、**移行手順**、採用判断条件を、後日そのまま設計検討を再開できる詳細度で記録する。

**これは production 変更の採用決定ではない。**

明記する状態:

- **未採用**
- **未実装**
- **production変更未採用**
- production 変更へ進む承認ではない
- 推奨案も現時点では最終確定ではない
- 実装前に改めて production 原典、既存試験、方式間比較条件を再調査する
- 現在の研究を停止する必須作業ではない
- 利用者の明示判断なしに実装へ進まない

本節は仕様確定ではなく、将来設計再開用の**候補記録**である。既存 §26.14〜§26.18 の production 据置き、研究運用、未確定事項を覆さない。§26.19 の診断修正履歴も維持する。

**目的（改修を将来検討する場合の狙い。現時点では未達）:**

- 同じ Vehicle・Node・Visit に対し、比較対象 simulation 間で対応可能な **arrival tiebreaker** を与える
- arrival tiebreaker 用の乱数消費が、**route choice**、**merge**、outlink shuffle 等の一般交通乱数列をずらすことを防ぐ
- **FCFS**／**BATCH**／**TVT-MP** 間の同着順位比較をより解釈可能にする
- **departure shift** や制御方式差による乱数消費順変化を、方式性能差から可能な範囲で分離する
- paired 分析または **common random numbers** を将来利用できる基盤候補を作る

**検索語:** arrival tiebreaker、deterministic tiebreaker、決定論的tiebreaker、dedicated RNG、乱数源分離、legacy mode、deterministic Visit key mode、stable Vehicle identity、Visit ID、Node identity、common random numbers、FCFS、BATCH、TVT-MP、Level 2 mimic、Candidate local World、World copy、W.rng、order_control_rng、route choice、merge、backward compatibility、後方互換、regression test、回帰試験、migration、移行手順、未採用、未実装、production変更未採用、最新再開地点。

本節では **候補**、**必要条件**、**未決事項**、**採用条件**、**推測** を区別する。候補を採用決定として扱わない。

### 26.22 現行契約と改修対象

現行 production の正式契約（§26.9〜§26.13 の確認結果を含む）:

**arrival 順位 key:**

```
(
    arrival_time または baseline_arrival_timestep,
    arrival_tiebreaker,
    vehicle_id,
)
```

**初回 Node 訪問:**

`arrival_tiebreaker = W.rng.random()`

**再訪:**

`arrival_tiebreaker = W.order_control_rng.random()`

**fixed の意味:**

- 同一 simulation 内の同一 Visit で、付与後に上書きしない
- 別 simulation 間で同一値を保証しない

**利用箇所:**

- **FCFS**
- **BATCH** trigger
- TVT Baseline alignment
- TVT Candidate Visit 形成
- TVT Candidate local FCFS 処理

**保存・複製先:**

- `order_control_current_visit`
- legacy `order_control_node_arrival_tiebreakers`
- baseline snapshot
- baseline collector
- local binding rank sequence
- Candidate local state
- **Level 2 mimic** Vehicle
- **World copy**
- `order_control_rng` state 保存・復元

現行結果の再現性は、この契約と乱数消費順に依存する。改修は上記の生成・保存・複製・利用すべてを対象候補とする。部分置換だけでは **後方互換** と方式間整合を保証できない。

### 26.23 改修案A：Visit単位の決定論的tiebreaker

**候補**（未採用・未確定）。**deterministic Visit key mode** の中核。

**候補入力:**

- order-control tiebreaker 用の基準 seed
- Vehicle の安定した識別子（**stable Vehicle identity**）
- Node の安定した識別子（**Node identity**）
- **Visit ID**
- 必要なら scenario namespace または network namespace

**概念的な入力 tuple:**

```
(
    tiebreaker_seed,
    stable_vehicle_id,
    stable_node_id_or_name,
    visit_id,
)
```

この tuple から安定したハッシュを生成し、0 以上 1 未満の数へ変換する。

Python 組込み `hash()` は、プロセス間で値が変わり得るため**使用しない**。

**候補ハッシュ:** 標準ライブラリ `hashlib` の SHA-256 または BLAKE2b。どちらを採用するかは **未決事項**。

**実装候補例（概念。アルゴリズム・digest 長・byte order・直列化形式は未確定）:**

1. 各入力を型と境界が曖昧にならない形で UTF-8 bytes へ直列化
2. 安定ハッシュを計算
3. digest の先頭 8 bytes 等を unsigned integer へ変換
4. `2**64` 等で除算して 0 以上 1 未満へ正規化

入力が衝突しない直列化契約が**必要条件**である。悪い例は、単純な文字列連結で区切りが曖昧になるもの（例: `"12"+"3"` と `"1"+"23"`）。

**必要条件:**

- 同一入力なら別 process・別 World・別方式でも同一値
- 異なる Visit ID なら別入力
- Node 再訪を Visit ID で区別
- simulation timestep を入力へ含めない
- departure time を入力へ含めない
- FCFS／BATCH／TVT-MP で同じ Visit identity を使う場合は同じ値
- 値は有限数
- 0 以上 1 未満
- bool を数値として受け入れない

**stable Vehicle identity:**

- 現在の `Vehicle.id` を使用できるのは、方式間で Vehicle 生成順が同一に固定される場合に限る
- Vehicle 生成順が変わり得る研究へ拡張する場合は、安定した Vehicle 名または明示的 research vehicle key を検討する
- Vehicle 名を使う場合は、重複名の自動 rename や名称変更の影響を調査する必要がある

**Node identity:**

- Node 名を使う場合は、方式間・network 間で名称契約を固定する必要がある

**この案の利点:**

- Visit ごとの値が乱数消費順に依存しない
- 同一 Visit の方式間対応を作りやすい
- 未使用 Visit の tiebreaker を生成しても、他 Visit の値へ影響しない
- departure shift で値が変わらない
- **common random numbers** の設計に適する

**欠点・リスク:**

- 既存全結果と同着順位が変わり得る（**後方互換** ではない）
- ハッシュ仕様が新しい研究契約になる
- Vehicle／Node／Visit identity の安定性を保証する必要がある
- legacy 結果との完全互換ではない
- 決定論化により、同じ Visit が常に同じ優先傾向を持つ
- seed 反復時の分散を得るには tiebreaker seed を seed ごとに変える必要がある

### 26.24 改修案B：tiebreaker専用順次RNGへの乱数源分離

**候補**（未採用・未確定）。**dedicated RNG** による **乱数源分離**。

- `W.rng` から arrival tiebreaker 生成を分離
- `W.order_control_rng` とは別に、arrival_tiebreaker 専用 RNG を追加
- 例: `W.order_control_arrival_tiebreaker_rng`
- seed は World `random_seed` から `SeedSequence.spawn` 等で独立生成する案

**利点:**

- tiebreaker 消費が **route choice** 等の `W.rng` へ波及しない
- 現行の一様乱数値という性質を維持しやすい
- 実装は決定論的 Visit hash より単純な可能性がある

**重大な限界:**

- 順次 RNG なので、方式間で Visit 到着イベントの順序・件数が変われば、同一 Visit へ割り当てられる値は変わる
- departure shift 問題のうち、`W.rng` 後続列への波及は抑えられるが、方式間の同一 Visit tiebreaker 対応は保証できない
- strict **common random numbers** には不十分

したがって、この案は「一般交通乱数列からの分離」には有効だが、「同一 Visit への同一 tiebreaker 保証」には**不十分**である。案 A の代替ではなく、用途が異なる候補として扱う。

### 26.25 改修案C：方式・用途別乱数ストリーム分離

**候補**（未採用・未確定）。UXsim 全体の用途別 **乱数源分離**。

少なくとも次の乱数ストリームを分ける案:

- Vehicle 外観・描画用
- **route**／outlink **choice** 用
- **merge** selection 用
- arrival tiebreaker 用
- order-control 再訪用
- OD 生成補助用
- analyzer 抽出・描画用

既存 UXsim 全体へ大きく影響するため、今回の TVT-MP 研究内で直ちに実施する案ではない。

**利点:**

- 一用途の乱数消費差が他用途へ伝播しにくくなる
- 方式差の因果解釈を改善できる

**欠点:**

- UXsim 全体の再現性契約が変わる
- seed API、**World copy**、serialization、diagnostic、既存 test へ広範な変更が必要
- upstream UXsim との互換性や保守負担が増える
- 全用途を完全に分離しないと、残った共有 stream から波及する可能性がある

案 C は案 A／B より広い **migration** 課題である。TVT-MP 局所の決定論的 Visit key より先に実施しない。

### 26.26 legacy互換モードと新モードの切替案

将来の移行候補として、モード切替を記録する。名称は **未確定**。

**例:**

- `arrival_tiebreaker_mode="legacy_sequential"`（**legacy mode**）
- `arrival_tiebreaker_mode="dedicated_rng"`（**dedicated RNG**）
- `arrival_tiebreaker_mode="deterministic_visit_key"`（**deterministic Visit key mode**）

**legacy mode:**

- 初回は `W.rng.random()`
- 再訪は `W.order_control_rng.random()`
- 既存結果との互換性を優先

**dedicated RNG mode:**

- 専用順次 RNG
- `W.rng` への波及を防ぐ
- Visit 対応は保証しない

**deterministic Visit key mode:**

- seed＋stable Vehicle＋Node＋Visit ID
- 同一 Visit 対応を優先

**必要な互換条件（必要条件。採用時の契約候補）:**

- default 変更を直ちに行わない
- 既存研究出力には使用 mode を manifest へ保存
- World object に mode と seed 契約を保持
- 仮想 World と real World で mode を一致させる
- **World copy** 後に mode が失われない
- **legacy mode** の回帰結果を既存正式結果と比較する
- mode の異なる run を同一条件として混在させない

### 26.27 初回Visit・再訪Visit・仮想Worldの統一契約

設計課題（**未決事項** を含む）:

- 初回 Visit だけ決定論化し、再訪を順次 RNG のまま残すと、Visit 種別で比較契約が異なる
- 原則として初回・再訪を同じ Visit identity 契約で扱う方が一貫性が高い（候補方針。最終確定ではない）
- Visit ID は Node 訪問の開始時点で確定している必要がある
- tiebreaker 生成時点で Vehicle ID、Node、Visit ID が利用可能かを production 原典で再確認する
- `current_visit` 生成と arrival 記録の順序を確認する
- baseline 仮想 World で既存 Visit の tiebreaker を再生成してはならない
- real World snapshot からコピー済みの Visit は正式値を継承する
- **Candidate local World** 内で新しく到着する Visit について、real World と同じ決定論的関数を使うか、仮想専用 namespace を使うかは **未確定**
- Candidate ごとに仮想到着順が違っても、同じ Vehicle・Node・Visit identity なら同じ tiebreaker を与える方が Candidate 比較の乱数差を減らせる
- ただし、仮想 World の Visit ID が real World 将来 Visit とどう対応するかを検証する必要がある

### 26.28 FCFS／BATCH／TVT-MP共通契約

改修する場合、方式ごとに別 tiebreaker を使う案ではなく、原則として共通 Visit tiebreaker 契約を検討する（候補方針。最終確定ではない）。

**理由:**

- FCFS 対 BATCH 対 TVT-MP の比較で、同じ Visit の同着順位を対応させるため
- TVT だけ決定論化すると、公平な方式比較が損なわれる可能性があるため

**共通確認対象:**

**FCFS:**

- `incoming_vehicles` の候補 sort
- `get_order_control_fcfs_rank_key()`

**BATCH:**

- trigger candidate sort
- `get_order_control_batch_trigger_rank_key()`
- Level 0／1／2
- **Level 2 mimic** Vehicle への複製
- batch 固定後の順位契約

**TVT-MP:**

- Baseline alignment
- Candidate Visit set
- Candidate local unbound FCFS transfer
- local binding rank sequence
- physical transfer
- final rank
- actual passage observation
- snapshot／collector
- real World／baseline World／**Candidate local World**

**signalized UXsim:**

- arrival tiebreaker を直接使わない場合でも、共通 `W.rng` 消費の変化による **route choice** 等への影響を確認する
- signalized 方式との比較時に需要・Vehicle 属性・seed 契約を揃える

### 26.29 common random numbersと方式間比較

現行では、同じ seed 番号でも方式間の乱数消費順が異なるため、厳密な **common random numbers** 対応を保証しない（§26.16 の利用者確定方針と一致）。

**決定論的tiebreaker** を採用した場合、同じ Visit identity には同じ tiebreaker を与えられる。ただし、方式により経路が変わり、その Visit 自体が存在しない場合は対応対象も存在しない。

**common random numbers** 成立には、tiebreaker 以外にも少なくとも次の対応が必要になり得る。

- **route choice** random variate
- **merge** selection random variate
- OD generation
- participation assignment
- VOT assignment
- signal timing に乱数がある場合はその乱数

tiebreaker だけを決定論化しても、simulation 全体の **common random numbers** が完成するわけではない。

paired 分析を採用する場合は、どの確率変数が方式間で対応しているかを明示する。

### 26.30 実装影響範囲と変更候補箇所

ファイル名と機能単位で、少なくとも次を将来調査対象として記録する。これは**完全な影響範囲一覧ではない**。実装前に再度 grep と原典確認を行う。

`uxsim/uxsim.py`

- World RNG 初期化
- Vehicle current Visit 生成
- arrival 記録
- 初回／再訪 tiebreaker 生成
- FCFS rank key
- BATCH trigger rank key
- **World copy** または scenario copy に関係する処理

`uxsim/order_control_baseline_snapshot.py`

- arrived／not-yet-arrived Visit の snapshot
- `arrival_tiebreaker` field
- current Visit との整合性

`uxsim/order_control_baseline_collector.py`

- Visit 登録
- baseline arrival 記録
- passage 前の tiebreaker 存在検査
- plain snapshot export

`uxsim/order_control_tvt_baseline_alignment.py`

- resolved Visit sort key
- unresolved／unregistered Visit 処理

`uxsim/order_control_tvt_candidate_visit_set.py`

- Candidate Visit への tiebreaker 転送
- P−1 人口形成
- Candidate 正式順

`uxsim/order_control_tvt_mp_candidate_local_vehicle_advance.py`

- **Candidate local World** の current Visit
- tiebreaker 複製
- `order_control_rng` state 保存・復元
- 仮想新規到着

`uxsim/order_control_tvt_mp_candidate_unbound_fcfs_transfer.py`

- Candidate local FCFS sort key

`uxsim/order_control_tvt_mp_local_binding_rank_sequence.py`

- collector snapshot からの tiebreaker 読取り

`uxsim/order_control_tvt_mp_physical_transfer.py`

- `arrival_tiebreaker` 検証
- physical transfer key

`uxsim/order_control_batch_level_2_reference.py`

- **Level 2 mimic** Vehicle への legacy arrival 辞書／current Visit 複製
- Level 2 仮想 World の順位再現

関連 test、trial、diagnostic、manifest、設計メモも対象とする。

### 26.31 回帰試験・反証試験・受入条件

将来改修時に必要な **回帰試験**（**regression test**）と受入条件。mode により期待条件を分ける。

**A. 単体試験:**

- 同じ入力 tuple から常に同じ決定論的値
- process 再起動後も同じ
- 入力要素が 1 つ違えば別値となること
- 値域 0 以上 1 未満
- bool、None、不正 Visit ID を拒否
- collision が検出可能な test 範囲で重複しない
- mode 設定の型・値検査

**B. Visit 契約試験:**

- 初回 Visit
- 再訪 Visit
- 同一 Node 再訪
- trip-end 除外条件
- not-yet-arrived Visit
- snapshot 済み Visit
- 仮想 World で新規到着する Visit
- **World copy** 前後

**C. FCFS 試験:**

- 同着 2 台
- tiebreaker 順
- tiebreaker 完全同値時の Vehicle ID fallback
- mode 別の既知順位

**D. BATCH 試験:**

- trigger 候補同着
- batch 固定前後
- Level 0／1／2
- mimic World と real World の対応
- Level 2 unresolved 時の fallback

**E. TVT-MP 試験:**

- Baseline alignment
- Candidate Visit 集合
- Candidate Visit 順
- right-of-entry
- Candidate local FCFS
- selected Candidate
- final C rank
- Actual passage
- nonparticipating あり／なし
- Candidate 上限 N=5／N=10

**F. 時間平行移動試験:**

- departure shift 0／1／2／3
- aligned arrival
- 同一 Visit tiebreaker
- aligned Candidate 順
- aligned transaction signature
- 評価窓も shift 分後方移動
- 終了境界を除いた共通範囲比較

**legacy mode の期待:**

- 現行正式結果を可能な範囲で維持
- shift 間で同一 tiebreaker を要求しない

**deterministic Visit mode の期待:**

- 同一 Visit identity の tiebreaker が shift 間で一致
- aligned arrival が同一なら同着順位が一致
- Candidate 順と right-of-entry が shift 間で一致
- 少なくとも今回の shift 0／3 T=602 事例で順位反転が消える

**G. 方式間比較試験:**

- signalized UXsim
- FCFS
- BATCH
- TVT-MP
- 同じ Vehicle・Node・Visit identity が存在する場合の tiebreaker 一致
- 経路が変わり Visit が存在しない場合は対応対象外
- mode と seed を manifest へ保存

**H. RNG 非干渉試験:**

- deterministic Visit mode で tiebreaker 生成が `W.rng` state を変えない
- dedicated RNG mode で `W.rng` state を変えない
- legacy mode では現行どおりの消費を確認
- **route choice**、**merge**、outlink shuffle 等の `W.rng` state 差を検査
- analyzer／描画の乱数消費を simulation 結果乱数から分離するかは別設計判断

**I. 再現性試験:**

- 同一 seed・同一 mode・同一 scenario の再実行一致
- manifest から mode と seed 契約を復元可能
- old output と new output を混同しない

### 26.32 移行手順と段階的実装案

将来採用する場合の段階案（**migration**／**移行手順**）。一度に全てを変更せず、段階ごとに commit、検証、メモ更新を行う。

**調査段階:**

1. 現行生成・保存・複製・利用箇所を再 grep
2. Visit ID 確定時点を原典確認
3. **World copy**、baseline World、**Candidate local World**、**Level 2 mimic** を確認
4. 既存 test と正式 trial の再現基準を固定
5. 変更前の複数 seed baseline を保存

**設計段階:**

6. mode API を決定
7. **stable Vehicle identity** を決定
8. seed・hash・直列化仕様を決定
9. **legacy mode** 互換方針（**後方互換**）を決定
10. manifest 記録仕様を決定
11. **common random numbers** の対象範囲を決定

**実装段階:**

12. 純粋な tiebreaker 生成 helper
13. World 設定と seed 保持
14. current Visit への適用
15. snapshot／collector
16. FCFS／BATCH
17. TVT-MP
18. Level 2／仮想 World
19. manifest／diagnostic

**検証段階:**

20. 単体試験
21. **legacy mode** 回帰
22. deterministic mode shift trial
23. FCFS／BATCH／TVT-MP 比較
24. 複数 seed
25. 性能・再現性・後方互換評価

**採用判断:**

26. 既存正式結果を legacy として維持するか
27. 新しい研究結果だけ新 mode を使うか
28. default を変更するか
29. 論文上で mode 差をどう説明するか

### 26.33 設計上の未決事項と採用判断条件

**未決事項:**

- **stable Vehicle identity**
- **Node identity**
- Visit ID の方式間対応
- hash アルゴリズム
- byte 直列化
- seed namespace
- first visit と revisit の統一
- virtual Visit の namespace
- mode の default
- **legacy mode** の維持期間
- manifest schema
- **route choice** 等の乱数源分離範囲
- upstream UXsim との互換性
- performance cost
- collision リスクと検査
- old trial の再実行要否
- 論文の実験条件を途中で変更する可否

**採用条件候補**（すべて満たすまで production 変更しない）:

- FCFS／BATCH／TVT-MP で共通契約を実装できる
- **legacy mode** で既存研究を再現できる、または再現不能差を説明できる
- deterministic mode で今回の shift 0／3 順位反転が解消する
- tiebreaker 生成が `W.rng` の後続交通乱数列を変えない
- 仮想 World と real World で整合する
- **Level 2 mimic** で整合する
- 複数 seed 結果が安定する
- 実装・保守コストに対して研究上の改善が十分大きい
- 利用者が production 変更を明示決定する

### 26.34 将来再開時の調査手順

将来、改修検討を再開するときの検索・確認手順。

**検索語:**

- `arrival_tiebreaker`
- `order_control_node_arrival_tiebreakers`
- `order_control_rng`
- `W.rng.random`
- `get_order_control_fcfs_rank_key`
- `get_order_control_batch_trigger_rank_key`
- `_resolved_visit_sort_key`
- `record_order_control_node_arrival`
- `baseline_visit_snapshot`
- `get_baseline_visit_snapshot`
- Candidate local World
- Level 2 mimic
- deterministic tiebreaker
- random stream separation
- common random numbers

**再開手順:**

1. 本 §26.21〜§26.34 を読む
2. §26.8〜§26.13 の正式原因を再確認
3. 進捗第4巻 §15 の現在地を確認
4. production と test の最新状態を grep・原典確認
5. 現在の branch と既存変更を確認
6. legacy 結果の再現基準を固定
7. 改修を採用するか利用者判断
8. 採用後にのみ詳細仕様を確定
9. 実装前に詳細設計メモと進捗メモを更新
10. Cursor には編集・実装に必要な調査だけを行わせる
11. py_compile、static validation、simulation、Git は Terminal で実行
12. production 変更へ自動的に進まない

**最新再開地点** は進捗第4巻 **§15** のままである。本 §26.21〜§26.34 は将来改修の叩き台であり、現在の必須作業ではない。

## 27. 6×6 grid高需要TVT-MPスケーリング検証・FCFS対照分析（2026-10-31）

本節は、既存 §26 の arrival tiebreaker 検討とは独立した論点として、6×6 grid 高需要条件下での TVT-MP 実行可能性・交通状態・計算量の事前検証、および同一 network・需要・評価期間における FCFS 対照 trial の結果を正式に記録する。§26 本文は変更していない。

### 27.1 作業範囲

本節で記録する対象は次のとおりである。

- 1,000 台 TVT-MP 短期 benchmark
- 5,000 台 TVT-MP early scaling benchmark
- 同一 network・需要・評価期間の 5,000 台 FCFS 対照 trial
- Link 理論収容力と T=599 時点の局所的飽和
- 最大当事者数取引
- 計算時間上の制約
- 現時点の研究判断
- 未完了事項（§27.16）
- 将来の再開手順（§27.17）

### 27.2 この節の位置づけ

- これは**正式な方式性能比較ではない**。
- 1,000 台と 5,000 台について、実行可能性・交通状態・計算量を確認する**事前検証**である。
- 5,000 台 FCFS trial は、入口目詰まりが network・需要条件に由来するかを**集計的に**確認する対照 trial である。
- 同じ seed 番号でも制御方式により乱数消費順が変わり得るため、FCFS と TVT-MP の **Vehicle 単位 paired 比較ではない**。
- **production は変更していない**。
- **5,000 台全車完走 TVT-MP trial** と **10,000 台 TVT-MP trial** は**実行していない**。

### 27.3 実行した新規スクリプト

いずれも既存 production および既存 trial を変更せず、**新規別スクリプト**として作成・実行した。

1. `research_scripts/run_tvt_mp_6x6_grid_high_demand_1000_vehicle_short_benchmark.py`
2. `research_scripts/run_tvt_mp_6x6_grid_high_demand_5000_vehicle_early_scaling_benchmark.py`
3. `research_scripts/run_fcfs_6x6_grid_high_demand_5000_vehicle_eval_600_comparison_trial.py`

正式出力は `research_outputs/trial/` 配下の各 scenario 名 directory に保存した。本節では数値と解釈のみを記録し、出力ファイル本文はここへ転載しない。

### 27.4 共通 network・需要条件

- 6×6 内部 grid
- 内部 Node 36
- 外部 OD Node 24
- 総 Node 60
- 内部 directed Link 120
- OD connector directed Link 48
- 総 Link 168
- 単車線（`number_of_lanes = 1`）
- merge priority 1
- 内部 Link 長 400 m
- OD connector 長 300 m
- free-flow speed 20 m/s
- jam density 0.2 台/m
- traffic / random seed 0
- demand generation seed 42
- VOT seed 1（**TVT-MP のみ**）
- 最小 OD Manhattan distance 5
- free route choice
- `specified_route` 不使用
- departure T=0〜500
- 全参加（TVT-MP）
- TVT-MP clearance 1
- FCFS clearance 1（内部 36 Node のみ FCFS）
- TVT-MP baseline horizon 30
- TVT-MP Candidate Visit 数上限 **N=10** を trial 側で明示設定

**N=10** は production の暗黙 default に依存せず、研究標準設定として各 TVT-MP trial スクリプトが明示した。

### 27.5 Link 理論収容力

production 原典（UXsim `Link` / `addLink`）から確認した事実:

- UXsim Link の既定 jam density は 0.2 台/m
- 単車線、`DELTAN = 1`
- `delta = 1 / jam density = 5` m/台
- 内部 Link 400 m の理論収容台数は **80 台**
- connector 300 m の理論収容台数は **60 台**
- 内部 120 Link 合計の理論収容は **9,600 台**
- connector 48 Link 合計の理論収容は **2,880 台**
- 全 168 Link 合計の理論収容台数は **12,480 台**

したがって、5,000 台という総台数そのものは全 Link 理論収容 12,480 台を**超えていない**。

ただしこれは全 Link が均等に jam density まで埋まることを前提とする理論値であり、経路偏在、入口交差点処理能力、下流空間不足、局所的 spillback とは**区別する**。

### 27.6 1,000 台 TVT-MP 短期 benchmark

**条件:**

- Vehicle 1,000 台
- departure T=0〜500
- evaluation T=0〜999
- evaluation end 999
- internal TSIZE 1030
- World.T after simulation 1000
- TVT-MP Node 36
- N=10
- baseline horizon 30
- clearance 1
- recursion limit 50,000

**結果:**

- completed 1,000 / incomplete 0
- 成立取引 1,078 件
- `exec_simulation_seconds = 7620.127332167001`
- `seconds_per_evaluation_timestep = 7.6201273321670016`
- final output total bytes = 1,749,859
- transaction CSV 1,078 行と manifest transaction 数 1,078 件が一致
- Node 別取引数合計 1,078 件
- vehicle CSV 1,000 行と manifest Vehicle 数 1,000 台が一致

6×6 grid、36 TVT-MP Node、1,000 台、N=10 で production 例外なく完了し、**全車完走**と正式 research output 生成が確認された。

### 27.7 1,000 台 trial の最大当事者取引

- 最大 trade scope Visit 数は **4**
- 最大 4 当事者取引は **28 件**
- 構成は buyer 1＋seller 3、buyer 2＋seller 2、buyer 3＋seller 1
- 全参加 trial のため nonparticipating は 0
- N=10 上限には到達していない

**代表例**（最大 4 当事者取引のうち buyer 実現価値合計が最大）:

- decision T=421、Node `g_2_3`、buyer 2、seller 2

当事者:

| 役割 | Visit |
|------|-------|
| buyer | `veh_709:4`, `veh_364:7` |
| seller | `veh_547:5`, `veh_696:4` |

Baseline passage: `veh_547:5` T=431、`veh_696:4` T=433、`veh_709:4` T=435、`veh_364:7` T=437。

Candidate・Actual passage: C197 `veh_709:4` buyer T=431、C198 `veh_364:7` buyer T=433、C199 `veh_547:5` seller T=435、C200 `veh_696:4` seller T=437。

経済値: buyer 実現時間短縮価値合計 = 28.5218776672919、seller 必要補償合計 = 0.6592801312154991、buyer 公式支払合計 = 0.6592801312154991、seller 公式補償合計 = 0.6592801312154991、buyer 実現利得合計 = 27.8625975360764、seller 実現利得合計 = 0。

全 4 当事者 satisfied。Candidate passage と Actual passage、assigned rank と Actual passage rank、predicted route・actual route・formal route が一致した。

**predicted route** は「Candidate 仮想 World が自由に新規決定した進路」と単純化せず、**Candidate 評価で使用された予測上の進路**であり、原則として baseline 物理通過時に得られた進路を Candidate 計算へ適用する（現在時点 T より前に順位確定済みの Visit 等は別扱い）という現行契約に沿う。

### 27.8 5,000 台 TVT-MP early scaling benchmark

**条件:**

- Vehicle 5,000 台
- departure T=0〜500
- evaluation T=0〜599（evaluation end 599）
- internal TSIZE 630
- World.T after simulation 600
- TVT-MP Node 36、N=10、baseline horizon 30、clearance 1
- recursion limit 50,000
- T=501〜599 の 99 timestep を、最後の予定 departure T=500 より後の**観測期間**とした
- **全車完走は要求しない** early scaling benchmark

**結果（Vehicle state）:**

- completed / end = 576
- run = 3,339
- wait = 1,085
- not completed = 4,424
- `scheduled_departure_reached_count = 5,000`
- `scheduled_departure_not_reached_count = 0`

`scheduled_departure_reached_count` は予定 departure time が evaluation end 以下である Vehicle 数であり、**実際に network へ進入したことの直接指標ではない**。

**成立取引:**

- 2,381 件
- transaction CSV 2,381 行、manifest transactions 2,381 件、Node 別取引数合計 2,381 件が一致

**出力・時間:**

- `exec_simulation_seconds = 79685.76344854198`
- `seconds_per_evaluation_timestep = 132.80960574756998`
- output total bytes = 4,628,323

1,000 台 benchmark の 7.6201273321670016 秒/timestep に対し、保存済み wall-time 値では **17.428790879509066 倍/timestep** であった。evaluation 範囲と交通状態が異なるため、この倍率を厳密な Vehicle 台数スケーリング則とは扱わない。

### 27.9 5,000 台 TVT-MP 実行時間の注意

実行時間について、次を明記する（断定を避ける）。

- 実行開始後、Mac が複数回ログイン画面になった。
- 途中確認時に Python process は `R+`、CPU 約 99%、累積 CPU 時間が増加しており、**計算自体は継続**していた。
- 途中から `caffeinate -i -w <PID>` を適用し、以後のアイドルスリープを防止した。
- スクリプト保存値の `exec_simulation_seconds` は **79685.76344854198**。
- UXsim 進行表示の最終 computation time は約 **114,362 秒**だった。
- スクリプトの `perf_counter` 値、UXsim 側 computation time、Mac の sleep／screen lock の関係は**今回検証していない**。
- 79685.763 秒を**純粋な CPU 時間**と断定しない。
- FCFS との保存値比（約 **23,349 倍**）を、再現可能な**純粋 CPU 計算量比**として採用しない。
- ただし **TVT-MP が FCFS より桁違いに重い**という定性的結論は維持する。

今後 Mac で長時間 trial を実行するときは、**実行開始時から** `caffeinate` を併用してアイドルスリープを防止する運用とする。

### 27.10 5,000 台 trial の最大当事者取引

- 最大 trade scope Visit 数は **7**
- 該当取引は **2 件**
- N=10 上限には到達していない

**取引 1**（T=301、Node `g_4_5`、buyer 1、seller 6、`ex_post_feasible`、buyer・seller 全 7 Visit の Actual passage 観測済み）:

- buyer `veh_962:2`: VOT 0.7496440206182547、Baseline T=326、Candidate/Actual T=319、7 秒短縮、realized time value 5.247508144327783、official payment 4.57848957698266、realized gain 0.6690185673451232、satisfied
- seller `veh_1423:1`: 3 秒遅延、realized delay loss 2.3319674423068752、compensation 2.3319674423068752、realized gain 0
- seller `veh_841:4`: 1 秒遅延、realized delay loss 2.2465221346757844、compensation 2.2465221346757844、realized gain 0
- seller `veh_824:6`、`veh_444:5`、`veh_100:7`: Baseline と Actual 同一、actual delay 0、`trivially_satisfied_nonpositive_actual_delay`
- seller `veh_350:7`: Baseline T=322、Candidate/Actual T=321、seller だが Actual では 1 秒早く通過、official compensation 0、realized gain 0.31359974220990344、`trivially_satisfied_nonpositive_actual_delay`

取引全体: buyer actual declared time saving value total 5.247508144327783、seller actual required compensation total 4.57848957698266、buyer official payment total 4.57848957698266、seller official compensation total 4.57848957698266、buyer realized gain total 0.6690185673451232、seller realized gain total 0.31359974220990344、**全 7 当事者 satisfied**。

全 7 Visit で Candidate passage timestep と Actual passage timestep は一致。一方 assigned rank と Actual node passage rank は完全一致ではなく、**moved earlier 4、rank exact 1、moved later 2、rank difference total 4**。各当事者の通過時刻予測が一致していても、当事者外 Visit を含む Node 全体順位では挿入・前後関係差が生じ得る。

**取引 2**（T=598、Node `g_2_1`、buyer 6、seller 1、`evaluation_unavailable`）:

- buyer 6 Visit、seller 1 Visit の全 7 Visit が evaluation end まで Actual passage 未観測
- actual 経済値、Actual 順位、実現利得は評価不能
- 公式支払・補償は 0
- Candidate 予測上の取引として成立しているが、**実現効果の評価には使用できない**

### 27.11 5,000 台 TVT-MP の Link 収容状態（T=599）

**内部 Link（120 本、理論収容 9,600 台）:** Vehicle 2,101 台、aggregate occupancy 0.21885416666666666、100%以上 0、90%以上 6、75%以上 18、50%以上 26。

**外部→内部 connector（24 本、理論収容 1,440 台）:** Vehicle 1,224 台、aggregate occupancy **0.85**、100%以上 0、90%以上 **13**、75%以上 22、50%以上 22。

**内部→外部 connector（24 本）:** Vehicle 14 台、aggregate occupancy 0.009722222222222222、50%以上 0。

**全 Link:** Vehicle 3,339 台、aggregate occupancy 0.2675480769230769、100%以上 0、90%以上 19、75%以上 40、50%以上 48。

代表的な高収容流入 connector: `bottom_4_to_g_5_4` 58/60、`right_0_to_g_0_5` 57/60、`left_0_to_g_0_0` 56/60、`left_5_to_g_5_0` 56/60、`top_0_to_g_0_0` 56/60。

ネットワーク全体が満杯なのではなく、**外部→内部 connector** とその直後の一部内部 Link が**局所的に**高収容となった。

### 27.12 FCFS 同条件対照 trial

**条件:** Vehicle 5,000 台、departure T=0〜500、simulation T=0〜599、`TMAX = 600`、内部 36 Node を FCFS、clearance 1。その他 network・需要は TVT-MP 5,000 台 benchmark と同じ。**正式な方式性能比較ではない。Vehicle 単位 paired 比較ではない。**

**Vehicle state:** end = 513、run = 3,285、wait = 1,202、not completed = 4,487。

**Link 収容:**

| 区分 | Vehicle 数 | aggregate occupancy | 90%以上 Link |
|------|------------|---------------------|--------------|
| 内部 Link | 2,009 | 0.20927083333333332 | 8 |
| 外部→内部 connector | 1,258 | 0.8736111111111111 | 12 |
| 内部→外部 connector | 18 | 0.0125 | — |
| 全 Link | 3,285 | 0.26322115384615385 | 20 |

**timing（保存値）:** finalize 14.852459417073987 秒、`exec_simulation` 3.4127832499798387 秒、seconds per evaluation timestep 0.005687972083299731、`pre_manifest_script_total` 18.329434458049946 秒、final script total 18.330203082994558 秒。

### 27.13 TVT-MP と FCFS の集計比較

**FCFS − TVT-MP（reference）:**

- completed = **−63**
- run = **−54**
- wait = **+117**
- 外部→内部 connector aggregate occupancy = **+0.023611111111111138**
- 外部→内部 connector の 90%以上 Link 数 = **−1**
- 内部 Link aggregate occupancy = **−0.009583333333333333**

**解釈:**

- FCFS でも外部→内部 connector が **87.36%** まで埋まり、wait **1,202 台**が発生した。
- 入口 connector 高収容と大量 wait は **TVT-MP 固有ではない**。
- 主因は、5,000 台を T=0〜500 へ投入した**高需要条件**と、単車線 6×6 network の入口・交差点処理能力である可能性が高い。
- TVT-MP は FCFS より completed **63 台多く**、wait **117 台少なく**、外部→内部 connector 上が **34 台少なく**、内部 Link 上が **92 台多かった**。
- 短期集計では TVT-MP が入口目詰まりを**特に悪化させた証拠はない**。むしろ TVT-MP が入口から内部へやや多く送り込んだように見える。
- 乱数消費順と route choice が方式間で変わり得るため、**TVT-MP の正式な性能優位とは結論しない**。

### 27.14 計算量に関する暫定原因

FCFS では同じ 5,000 台・600 timestep の traffic update が約 **3.41 秒**で完了した。TVT-MP の長時間化を**交通渋滞そのものだけ**では説明できない。

TVT-MP では 36 Node で反復的に次を行う: full World の Baseline 複製、baseline horizon 30 の仮想計算、Candidate Visit 集合形成、最大 N=10 の Candidate 検討、Candidate 局所仮想計算、経済評価と順位確定。

現時点ではこれらの反復が極端な計算量の**主因である可能性が高い**。詳細 profile は**未実施**であり、特定関数や処理を正式なボトルネックと断定しない。**production の最適化や近似化は未採用・未実装**である。

### 27.15 現時点の設計判断

- **production は変更しない**。
- **5,000 台全車完走 TVT-MP trial** へ直進しない。
- **10,000 台 TVT-MP trial** へ進まない。
- 5,000 台条件は、入口側を強く過飽和にする**高需要ストレス条件**としては有用である。
- 通常需要の方式性能を代表する条件としては**過大な可能性**がある。
- 5,000 台という総台数より、**T=0〜500 への集中投入**が重要な要因である。
- 同じ 5,000 台でも departure 期間を延長すれば、入口飽和を緩和できる可能性がある。
- **1,000 台 trial と同じ平均投入強度**（vehicles per timestep）を保った条件設計を、将来の方式比較前に検討する。
- 1,000 台 trial は departure T=0〜500 であり、平均投入強度は**概ね 2 台/timestep** である。
- 5,000 台を同じ平均投入強度 2 台/timestep へ揃えるなら、departure 期間は**概ね 2,500 timestep** となる（算術上の換算。実行済み条件ではない）。
- 上記は**将来条件の候補**であり、departure 期間延長 trial は**未作成・未実行**である。
- **次の優先対象は未決定**である。候補は次のとおり（いずれかへ自動的に進まない）。
  - 台数を調整した中間規模 trial
  - 5,000 台の departure 期間延長 trial
  - TVT-MP 計算量 profile
- **利用者判断前に**、上記候補のいずれかへ自動的に進まない。
- arrival tiebreaker 等の production 改修（§26）は、本節のスケーリング結論と**独立**して扱う。

### 27.16 未完了事項

**区別（現時点の確定事項）:**

- **profiling は未実施**である。
- **ボトルネックは未確定**である。
- **production 最適化は未採用・未実装**である。
- **5,000 台全車完走 trial** と **10,000 台 trial** へ**直進しない**（§27.15 の設計判断）。

**既存の未完了項目（維持）:**

- 5,000 台・**全車完走**を要求する正式 TVT-MP trial
- 10,000 台 TVT-MP trial（既存 FCFS 高需要 test 想定条件）
- TVT-MP 内部処理の詳細 **profiling** とボトルネック特定
- `perf_counter`、UXsim computation time、Mac sleep／lock の関係の独立検証
- FCFS と TVT-MP の**正式な方式性能比較**（common random numbers、paired 設計を含む）
- 5,000 台条件の**需要緩和版**（departure window 延長等）での再 benchmark
- 保存済み 79685 秒を再現可能なベンチマーク CPU 時間として登録すること

**追加の未完了項目:**

- 台数を調整した中間規模 trial
- 複数 seed による確認
- signalized UXsim の同一短期条件対照
- BATCH の同一短期条件対照
- full World copy の実行回数と所要時間
- Baseline 計算の実行回数と所要時間
- Candidate 形成数
- Candidate 局所仮想計算の実行回数と所要時間
- Node 別計算負荷
- timestep 別計算負荷
- 交通状態と計算負荷の関係
- 計算量改善方針
- production 最適化の採否
- 通常需要条件と高需要ストレス条件の正式な区別
- 論文での実験条件の位置づけ

### 27.17 将来の再開手順

1. 本 **§27** を読む。
2. 進捗第4巻の最新再開地点 **§17** を読む（**§16** は 2026-10-31 の歴史的記録）。**§16 執筆時点では §17 未追記**だった場合は各 trial 出力を正本とする。
3. 1,000 台 TVT-MP、5,000 台 TVT-MP、5,000 台 FCFS の `manifest.json` と `run_summary.txt` を確認する。
4. execution time の**時計差**（`perf_counter`、UXsim computation time 等）と **Mac sleep 条件**を再確認する（§27.9）。
5. 次の対象を、**台数調整**、**departure 期間延長**、**計算量 profile** から**利用者が決定**する（§27.15。未決定のまま自動進行しない）。
6. **production 変更を前提にしない**。
7. 計算量 profile を行う場合は、最初に **read-only な診断計画**を作る（production 改修を含めない）。
8. 長時間 trial は **Terminal** で実行し、**開始時から**アイドルスリープ防止を行う。標準例:

   ```text
   caffeinate -i python <trial_script.py>
   ```

   **既に実行中の process へ後付け**する場合**だけ**、次を用いる（開始時標準と混同しない）:

   ```text
   caffeinate -i -w <PID>
   ```

9. Cursor には、編集・実装に**不可欠な調査だけ**を行わせる。
10. **py_compile**、**static validation**、**simulation**、**grep**、**Git 操作**は Cursor に任せず **Terminal** で行う。
11. 詳細設計正本と進捗メモの**双方への反映要否**を、節目ごとに確認する。
12. §26（arrival tiebreaker）と本節（スケーリング）の論点を混同しない。
13. production・既存 trial を変更せず、必要なら **新規 research_scripts** を追加する。
14. 結果を本設計正本 §27 または進捗メモへ追記する際、本節の「非 paired 比較」「非正式性能比較」の位置づけを維持する。

**検索語（本 §27 へ到達するための目安）:**

- 6×6 grid
- high demand
- 5000 vehicles
- 1000 vehicles
- scaling benchmark
- entry connector saturation
- external to internal connector
- wait vehicles
- FCFS comparison
- TVT-MP runtime
- World copy
- Baseline computation
- Candidate local computation
- over-saturated demand
- departure 0 500
- 計算量
- 入口目詰まり
- 外部リンク渋滞
- 高需要ストレス条件
- 未完了
- production変更なし

**最新（2026-11-01）:** 3,000 台 FCFS 需要条件選定・TMAX=5000 完走確認の設計正本は **§28**。進捗第4巻の最新再開地点は **§17**（本 §27 は 5,000 台スケーリングの歴史的記録として維持）。

---

## 28. 3,000台・全Link 200m・60km/h条件のFCFS需要選定と完走期間検証（2026-11-01）

**検索語（本 §28 へ到達するための目安）:** 3,000台、3台/timestep、2.5台/timestep、200m Link、60km/h、capacity_in、capacity_out、臨界密度、FCFS完走確認、TMAX=5000、最終完走時刻、需要条件選定、通常需要、準高需要、高需要、入口飽和、内部Link混雑、TVT-MP評価期間、departure 999、completion check、vehicle plan digest。

### 28.1 作業の目的と位置づけ

- 直前の **5,000 台・departure T=0〜500** 条件（高需要ストレス条件）は、外部→内部 connector の局所飽和と大量 **wait** が発生しており、**通常需要**の研究代表条件としては投入集中が過大な可能性があった（§27 参照。本節では改めて位置づけのみ）。
- **3,000 台 TVT-MP trial** へ直進せず、計算の軽い **FCFS** で、(1) 道路条件、(2) 投入率、(3) departure 終了時の交通状態、(4) **全車完走時刻**（**TMAX=5000** completion check）を順に確認した。
- **production**、既存 trial、既存 test、既存出力は変更せず、すべて **新規別スクリプト** と **新規別出力 directory** で検証した。
- 今回の目的は **TVT-MP の性能優劣**を測ることではなく、将来の **3,000 台 TVT-MP trial** に用いる **需要条件**、**evaluation end**、**internal TSIZE**、**観測期間**、**計算量見積り**の基礎条件を決めることである。
- **3,000 台 TVT-MP 本体**は、**まだ作成も実行もしていない**。

### 28.2 当初の3,000台・2.5台/timestep条件（400m / 300m / 20m/s）

**スクリプト:** `research_scripts/run_fcfs_6x6_grid_3000_vehicle_departure_1200_evaluation_t1200_pretrial.py`

**出力 directory:** `research_outputs/trial/fcfs_6x6_grid_3000_vehicle_departure_1200_evaluation_t1200_pretrial_seed_0_demand_seed_42`

**条件:**

| 項目 | 値 |
|------|-----|
| Vehicle 数 | 3,000 台 |
| departure | T=0〜1,200 |
| evaluation end | T=1,200 |
| TMAX | 1,201 |
| World.T after simulation | 1,201 |
| 名目平均投入率 | **2.5 台/timestep** |
| 24 外部 OD Node 完全均等仮定 | **0.1041667 台/timestep・Node** |
| OD 配分 | OD 抽選により各 Node 均等ではない |
| 内部 Link 長 | 400 m |
| OD connector 長 | 300 m |
| free-flow speed | 20 m/s |
| jam density | 0.2 台/m |
| capacity_in / capacity_out | **未指定** |
| FCFS | 内部 36 Node、clearance 1 |
| random seed | 0 |
| demand generation seed | 42 |
| 最小 OD Manhattan distance | 5 |
| 経路 | free route choice、specified_route 不使用 |
| 観測 | **全車完走を要求しない**。T=1,200 投入終了時点 |

**結果（T=1,200）:**

- state: **end 1,702** / **run 1,297** / **wait 1**
- not completed: 1,298
- 内部 Link: 1,223 台、aggregate occupancy **0.12739583333333335**
- 外部→内部 connector: 53 台、occupancy **0.03680555555555556**
- 内部→外部 connector: 21 台、occupancy **0.014583333333333334**
- 全 Link: 1,297 台、occupancy **0.10392628205128206**
- 90% 以上: 0 本 / 75% 以上: 1 本 / 50% 以上: 8 本
- 最大 Link: **h_4_4_3**、70 台 / 80 台、occupancy **0.875**
- exec_simulation_seconds: **2.8749280829215422**
- final_script_total_seconds: 約 **17.4947**

**解釈（条件→結果）:**

- **5,000 台集中投入**のような **入口 connector 飽和**・大量 **wait** は発生しなかった（wait **1 台**）。
- **内部 Link** に局所混雑（最大 occupancy 0.875）。
- 道路条件が研究本番候補（**200 m / 60 km/h**）へ未調整のため **正式採用せず**。

### 28.3 道路条件の再検討（全 Link 200m・60km/h・capacity_in/out 未指定）

**採用した研究本番候補:** 全 **168 directed Link** **200 m**、**60 km/h**（16.666… m/s）、κ=0.2、τ=1、単車線、merge 1、FCFS clearance 1、**capacity_in/out 未指定**。

**jam-density 理論収容:** 40 台/Link；内部 4,800；各 connector 方向 960；合計 **6,720 台**。

**capacity_in/out 判断:** FD 容量と別の **Link 境界制約**。均質 Link へ **1,500 台/h** を一律設定すると **人工ゲート**解釈となり FCFS 競合と混在。**参考値として保持**、今回 **trial では未設定**。**production 変更なし**。

### 28.4 FD容量・臨界密度・occupancy の意味

**条件:** u=16.6666666667 m/s、κ=0.2 台/m、τ=1 s、**w=5 m/s**。

**FD 容量:** q_max = u·w·κ/(u+w) ≈ **0.7692307692 台/s** ≈ **2769.230769 台/h**。q=k·v；自由流 q=k·u。

**臨界密度:** k* = q_max/u ≈ **0.04615384615 台/m** ≈ **46.15384615 台/km**（≈21.67 m/台）。

**200 m Link:** 臨界密度相当 ≈ **9.230769 台**（整数 snapshot では **≥10 台**で臨界密度相当以上と集計）。jam-density 40 台に対し臨界密度 ≈ **23.0769% occupancy**。**90% occupancy = 36/40** は臨界密度を超える **強い滞留**。

**集計方針:** 臨界密度相当以上、50%、75%、90% を分離。**snapshot Vehicle 数のみ**で動的状態を完全断定しない。

**capacity_in/out 未指定時の診断上 UXsim 自動値:** ≈**1.538461538 台/s**（2×q_max）。trial は **明示設定していない**。

### 28.5 2.5台/timestep・新道路条件 pretrial（T=1,200）

**スクリプト:** `research_scripts/run_fcfs_6x6_grid_3000_vehicle_all_links_200m_speed_60kph_departure_1200_evaluation_t1200_pretrial.py`

**出力:** `research_outputs/trial/fcfs_6x6_grid_3000_vehicle_all_links_200m_speed_60kph_departure_1200_evaluation_t1200_pretrial_seed_0_demand_seed_42`

**結果:** end 1,599 / run 1,400 / wait 1；内部 Link **1,331 台**、occupancy **0.27729166666666666**；外部→内部 connector **54 台**、occupancy **0.05625**；内部→外部 connector **15 台**、occupancy **0.015625**；全 Link **1,400 台**、occupancy **0.20833333333333334**。

**Link 閾値集計（T=1,200）:**

- **内部 Link:** 臨界密度相当以上 **46 本** / 50% 以上 **30 本** / 75% 以上 **19 本** / 90% 以上 **1 本** / 100% 以上 **0 本**
- **外部→内部 connector:** 臨界密度相当以上 **0 本** / 50% 以上 **0 本** / 75% 以上 **0 本** / 90% 以上 **0 本**
- **内部→外部 connector:** 臨界密度相当以上 **0 本** / 50% 以上 **0 本** / 75% 以上 **0 本** / 90% 以上 **0 本**

**整合:** 1,599 + 1,400 + 1 = 3,000；1,331 + 54 + 15 = 1,400（run 数＝全 Link 上 Vehicle 数）。

最大 Link **h_5_1_2** 0.9；exec **3.1263249160256237 s**；final 約 **17.6753 s**。

**解釈:** **入口余裕**（wait 1）を維持しながら **内部Link** に広範な混雑が形成された。**入口飽和・大量 wait なし**。**TVT-MP 評価期間**候補として有望 → **3 台/timestep** も比較。

### 28.6 3台/timestep条件を選ぶための需要設計

- 3,000 台を **1,000 simulation timestep**（時刻 0,1,…,999）へ投入：**departure T=0〜999**。
- 名目平均投入率 **3,000/1,000 = 3 台/timestep**。
- 24 外部 OD Node へ完全均等配分した場合の名目 **3/24 = 0.125 台/timestep・Node**（**実 OD は random sampling で非均等**）。
- **departure time は乱数抽選しない**。3,000 台を T=0 から T=999 まで等間隔配置。使用式:

```text
departure_time = DEPARTURE_START + (
    (DEPARTURE_END - DEPARTURE_START)
    * len(plans)
    / max(NUM_VEHICLES - 1, 1)
)
```

- 最初の Vehicle **0**、最後 **999**。隣接間隔 **999/2999 ≈ 0.33311 timestep**。
- OD 抽選順序・組合せ・seed・最小 Manhattan distance 等は維持。**T=0〜1,200 版**とは **vehicle_plan_sha256 不一致**。**T=999 pretrial** と **TMAX=5000 completion check** では **digest 一致**（§28.10）。

### 28.7 3台/timestep・T=999 pretrial

**スクリプト:** `research_scripts/run_fcfs_6x6_grid_3000_vehicle_all_links_200m_speed_60kph_departure_999_evaluation_t999_pretrial.py`

**出力 directory:** `research_outputs/trial/fcfs_6x6_grid_3000_vehicle_all_links_200m_speed_60kph_departure_999_evaluation_t999_pretrial_seed_0_demand_seed_42`

**条件:** 3,000 台、departure T=0〜999、evaluation end **T=999**、TMAX=1,000、World.T=1,000、名目 **3 台/timestep**、全 Link **200 m**、**60 km/h**、**capacity_in/out 未指定**、**全車完走を要求しない**。

**結果（T=999）:**

- end **1,059** / run **1,940** / wait **1** / not completed **1,941**
- 平均速度（T=999 付近）**1.7 m/s**
- 内部 Link **1,731 台**、occupancy **0.360625**
- 外部→内部 **200 台**、occupancy **0.20833333333333334**
- 内部→外部 **9 台**、occupancy **0.009375**
- 全 Link **1,940 台**、occupancy **0.28869047619047616**
- **臨界密度以上:** 内部 **59** / 外部→内部 **9** / 全 **68**
- **50% 以上:** 内部 **44** / 外部→内部 **4** / 全 **48**
- **75% 以上:** 内部 **30** / 外部→内部 **0** / 全 **30**
- **90% 以上:** 内部 **5** / connector **0** / 全 **5**
- **100% 以上:** **0 本**

**上位 Link（例）:** h_0_5_4・v_3_2_0 **38 台（0.95）**；v_4_3_0・v_4_5_2 **37 台（0.925）**；v_5_4_2 **36 台（0.9）**；**0.875** の内部 Link 複数。

**実行時間:** exec_simulation **2.7421296659158543 s**；seconds_per_simulated_timestep **0.0027421296659158544**；final_script_total 約 **17.2802 s**。

**整合:** 1,059+1,940+1=3,000；1,731+200+9=1,940（run＝全 Link 上 Vehicle 数）。

**解釈（条件→結果）:**

- **2.5 台/timestep**（§28.5）より **内部Link混雑**が明確に強い（occupancy 0.361 vs 0.277）。
- **外部→内部 connector** にも混雑が現れたが **wait 1 台**。**入口外大量待機**ではない（connector **75%/90% 以上 0 本**）。
- 内部 120 本中 **59 本（≈49.2%）** が **臨界密度**相当以上；**44 本（≈36.7%）** が **50% 以上**；**30 本（25%）** が **75% 以上**；**5 本（≈4.2%）** が **90% 以上**。
- **100% Link**・**大量 wait** はなく、**強い混雑**だが network 破綻ではない。
- **TVT-MP** の交差点競合・順位交換を十分発生させうる **主たる需要候補**（§28.8）。

### 28.8 2.5台/timestep と 3台/timestep の比較

| 指標 | 2.5 台/timestep（T=1,200） | 3 台/timestep（T=999） |
|------|---------------------------|------------------------|
| end | 1,599 | 1,059 |
| run | 1,400 | 1,940 |
| wait | 1 | 1 |
| 内部 occupancy | 0.27729166666666666 | 0.360625 |
| 外部→内部 occupancy | 0.05625 | 0.20833333333333334 |
| 内部 臨界密度以上 | 46 本 | 59 本 |
| 外部→内部 臨界密度以上 | 0 本 | 9 本 |
| 全 Link 50% 以上 | 30 本 | 48 本 |
| 全 Link 75% 以上 | 19 本 | 30 本 |
| 全 Link 90% 以上 | 1 本 | 5 本 |
| 全 Link 100% 以上 | 0 本 | 0 本 |

**留保:** **2.5 台/timestep** は **T=1,200**、**3 台/timestep** は **T=999** という、それぞれの **departure 終了時点**の比較である。**同一絶対時刻**の比較ではない。今回の目的は投入終了時の network 蓄積状態を比較することなので、この比較目的には適合する。**正式な旅行時間・性能優劣比較には使用しない**。

**判断:** **3 台/timestep** を主候補；**2.5** は感度分析；**5,000 集中**はストレス；需要分類名 **未確定**（**強い混雑**は明記）。

### 28.9 TMAX=5000 FCFS完走確認 trial

**スクリプト:** `research_scripts/run_fcfs_6x6_grid_3000_vehicle_all_links_200m_speed_60kph_departure_999_tmax_5000_completion_check.py`

**出力 directory:** `research_outputs/trial/fcfs_6x6_grid_3000_vehicle_all_links_200m_speed_60kph_departure_999_tmax_5000_completion_check_seed_0_demand_seed_42`

**目的:** T=999 の departure 終了 snapshot は **既存 T=999 pretrial 出力を正本**（**再取得・分割 exec・hook なし**）。**1 回**の `exec_simulation()` で **T=0〜4,999** を実行し、**全車正常完走成否**と **最終完走時刻**を測定。**TVT-MP 性能比較ではない**。

**固定条件:** departure T=0〜999、TMAX=**5,000**、final observation **T=4,999**、World.T=**5,000**；Vehicle plan は T=999 pretrial と同一；200 m / 60 km/h；**capacity_in/out 未指定**。

**production 原典（正常完走）:** `state=="end"` かつ `arrival_time≥0`（timestep 整数）。**abort**（`arrival_time=-1`）は完走に含めない。`exec_simulation` は **TSIZE−1 まで進行**（早期終了しない）。

**結果（T=4,999）:**

- state **end 3,000**；normally completed **3,000**；not normally completed **0**
- all_vehicles_normally_completed_by_final_observation=**True**
- completion_status=**all_vehicles_normally_completed_by_t4999**
- latest_observed_completion_timestep=**last_vehicle_completion_timestep=2,296**
- post_departure_clearance_timesteps=**2,296−999=1,297**
- last_completion_vehicle_count=**1**；last completion vehicle=**veh_2818**
- abort_count=**0**
- 全 Link 上 Vehicle **0**（内部・connector 各 0）；**臨界密度以上・50%/75%/90%/100% 以上すべて 0 本**

**実行時間:** exec_simulation **5.314151040976867 s**；seconds_per_simulated_timestep **0.0010628302081953733**；final_script_total 約 **20.2047 s**。

**進行（コンソール目安）:** T=600: 1,205 台・1.7 m/s；T=1,200: 1,680 台・1.5 m/s；T=1,800: 522 台・4.3 m/s；T=2,400 表示 0 台—**実最終完走 T=2,296**；T=2,297〜4,999 は **空 network** を進行。

### 28.10 Vehicle plan 同一性

**SHA-256:** `0b1fc2d2b084c3c5ce94d0ec0c476de4b2c60d40543f58f789dd644d1e3d71d9`（T=999 pretrial ≡ completion check）。

### 28.11 現時点の正式な設計判断

**採用候補（将来の 3,000 台 TVT-MP trial の需要・道路）:** 3,000 台、departure **T=0〜999**、名目 **3 台/timestep**（24 外部 OD 完全均等仮定 **0.125 台/timestep・Node**、**実配分非均等**）、全 Link **200 m**、**60 km/h**、κ=0.2、τ=1、**capacity_in/out 未指定**、単車線、merge priority 1、min OD Manhattan distance 5、free route choice、random seed 0 / demand generation seed 42。

**FCFS 事前検証と将来 TVT-MP 制御の区別:**

- 今回の **4 本の FCFS 事前 trial** では、内部 **36 Node** を **FCFS**、**clearance 1** として、上記 **道路・需要条件**下の交通状態と **FCFS 完走時刻**（§28.9）を実測した。
- **将来の 3,000 台 TVT-MP trial** では、内部 **36 Node** を **TVT-MP 制御対象**とする候補である。**TVT-MP でも clearance 1 を維持する候補**である。
- **3,000 台 TVT-MP 本体**は **未作成・未実行**である。**正式 evaluation end**、**internal TSIZE**、**VOT 付与**、**VOT seed** は **未決定**である。
- **FCFS による事前検証で道路・需要条件を選定したこと**は、将来の TVT-MP trial でも **内部 36 Node を FCFS にする**という意味 **ではない**。

**需要の位置づけ:** **3 台/timestep** を **主候補**；**2.5 台/timestep** は **感度分析候補**；**5,000 台集中**は **ストレス条件**；**通常需要/準高需要/高需要** の名称は **未確定**（**強い混雑**は明記）。**3,000 台 TVT-MP 本体は未作成・未実行**。

**道路:** **1,500 台/h** を Link 境界へ **設定しない**。FD 容量 ≈**0.76923 台/s**。実 network 処理能力は Node 競合・clearance・下流空間・経路集中等を含み **FD 容量そのものと一致しない**。**1,500 台/h** は **参考値**として残す。

### 28.12 TVT-MP 評価期間への含意

- FCFS **最終完走 T=2,296**。departure 終了 **T=999** から **1,297 timestep** で交通解消。
- 将来 **TVT-MP evaluation end** は **少なくとも T=2,296 を考慮**する必要がある。
- **FCFS 最終完走時刻を evaluation end へそのまま採用しない**（TVT-MP では順位変更・乱数消費順・baseline/candidate・通過時刻が変わり得る）。
- **baseline horizon 30** と評価余裕を要検討。
- **3,000 台・強混雑**を T=2,296 以上まで **TVT-MP 全実行**するのは **高リスク**（§27: 1,000 台 TVT-MP 1,000 timestep 約 **7,620 s**、5,000 台 TVT-MP T=599 約 **79,685 s**）。
- **profiling** または **短期 benchmark** を先行する可能性が高い。**正式 evaluation end / internal TSIZE は未決定**。**3,000 台 TVT-MP 本体へ自動進行しない**。

### 28.13 実装・検証中に修正した軽微事項

- 200 m / 60 km/h 版 **static validation** に旧契約値（400 m / 300 m 等）が一部残っていたため、**200 m 契約へ限定修正**した。
- `_critical_density_vehicle_count_for_length` が同一内容で **重複定義**されていたため、**1 定義へ整理**した。
- 説明文 **空白欠落**（whenall、link).It、singleexec_simulation、400 m/ 300 m、all_vehicles_normally_completed_by_final_observationis False）を **スクリプト側で限定修正**した。
- static validation の **禁止文字列検査**が検査コード自身を **自己検出**したため、禁止パターンを **実行時 `+` 連結**で組み立てる方式へ修正した。
- これらは **説明文または検証コードの修正**であり、**既に生成済みの数値結果**、Vehicle plan、Link 集計、**最終完走時刻**には影響しない。
- **既存出力**は実行証跡として **変更・再生成していない**。
- completion-check 等のスクリプト修正後、**py_compile は通過**した（作業ログ上）。
- **既存出力 directory がある**ため、修正後の **static validation** は **上書き防止契約**との衝突を避けて **再実行していない場合がある**。
- 各 trial は **実行前**の static validation を通過している。

### 28.14 出力ファイルと再開時参照先

**スクリプト:**

1. `research_scripts/run_fcfs_6x6_grid_3000_vehicle_departure_1200_evaluation_t1200_pretrial.py`
2. `research_scripts/run_fcfs_6x6_grid_3000_vehicle_all_links_200m_speed_60kph_departure_1200_evaluation_t1200_pretrial.py`
3. `research_scripts/run_fcfs_6x6_grid_3000_vehicle_all_links_200m_speed_60kph_departure_999_evaluation_t999_pretrial.py`
4. `research_scripts/run_fcfs_6x6_grid_3000_vehicle_all_links_200m_speed_60kph_departure_999_tmax_5000_completion_check.py`

**主要出力 directory（`research_outputs/trial/` 配下）:**

- `fcfs_6x6_grid_3000_vehicle_departure_1200_evaluation_t1200_pretrial_seed_0_demand_seed_42`
- `fcfs_6x6_grid_3000_vehicle_all_links_200m_speed_60kph_departure_1200_evaluation_t1200_pretrial_seed_0_demand_seed_42`
- `fcfs_6x6_grid_3000_vehicle_all_links_200m_speed_60kph_departure_999_evaluation_t999_pretrial_seed_0_demand_seed_42`
- `fcfs_6x6_grid_3000_vehicle_all_links_200m_speed_60kph_departure_999_tmax_5000_completion_check_seed_0_demand_seed_42`

**各 directory 主要ファイル:** `link_occupancy_at_t*.csv`、`vehicle_state_summary.csv`、`vehicle_plan_audit.json`、`manifest.json`、`run_summary.txt`

### 28.15 未完了事項と次の作業

**未作成・未実行:** 3,000 台 **TVT-MP 本体** trial、3,000 台 **TVT-MP 短期 benchmark**、3,000 台条件の **TVT-MP profiling**、**正式 evaluation end**、**正式 internal TSIZE**、TVT-MP 用 **VOT 付与と VOT seed 確認**、TVT-MP 出力、3,000 台条件の TVT-MP 結果、**複数 seed** 検証。

**次の作業:** 3,000 台 TVT-MP 本体へ **直進しない**。先に **計算量 profile** か **短期 benchmark** かを **利用者判断**する。判断材料: FCFS **最終完走 T=2,296**、T=999 時 **run 1,940 台**、内部 Link **59 本**が **臨界密度**以上、全 Link **90% 以上 5 本**、§27 の **1,000 台 TVT-MP 1,000 timestep 約 7,620 s**、**5,000 台 TVT-MP T=599 約 79,685 s**。**production 最適化・arrival tiebreaker 改修・乱数源分離へ自動進行しない**。

**利用者へ明示する判断:** profiling 先行か／短期 benchmark の evaluation end／正式 TVT-MP evaluation end／internal TSIZE／全車完走 trial か限定 benchmark か／baseline horizon 30 を含む余裕／複数 seed のタイミング。

**歴史的注記（§28 執筆時点の未完了記述との関係）:** 上記 §28.11・§28.15 は **2026-11-01 前半**（FCFS 需要選定完了時点）の記録である。**その後**、§28 で採用候補とした 3,000 台・departure T=0〜999・全 Link 200 m・60 km/h・capacity_in/out 未指定条件について、3,000 台 **TVT-MP** の短期 benchmark、profiling、Candidate **共有直列化** production 最適化、最適化前後 **完全一致**再検証まで実施した。**最新の設計正本は §29**（本 §28 の過去記録は削除・改番しない）。

---

## 29. 3,000台TVT-MP計算量診断とCandidate共有直列化production最適化（2026-11-01）

**検索語（本 §29 へ到達するための目安）:** 3,000台TVT-MP、短期benchmark、T=0〜299、profiling、T=96、World.copy、dill、pickle、直列化、復元、Candidate局所仮想計算、FIFO True候補、共有直列化、Candidate独立性、RNG不変、production最適化、完全一致、CSV完全一致、3.84倍、73.98%削減、816取引、200m Link、60km/h、N=10、baseline horizon 30、計算時間短縮、ボトルネック、Python可読性。

### 29.1 作業の目的と位置づけ

- §28 で採用候補とした **3,000 台**、departure **T=0〜999**、全 Link **200 m**、**60 km/h**、**capacity_in/out 未指定**の条件について、3,000 台 **TVT-MP 本体**（長期 evaluation）へ **直進せず**、通常実行の **短期 benchmark** を先行した。
- **profiling** とは「**なぜ重いか**を調べる診断」、**短期 benchmark** とは「**どの程度重いか**を通常 `exec_simulation` で測る trial」と区別した。
- 最初に **通常実行**で計算規模を測り、重いことが確認された場合 **だけ**、最短範囲の profiling へ進む方針を採用した。
- 今回の系列は **研究評価（TVT-MP の優劣断定）** ではなく、長時間 trial を **現実的な wall-clock** で実行できるようにするための **計算量診断・production 最適化**である。
- 既存 production を **推測で**最適化せず、**通常 benchmark → 単一 timestep profiling → 共有直列化 A/B 診断 → production 実装 → 関連 test → T=0〜299 全体再検証 → CSV 独立比較**の順で進めた。
- **Python 初心者**が後から **処理順**（入力検証 → 直列化 → 復元 → 局所状態構築 → 局所仮想計算）を追える **可読性**を必須条件とし、高度で巧妙な短縮実装や **暗黙的 cache**（global cache、World 属性 cache、timestep またぎ cache）は採用しなかった。

### 29.2 最適化前T=0〜299短期benchmark

**スクリプト:** `research_scripts/run_tvt_mp_6x6_grid_3000_vehicle_200m_60kph_eval_300_timestep_short_benchmark.py`

**scenario / 出力 directory:** `tvt_mp_6x6_grid_3000_vehicle_200m_60kph_eval_300_timestep_short_benchmark_candidate_limit_10_seed_0_vot_seed_1`（`research_outputs/trial/` 配下）

**条件（§28 採用候補道路・需要に TVT-MP 制御・VOT を付与）:**

| 項目 | 値 |
|------|-----|
| Vehicle 数 | 3,000 台 |
| departure | T=0〜999（名目 **3 台/timestep**） |
| demand generation seed | 42 |
| traffic seed | 0 |
| VOT seed | 1 |
| 全車参加 | はい |
| true VOT = declared VOT | はい |
| evaluation | **T=0〜299** |
| simulated evaluation timestep 数 | **300** |
| baseline horizon steps | **30** |
| internal TSIZE | **330** |
| simulation 後 World.T | **300** |
| Link | 全 **168** 本 **200 m** |
| free-flow speed | **60 km/h**（16.666… m/s） |
| jam density | **0.2 台/m** |
| reaction time | **1 s** |
| capacity_in / capacity_out | **未指定** |
| TVT-MP 対象 | 内部 **36 Node** のみ |
| clearance | **1** |
| Candidate Visit 数上限 **N** | **10** |
| 経路 | free route choice、specified_route 不使用 |
| Python recursion limit | **50,000** |
| profiling | **なし** |
| `world.exec_simulation()` | **1 回** |
| 全車完走 | **要求しない** |
| transaction_count ≥ 1 | **一般契約として要求しない** |

**結果（構造化集計・manifest 正本）:**

- **transactions:** **816** 件
- **Vehicle state:** end **318** / home **2,099** / run **580** / wait **3**（合計 **3,000**）
- **completed:** 318 / **not completed:** 2,682
- **scheduled departure reached:** **898** / **not reached:** **2,102**
- **vehicles on network（run/wait）:** **583**
- **internal Link 上 Vehicle:** **517** / **OD connector 上 Vehicle:** **63**
- **Link 上 Vehicle 合計 517+63=580** は **run** 数と一致（wait **3** は Link 上に載らない）
- **exec_simulation_seconds:** **6295.571890000021**
- **seconds_per_evaluation_timestep:** **20.985239633333403**
- **final_script_total_seconds:** **6310.222256791894**
- **output directory total bytes:** **1,613,662**
- **wall-clock 目安:** T=0〜299 のみで約 **1 時間 44 分 56 秒**
- 既存 **1,000 台** TVT-MP benchmark の 1 timestep 当たり時間に対し **per_timestep_runtime_ratio ≈ 2.7539**（参考比較。厳密なスケーリング法則ではない）

**Vehicle plan digest（SHA-256）:** `0b1fc2d2b084c3c5ce94d0ec0c476de4b2c60d40543f58f789dd644d1e3d71d9`

- **FCFS** T=999 pretrial / TMAX=5000 completion check（§28.10）と **完全一致**した。
- Vehicle 数、departure time、OD 生成順序、Origin、Destination、demand seed、生成式が同一である。
- FCFS 出力には **VOT がない**ため、FCFS との比較は **Vehicle plan digest** に限定する。

**解釈（条件→結果→判断）:**

- T=0〜299 は departure T=999 までの **交通立ち上がり期間**であり、T=999 付近の **強混雑**を代表 **しない**（§28.7 の T=999 snapshot とは別段階）。
- それでも約 **1 時間 45 分**を要したため、T=599、T=999、T=2,296 以上へ **直進**するのは **高リスク**と判断した。
- **単純比例**による長期実行時間の断定は **禁止**した（§27・§28.12 と整合）。

### 29.3 progress表示の留保

- 初回 benchmark では **`show_progress_deltat=100`** を設定した。
- UXsim の progress 設定は **実 World** だけでなく、Baseline / Candidate 用に **複製された仮想 World** にも引き継がれ、同じ **T=100、T=200、T=300** の表示が **多数**出た。
- これは **実 World** が同一時刻で停止したことを意味 **せず**、**複数の仮想 World** が同じ表示時刻へ到達したためである（表示回数 ≈ 実 World 1 回 + 当該 timestep の Baseline/Candidate 複製数に比例しうる）。
- 表示された **computation time** は UXsim 内部の累積情報であり、**正式な区間別 timing** ではない。
- 後の **再検証 trial**（§29.10）では **`show_progress_deltat=600`** へ戻した（evaluation T=0〜299 では通常 **T=0** と **終了時**のみの表示）。**交通・TVT-MP 条件は同一**で、**進捗表示量だけ**の変更である。
- **`INTERVAL_TIMING_AVAILABLE=False`** を維持した。
- **`exec_simulation` 分割**、**user_function**、**hook**、**per-timestep timing CSV** は **追加していない**。

### 29.4 departure分類898台と実状態901台の差

**現象:**

- **`scheduled_departure_reached_count`** は Vehicle plan 上の連続 **`departure_time`** について **`departure_time <= 299`** を判定し、**898** 台だった。
- **実状態**では **end + run + wait = 318 + 580 + 3 = 901** 台が evaluation end 時点で **home 以外の進行状態**（end/run/wait）または **network 関連状態**として観測される（reached 定義は **plan 上の連続値**、実状態集計は **UXsim state**）。

**差の 3 台（plan departure_time）:**

| Vehicle | departure_time（plan 連続値） |
|---------|-------------------------------|
| veh_898 | 299.133711237079 |
| veh_899 | 299.4668222740914 |
| veh_900 | 299.7999333111037 |

**原因（処理順・production 原典）:**

- UXsim production では **`departure_time_is_time_step` が False** の場合、実 World の departure timestep は
  **`int(departure_time / DELTAT)`**
  により **切り捨て**られる。
- **`DELTAT=1`** なので上記 3 台は plan 上は **> 299** だが、実 World では **departure timestep 299** となり、**T=299** で home から **wait** へ移った（§29.2 の wait **3** と整合）。

**結論:**

- **898 対 901** は **不整合ではなく**、
  - **Vehicle plan 上の連続値分類**（`departure_time <= EVALUATION_END_TIMESTEP`）
  - **UXsim 内部の整数 departure timestep**
  の **定義差**である。
- **`scheduled_departure_reached_count`** は **実際に network へ進入した台数**を **直接意味しない**。
- **実状態の評価**には **`vehicle_state_counts`**、Link 上 Vehicle 数、completed 等を用いる。
- **production** および **Vehicle plan 生成式**は **変更していない**。

### 29.5 最短profiling設計

**診断スクリプト:** `diagnostics/order_control/tvt_mp_3000_vehicle_t96_single_timestep_profile.py`

**出力 directory:** `research_outputs/diagnostic/tvt_mp_3000_vehicle_t96_single_timestep_profile_seed_0_vot_seed_1`

**設計方針:**

- 過去に **全 World baseline 基盤**の profiling 実績があったが、**現在の TVT-MP 全体**（Candidate 局所仮想計算・FIFO 検査・N=10 等）を網羅したもの **ではなかった**。
- 過去 profiling を **全面レビュー**するのではなく、**既知の cProfile 測定方法だけ**を再利用し、**現在の TVT-MP** を **最短範囲**で profile した。
- 既存 **816 取引**について、**単一 timestep** で取引数が最多だった **T=96** の **8 取引**を **代表時刻**とした。
- **T=0〜95** は profiler **なし**で通常実行。
- **T=96 の 1 timestep だけ**を **cProfile** で囲んだ。
- **T=0〜99 全体**、**T=0〜299 全体**を profile **しなかった**（wall-clock の総量推定に cProfile 秒数を **使わない**方針）。
- **cProfile の秒数自体**は通常性能値として **使わず**、**累積時間（cumtime）** と **自己時間（tottime）** の **主要因特定**だけを使用した。

**profiling 結果（T=96 の 1 timestep、cProfile 全体）:**

| 項目 | 値 |
|------|-----|
| cProfile 計測区間 wall-clock 目安 | **126.189 s**（**T=0〜299 全体の exec 時間ではない**） |
| function calls | **642,089,037** calls（**545,284,990** primitive calls） |
| `run_tvt_mp_driver` | 約 **126.155 s**（支配） |
| **`World.copy()`** | **18 回**、累積約 **125.663 s** |
| **`dill.dumps()`** | **18 回**、累積約 **124.324 s** |
| **`dill.loads()`** | **18 回**、累積約 **1.331 s** |
| Baseline fork | **`World.copy()` 1 回**、累積約 **7.22 s** |
| Candidate **局所状態構築** | **17 Candidate**、累積約 **118.72 s** |
| Candidate **局所仮想前進** | **17 Candidate**、**215** virtual timestep、累積約 **0.198 s** |
| Vehicle.update、Node.transfer、route 処理、経済評価等 | **支配的でなかった** |

**結論（ボトルネック）:**

- 当該 timestep における CPU 時間の **ほぼ全体**が、**Candidate ごとの全 World 複製**に伴う **`dill` 直列化（dumps）** へ集中していた。
- **Candidate 仮想交通計算そのもの**は **非常に軽かった**。
- 最適化対象は **Candidate 数削減**、**horizon 短縮**、**取引ロジック** **ではなく**、**同一 real World snapshot の重複 `dill.dumps`** であると **確定**した。

### 29.6 FIFO True Candidateの意味

- **FIFO True Candidate** とは、同一 inlink 内の **物理的な先後関係を壊さず**、**Candidate 局所仮想計算**へ進める候補である。
- **FIFO False Candidate** は、同一 inlink 内の **追越し**等を生じうるため、重い **局所仮想計算**へ **進めない**（production の FIFO 検査契約）。
- **T=96** では **FIFO True Candidate が 17 件**存在した（profiling 時の inspection set）。
- **従来（最適化前）**は、この **17 件それぞれ**について **全 World** の **`dill.dumps` + `dill.loads`**（実装経路では **`World.copy()`** 起点）を行っていた。

### 29.7 共有直列化A/B診断

**診断スクリプト:** `diagnostics/order_control/tvt_mp_candidate_shared_serialization_ab.py`

**出力 directory:** `research_outputs/diagnostic/tvt_mp_candidate_shared_serialization_ab_seed_0_vot_seed_1_t96`

**比較方式:**

| 方式 | 内容 |
|------|------|
| **A（現行方式）** | FIFO True Candidate **ごと**に **`World.copy()`** → Candidate **ごと**に **`dill.dumps` + `dill.loads`** 相当 |
| **B（共有直列化）** | Candidate 集合の開始時に **`dill.dumps(real_W)` を 1 回** → Candidate **ごと**に **同じ bytes** から **`dill.loads`** → 各 Candidate は **独立した local World**（**local World 自体は共有しない**） |

**公正性（A/B 同一前提）:**

- 同じ **real_W snapshot**、同じ **FIFO inspection set**、同じ **rank state**、同じ **baseline fork result**
- **A→B** と **B→A** の **両順序**で実行
- 各条件前に **`gc.collect()`**
- **cProfile なし**、**production 未変更**（診断内のみ）

**wall-clock 結果（Candidate 局所状態構築部分の比較）:**

| round | A (s) | B (s) | speedup (A/B) | 短縮 (s) |
|-------|-------|-------|---------------|----------|
| 1 | 25.468520540976897 | 3.2518680000212044 | **7.831966285473711** | 22.216652540955693 |
| 2 | 25.87662420910783 | 3.1868181669851765 | **8.119893528028891** | 22.689806042122655 |
| **平均** | **25.672572375042364** | **3.2193430835031904** | **7.9744754470549495** | — |

**B 内訳（参考）:**

- **1 回の dumps:** round1 **1.3902505000587553 s** / round2 **1.4084241670789197 s**
- **17 回の loads:** round1 **1.7823060839436948 s** / round2 **1.7016391650540754 s**

**正確性（A/B 一致監査）:**

- **Candidate 結果完全一致**、**first difference なし**
- **17 local World** すべて **real_W と別 object**
- Candidate 間で **World、Node、Link、Vehicle、registry** が **別 object**、**mutation 漏れなし**
- **real_W 不変**、**traffic RNG 不変**、**order-control RNG 不変**、**shared bytes 不変**
- **A** は **17 dumps + 17 loads** 相当、**B** は **1 dumps + 17 loads**
- 判定: **`promising_for_production_design_review`**、`shared_serialization_candidate_is_promising=True`

**数値の混同禁止:** 本節の **約 7.97 倍**は **T=96・Candidate 集合部分**の A/B。**T=0〜299 全体**の通常 exec 短縮（§29.10 の **約 3.84 倍**）とは **別尺度**である。

### 29.8 production実装

**変更 production（本最適化の範囲）:**

1. `uxsim/order_control_tvt_mp_candidate_local_state.py`
2. `uxsim/order_control_tvt_mp_local_virtual_calculation_set.py`

**追加した主要関数（明示的 API）:**

- **`serialize_tvt_mp_candidate_real_world_snapshot(real_W)`** — real World を **1 回** `dill.dumps` し **bytes** を返す（入力検証付き）
- **`build_tvt_mp_candidate_local_state_from_serialized_world(...)`** — **同じ bytes** から **1 回** `pickle.loads` し、**独立 local World** 上で Candidate 局所状態を構築
- 共通 **private helper**（入力検証、独立 local World 確認、copy または restore 済み World から Candidate 局所状態を生成）

**処理順（`evaluate_tvt_mp_candidate_local_virtual_calculations` 内）:**

1. **real_W**、FIFO 結果、rank state、baseline 整合を **検証**
2. **FIFO True Candidate が 1 件以上**ある場合 **だけ** **real_W を 1 回 `dill.dumps`**
3. serialized **bytes** を **evaluate 関数の local 変数**として保持（**global / World 属性に置かない**）
4. **Node 順・Candidate 順**を **従来どおり**走査
5. **FIFO True Candidate ごと**に **`pickle.loads` を 1 回**
6. Candidate **ごと**に **独立 local World** を生成
7. **従来と同じ helper**、**局所仮想計算**、**結果生成**を実行
8. **evaluate 呼出し終了時**に bytes を **持ち越さない**（次 timestep へ cache しない）

**明記（変更しないもの・直列化しない条件）:**

- **FIFO True Candidate 0 件**では **直列化しない**
- **normal-not-generated** では **直列化しない**
- **FIFO False Candidate だけ**なら **直列化しない**
- **global cache なし**、**World 属性 cache なし**、**timestep またぎ cache なし**、**Candidate 間 local World 共有なし**
- **`World.copy()` 自体**は **変更していない**（単独 builder・baseline fork は従来経路）
- **baseline World copy**は **変更していない**
- 単独呼出しの既存 **`build_tvt_mp_candidate_local_state()`** は **従来どおり `World.copy()` を 1 回**行う
- **Candidate 形成、FIFO 検査、N、horizon、経済評価、rank、passage、RNG 処理**は **変更していない**

**Python 可読性（設計制約）:**

- bytes **生成位置**、**使用範囲**、**loads 位置**を **名前付き関数**と **中間変数**で明示
- 高度な cache class、descriptor、暗黙的状態共有を **使用していない**

### 29.9 production test

**変更 test:**

1. `tests_order_control_tvt_mp_candidate_local_state.py`
2. `tests_order_control_tvt_mp_local_virtual_calculation_set.py`

**追加・更新した主な検証:**

- serialize が **bytes** を返す；**real_W・traffic RNG・order-control RNG 不変**
- **同じ bytes から 2 回復元**した World が **独立**（Node、Link、Vehicle、registry **別 object**、**mutation 非漏洩**）
- **real vehicle ID 写像一致**、**bytes 不変**、**非 bytes 拒否**、**stale timestep** は loads 前に拒否
- **既存 copy builder 互換性**
- **FIFO True 2 件** → serialize **1 回**、復元 **2 回**；**FIFO True 1 + False 1** → 復元 **1 回**；**FIFO True 0 件** → serialize **なし**；**normal-not-generated** → serialize **なし**
- **2 件目 Candidate 例外**時も **1 件目 local World** と **real_W** を維持
- **Node 順・Candidate 順・identity 順**、resolved/unresolved mix **維持**

**実行結果（作業ログ上、関連 suite）:**

| test モジュール | 結果 |
|----------------|------|
| Candidate local state | **25 passed** |
| Candidate local calculation set | **41 passed** |
| Candidate local virtual calculation | **90 passed** |
| Candidate outlink boundary | **22 passed** |
| Candidate unbound FCFS transfer | **28 passed** |
| Candidate virtual time | **13 passed** |
| TVT-MP driver | **31 passed** |
| **関連合計** | **250 passed** |

- 同じ主要 test 2 本を **誤って 2 回**実行したが、**2 回とも成功**した。
- その後、test 結果文字列を Terminal へ **貼り付け**たため **zsh** が `PASS` 等を **コマンド**として解釈したが、**コード、test 結果、Git 状態**には **影響しなかった**（作業ログ）。

### 29.10 最適化後T=0〜299全体再検証

**スクリプト:** `research_scripts/run_tvt_mp_6x6_grid_3000_vehicle_200m_60kph_eval_300_timestep_shared_serialization_validation.py`

**scenario / 出力 directory:** `tvt_mp_6x6_grid_3000_vehicle_200m_60kph_eval_300_timestep_shared_serialization_validation_candidate_limit_10_seed_0_vot_seed_1`

**条件:**

- **最適化前 benchmark（§29.2）と同一**（道路・需要・VOT・N=10・baseline horizon 30・evaluation T=0〜299 等）
- **`show_progress_deltat` のみ 100 → 600**（§29.3）。**交通・TVT-MP 条件は同一**
- **profiling なし**、**`exec_simulation` 1 回**
- 最適化前結果は **スクリプト内定数 `REFERENCE_PRE_OPTIMIZATION_BENCHMARK`** と比較（**既存 output を runtime 読込みしない**）

**研究結果（構造化集計・一致判定）:**

- **transactions 816**
- **state:** end 318 / home 2,099 / run 580 / wait 3
- **scheduled reached 898** / **not reached 2,102**
- **internal Link Vehicle 517** / **OD connector Vehicle 63**
- **Vehicle plan digest 一致**
- **`research_result_equality_checks passed=True`**

**性能（T=0〜299 全体・通常 exec、同一 Mac 上の 2 回実行比較）:**

| 指標 | 最適化前 | 最適化後 |
|------|----------|----------|
| exec_simulation (s) | **6295.571890000021** | **1637.9535257919924** |
| seconds / eval timestep | **20.985239633333403** | **5.459845085973308** |
| final_script_total (s) | **6310.222256791894** | **1652.2862650000025** |

- **speedup（reference/current）:** **3.8435595338127504** 倍
- **短縮:** **4657.618364208029 s**（約 **77 分 38 秒**）
- **runtime reduction:** **73.9824506111392%**
- **wall-clock 目安（最適化後）:** 約 **27 分 18 秒**

**正確性を維持できる理由（要約）:** 各 FIFO True Candidate は **従来と同様に独立 local World** を **`loads` で復元**するだけであり、**real_W snapshot の bytes 化を 1 回に集約**した。**Candidate 形成・FIFO・経済・rank・RNG** は未変更。**A/B** と **250 test** と **本再検証**で一致を確認（§29.11 参照）。

### 29.11 CSV全内容の独立完全一致確認

**方法:** スクリプト内の構造化 equality に加え、**Terminal 上**で最適化前後の出力 CSV を **独立比較**した（**scenario_name 列のみ除外**、**行順維持**、それ以外の **全列・全行 exact equality**）。

| ファイル | 行数（前/後） | 比較結果 |
|----------|---------------|----------|
| `tvt_mp_transactions.csv` | 816 / 816 | **完全一致** |
| `tvt_mp_visits.csv` | 1,927 / 1,927 | **完全一致** |
| `tvt_mp_vehicles.csv` | 877 / 877 | **完全一致** |
| `tvt_mp_nodes.csv` | 36 / 36 | **完全一致** |
| `tvt_mp_scenario.csv` | 1 / 1 | **完全一致** |
| `vehicle_vot.csv` | 3,000 / 3,000 | **完全一致** |

**結論:** **`all normalized CSV contents identical=True`**

したがって、**取引・Visit・Vehicle・Node・scenario 集計・VOT** の研究出力 **内容**が最適化前後で **完全一致**した（**ファイル全体 SHA-256** は scenario_name を含むため **一致を要求しない**）。

### 29.12 正確性の最終判断

- **共有直列化 production 最適化**は、**現在の検証範囲**で **研究結果を変更しない**。
- **同一 real_W snapshot** の **重複 `dill.dumps`** を **1 回**へ集約しただけであり、各 Candidate は **従来どおり独立 World** を **`loads` で得る**。
- **T=96 A/B** を **A→B、B→A** 両順序で実行し、**完全一致**した（§29.7）。
- **Candidate 独立性、real_W 不変、両 RNG 不変**を確認した。
- **関連 test 250 件**が成功した（§29.9）。
- **T=0〜299 通常実行**で **主要集計**が一致した（§29.10）。
- **6 種類 CSV** について **scenario_name 以外**の **全行・全列**が完全一致した（§29.11）。
- 以上により、**追加の同規模完全一致 trial を直ちに要求せず**、**production 最適化を受入れてよい**と判断した。
- **将来の長期 trial** や **別 seed** 結果は **追加の回帰確認**として利用 **できる**が、**今回の実装受入れの前提**とは **しない**。

### 29.13 残る留保

- **性能値**は **同じ Mac 上**の **2 回の通常実行**比較であり、**外部負荷**や **OS 状態**の影響を **完全には除外していない**。
- ただし **約 3.84 倍**、**73.98% 削減**という差は **大きく**、**profiling**（§29.5）および **A/B 診断**（§29.7、**約 7.97 倍**は **T=96 部分**）の **原因分析**とも **整合**する。
- **T=0〜299** は **交通立ち上がり期間**であり、T=999 付近や **交通解消まで**の計算時間を **代表しない**。
- 最適化後でも T=0〜299 に **約 27 分**かかる。
- **T=999** や **T=2,296** までの実行時間を **単純比例で断定しない**。
- **Baseline World copy** は **今回の最適化対象外**（§29.5 profiling で Baseline 約 7.22 s は残存しうる）。
- Candidate **1 件**の場合も **dumps 1 回・loads 1 回**で、従来の **copy 1 回**と **ほぼ同等の構造**である。
- **FIFO True Candidate が多い**意思決定ほど **短縮効果が大きい**。
- **shared bytes** の **memory 使用量**は今回の **主要課題ではない**が、**長期 trial** で **memory pressure** が生じないかは **実行時に観察可能**。
- production の **他の最適化**、**最小局所 World 構築**、**近似化**、**Candidate 削減**、**N 変更**は **行っていない**。

### 29.14 作成・変更したファイル

**新規 research scripts:**

1. `research_scripts/run_tvt_mp_6x6_grid_3000_vehicle_200m_60kph_eval_300_timestep_short_benchmark.py`
2. `research_scripts/run_tvt_mp_6x6_grid_3000_vehicle_200m_60kph_eval_300_timestep_shared_serialization_validation.py`

**新規 diagnostics:**

1. `diagnostics/order_control/tvt_mp_3000_vehicle_t96_single_timestep_profile.py`
2. `diagnostics/order_control/tvt_mp_candidate_shared_serialization_ab.py`

**変更 production:**

1. `uxsim/order_control_tvt_mp_candidate_local_state.py`
2. `uxsim/order_control_tvt_mp_local_virtual_calculation_set.py`

**変更 test:**

1. `tests_order_control_tvt_mp_candidate_local_state.py`
2. `tests_order_control_tvt_mp_local_virtual_calculation_set.py`

**主要出力 directory:**

- `research_outputs/trial/tvt_mp_6x6_grid_3000_vehicle_200m_60kph_eval_300_timestep_short_benchmark_candidate_limit_10_seed_0_vot_seed_1`
- `research_outputs/diagnostic/tvt_mp_3000_vehicle_t96_single_timestep_profile_seed_0_vot_seed_1`
- `research_outputs/diagnostic/tvt_mp_candidate_shared_serialization_ab_seed_0_vot_seed_1_t96`
- `research_outputs/trial/tvt_mp_6x6_grid_3000_vehicle_200m_60kph_eval_300_timestep_shared_serialization_validation_candidate_limit_10_seed_0_vot_seed_1`

**失敗履歴（診断のみ）:**

- **A/B 診断初回**は **`infer_order_control_eligible_nodes()` 欠落**により **`g_0_0` が `eligible=False`** として停止した。
- 原因確認後、**全 Link 作成後・`set_order_control_for_nodes` 前**に **`infer_order_control_eligible_nodes()`** を **追加**した。
- 失敗時 output directory は Terminal で内容確認後 **削除**し、**再実行**した。
- **production 結果**には **影響しない**（診断スクリプト修正のみ）。

### 29.15 現時点の確定事項と次の作業

**確定事項:**

- **共有直列化 production 最適化**は **受入れてよい**（§29.12）。
- **T=0〜299** で **研究結果完全一致**（§29.10・§29.11）。
- **通常実行** 約 **3.8435595338127504 倍**高速化、実行時間 **約 73.9824506111392% 削減**（**T=0〜299 全体**）。
- **profiling** や **A/B 診断**の **追加反復は不要**（原因特定・promising 判定済み）。
- **同じ完全一致 trial をもう 1 回直ちに行う必要はない**。

**次の作業:**

- 今回の **script、diagnostic、production、test、出力、メモ**を **commit・push** する（進捗 **§18.11**）。
- その後、**最適化後の計算時間**を前提に、**3,000 台 TVT-MP** の **次の実行範囲**を **利用者判断**する。
- **T=599**、**T=999**、**正式 evaluation end**、**internal TSIZE**、**全車完走 trial** のいずれへ進むかは **未決定**。
- **FCFS 最終完走 T=2,296** を **TVT-MP evaluation end へ自動採用しない**（§28.12 維持）。
- **長期 trial** へ進む前に、最適化後の **T=0〜299 実績 5.459845085973308 s/timestep** と、**後半混雑**による **非線形増加**可能性を考慮する。
- **追加の production 高速化**へ **自動的に進まない**。
- **arrival tiebreaker**、**乱数源分離**、**Candidate 削減**、**近似化**へ **自動的に進まない**。
- **次の重要判断**は、**正式な 3,000 台 TVT-MP をどこまで実行するか**である。

**歴史的注記（§29.15 執筆時点との関係）:** 上記 §29.15 の「次の作業」（commit・push、evaluation end 未決定等）は **2026-11-01 後半**（共有直列化受入れ・T=0〜299 完全一致時点）の記録である。**その後**、3,000 台 **departure-end observation trial（T=999）**、正式 CSV の **横並び事後監査不足**の確認、**production 大規模監査拡張案の不採用**、**full-run audit helper** の新規作成と **12 台 / 600 台 20% nonparticipating** 検証、**3,000 台・20% nonparticipating・全車完走・交通解消** 長期本番スクリプト作成まで進んだ。**最新の設計正本は §30**（本 §29 の過去記録は削除・改番しない）。

---

## 30. 長時間trialの事後監査出力とfull-run audit helper（2026-11-02）

**検索語（本 §30 へ到達するための目安）:** 横並び表示、事後分析、監査出力、長時間trial、full-run audit helper、同一inlink、到着時刻、actual node arrival、baseline arrival、局所順位、baseline local rank、post-trade local rank、Node累積連続順位、assigned rank、actual node passage rank、binding sequence auxiliary rank、経済条件、G_b、R_s、P_b、C_s、nonparticipating 20%、全車完走、交通解消、T=999、departure-end、3,000台、production監査拡張不採用、diagnostic再利用、inlink_name、FIFO、same-inlink、safety cap T=5000、正式10ファイル。

### 30.1 T=999・3,000台departure-end trial

**スクリプト:** `research_scripts/run_tvt_mp_6x6_grid_3000_vehicle_200m_60kph_eval_1000_timestep_departure_end_trial.py`

**scenario / output directory:** `tvt_mp_6x6_grid_3000_vehicle_200m_60kph_eval_1000_timestep_departure_end_candidate_limit_10_seed_0_vot_seed_1`（`research_outputs/trial/` 配下）

**条件:**

| 項目 | 値 |
|------|-----|
| Vehicle 数 | **3,000** 台 |
| 参加 | **全車 participating** |
| departure | **T=0〜999** |
| evaluation | **T=0〜999** |
| internal TSIZE | **1030**（999 + baseline horizon 30 + 1） |
| simulation 後 World.T | **1000** |
| Candidate Visit 数上限 **N** | **10** |
| baseline horizon | **30** |
| Link | 全 **168** 本 **200 m** |
| free-flow speed | **60 km/h**（60/3.6 m/s） |
| capacity_in / capacity_out | **未指定** |
| production | **Candidate 共有直列化**最適化を使用 |
| 全車完走・交通解消 | **要求しない**（**departure-end observation trial**） |

**結果（manifest・run_summary 正本）:**

- **exec_simulation_seconds:** **23697.237107249908**（約 **6 時間 34 分 57 秒**）
- **1 evaluation timestep 平均:** **23.697237107249908 s/timestep**
- **transactions:** **3579**
- **Vehicle state:** end **1273** / run **1726** / wait **1** / home **0**（合計 **3000**）
- **未完走（end 以外）:** **1727** 台相当（run+wait）
- **scheduled departure reached:** **3000** / **not reached:** **0**
- **internal grid Link 上 Vehicle:** **1565**
- **OD connector 上 Vehicle:** **161**
- **Link 上合計 1565+161=1726** は **run** 数 **1726** と一致
- **Vehicle plan SHA-256:** `0b1fc2d2b084c3c5ce94d0ec0c476de4b2c60d40543f58f789dd644d1e3d71d9`
- transaction 数は **manifest**、**tvt_mp_transactions.csv**、**Node 別合計**のすべてで **3579** 件
- **Vehicle state counts 合計**は **3000**
- **正式出力 8 ファイル**を保存（研究 CSV 5 + vehicle_vot + manifest + run_summary）

**性能上の観察（条件→結果→判断）:**

- T=0〜299 **最適化後** trial では約 **5.46 s/timestep**（§29.10）
- **T=0〜999** では約 **23.70 s/timestep**（非線形に重い）
- 後半混雑、**Candidate World 復元**、**pickle load**、**GC** 負荷により **単純比例**で見積もれない
- **T=600** 表示後も **CPU 約 100%** で計算継続しており、**停止ではなかった**
- **`SHOW_PROGRESS_DELTAT=600`** のため、**T=600 以降**は完了まで **新しい実 World 進捗表示がなかった**
- **T=999** 時点で **1727 台未完走**であり、**交通解消には遠かった**

**区分（混同禁止）:** 本 trial は **正常終了した departure-end observation** であり、**全車完走 trial ではない**（§30.8 の full completion trial とは別物）。

### 30.2 T=999出力の監査性不足（横並び事後分析）

**T=999 正式 CSV**（`tvt_mp_transactions.csv` / `tvt_mp_visits.csv` 等）には、従来の **横並び事後分析**に必要な次が **不足**していた。

- 取引成立時の **inlink_name**
- **baseline arrival**（decision 内 baseline 到着 timestep）
- **actual node arrival**（実 World 初回到着）
- **baseline local rank** / **post-trade local rank**
- **Node 累積連続順位**（**assigned_rank**）と **actual node passage rank** の **完全な横並び**
- **buyer 別 G_b** / **seller 別 R_s**
- **同一 inlink** 上の **buyer / seller / nonparticipating** 構成

**保存されていたもの:** baseline / Candidate / **actual passage**、実現結果、既存正式列の **経済評価**・**Node 別集計** 等。

**結論:** 従来 CSV **だけ**から **完全な横並び事後監査**を再現 **できない**。

**禁止（監査契約）:**

- 既存出力を **後付け推測・補完しない**
- **passage 時刻**から **actual arrival を逆算しない**
- **baseline arrival** を **actual arrival** として **流用しない**

**T=999 出力が有効な用途:**

- transaction 数、Vehicle 状態、Node 別集計
- passage・経済評価の **既存正式列**
- **実行性能**、**departure-end 時点の交通状態**

### 30.3 過剰なproduction監査拡張の不採用

**経緯:** 正式監査出力のため、**production と test の 13 ファイル**へ **約 2112 行**を追加する案を **一度実装**した。

**案に含まれていた主な変更:**

- **actual arrival** の production 保存
- **Candidate arrival status**
- **CommonFrozenInput** の大幅拡張
- **buyer / seller economic frozen 型**
- **TradeWait** の大幅拡張
- **transaction audit / visit audit** の **production writer**
- 多数の **test fixture** 更新

**不採用理由:** 既存 **横並び diagnostic** を再利用する目的に対し **変更範囲が過大**で、既存 fixture 基盤へ **広く波及**した。

**破棄:**

- 未 commit 変更は **`git restore`** で破棄
- **production** と **test** を commit **`f323820`** の状態へ復元
- 破棄前 patch: **`/tmp/tvt_mp_audit_overdesign_backup.patch`**（約 **116 KB**、**一時退避**。**正式設計ではない**。再採用を前提にしない）

**確定判断:**

- **production へ大規模監査基盤を追加しない**
- 既存 **diagnostic** で確立済みの **横並び取得方法**を **再利用**する
- **production を変更しない外部 helper** 方式を採用
- **Candidate arrival** の新規 production 基盤は **今回追加しない**
- **timestep 単位 physical trace** は **長期本番 trial** では保存しない
- **成立取引**と **trade-scope Visit** だけを保存する

**最新参照:** 採用方式は **§30.4**（`research_scripts/tvt_mp_full_run_audit_helper.py`）。

### 30.4 最小full-run audit helper

**新規 helper:** `research_scripts/tvt_mp_full_run_audit_helper.py`

**公開 API:**

- `install_tvt_mp_full_run_audit(real_world)`
- `finalize_tvt_mp_full_run_audit(real_world, research_output_bundle)`
- `write_tvt_mp_full_run_audit_csv(audit_result, output_directory)`

**static validation:** `validate_tvt_mp_full_run_audit_helper_static_contract()`

**方式（production 非変更）:**

- 既存 **横並び diagnostic** で用いた **保存済み result chain** を読み取る（**diagnostic module は import しない** — trial script 副作用のため）
- **TVT-MP driver** の **成立取引**結果を **hook** で捕捉
- `Vehicle.record_order_control_node_arrival()` の **正常処理後**に、**実 World のみ**を対象として Visit 単位の **actual node arrival** を保存
- **key:** `(node_name, vehicle_name, visit_id)`
- **同一 Visit の再登録:** 最初に保存した到着 timestep を **維持**し、**現在 World.T とは再比較しない**（production は初回 `arrival_time` を保持するため）
- **baseline World** / **Candidate local World** は **`vehicle.W` の同一性**により **除外**
- **passage から actual arrival を逆算しない** / **baseline arrival を actual arrival へ流用しない**
- **Vehicle 名 prefix から inlink を推測しない**（**binding_visit.inlink_name** を使用）
- **live World、Vehicle、Node、Link** を最終 audit result に **保持しない**
- **physical trace** や **全 timestep 履歴**を保存しない
- **finalize 後**に hook を **外す**

**新規監査 CSV（正式出力に追加）:**

- `tvt_mp_transaction_audit.csv`
- `tvt_mp_visit_audit.csv`

**transaction audit の主要情報:** decision timestep、Node、Candidate identity、right-of-entry Visit、buyer / seller / nonparticipating Visit 集合、baseline order、Candidate order、total G / total R、surplus、FIFO 結果、**同一 inlink 最大** party / buyer / seller / nonparticipating 数、ex-post evaluation status 等。

**visit audit の主要情報:** VisitKey、role、**inlink_name**、formal route、**baseline arrival**、**actual node arrival**、arrival tiebreaker、**baseline local rank**、**post-trade local rank**、**assigned_rank**（Node 累積連続 C 順位）、**actual node passage rank**、baseline / Candidate / **actual passage**、declared / true VOT、**buyer G_b**、**seller R_s**、**payment P_b**、**compensation C_s**、realized gain / delay loss、satisfaction、**binding sequence auxiliary rank**、**same-inlink FIFO preserved** 等。

**局所順位と Node 順位の区別（検索・横並び用）:**

| 名称 | 意味 |
|------|------|
| **baseline_local_rank** | 当該 decision 内の **baseline 局所順位** |
| **post_trade_local_rank** | 当該 decision 内の **取引後局所順位** |
| **assigned_rank** | **Node 単位**の **累積連続 C 順位** |
| **actual_node_passage_rank** | **Node 単位**の **実通過連続順位** |
| **binding_sequence_auxiliary_rank** | binding sequence 上の **補助順位**（local rank や Node 累積順位 **とは別物**）。**同一 inlink FIFO** 注釈は diagnostic と同様 **補助順位**を用い、**post_trade_local_rank を FIFO 順序源にしない** |

**trial 接続順（契約）:** World 構築 → Vehicle plan → 参加設定 → `finalize_scenario` → **`install`（simulation 直前 1 回）** → simulation → **`build_tvt_mp_research_output`** → **`finalize`（bundle 直後 1 回）** → 既存正式 CSV → **同一 output directory** へ audit CSV。

### 30.5 監査helperの実動検証（audit validation）

#### 30.5.1 全参加 12 台

**スクリプト:** `research_scripts/run_tvt_mp_single_cross_intersection_12_vehicle_full_run_audit_validation.py`

**scenario:** `tvt_mp_single_cross_intersection_12_vehicle_full_run_audit_validation_seed_1`

**結果:**

- **transactions = 2**
- **transaction audit rows = 2** / **visit audit rows = 8**
- **全 12 台完走**
- **audit validation passed**
- **production 変更なし**

#### 30.5.2 4 交差点・600 台・20% nonparticipating

**スクリプト:** `research_scripts/run_tvt_mp_four_cross_intersections_grid_medium_nonparticipating_20_full_run_audit_validation.py`

**scenario:** `tvt_mp_four_cross_intersections_grid_medium_nonparticipating_20_600_vehicle_eval_900_timestep_seed_1_nonparticipation_seed_3_full_run_audit_validation`

**結果:**

- **transactions = 228**
- **transaction audit rows = 228** / **visit audit rows = 626**
- **buyer rows = 263** / **seller rows = 324** / **nonparticipating rows = 39**
- **actual arrival saved rows = 626**
- **FIFO violation total = 0**
- **same-inlink maximum party count = 2**
- **audit CSV validation passed**
- **total runtime ≈ 1246.906 s**
- **production 変更なし**

**結論:** **全 participating** と **20% nonparticipating** の双方で、**監査 CSV だけ**から既存 **横並び事後分析**に必要な情報を取得できた（**audit validation 完了**）。**3,000 台 full completion trial の結果は未確定**（§30.8）。

### 30.6 同一inlink複数当事者の実例（横並び再構成）

**代表取引:** **T=392**、**northwest_intersection**

- **buyer 3** / **seller 3** / **trade-scope total 6**
- **same-inlink buyer 最大 2** / **same-inlink seller 最大 2**
- **FIFO violation 0**

**同一 inlink buyer（例）:** `west_north_od_to_northwest_intersection`

- `veh_wn_en_base_025:1`
- `veh_wn_se_base_025:1`

**同一 inlink seller（例）:** `southwest_intersection_to_northwest_intersection`

- `veh_sw_nw_base_039:2`
- `veh_sw_nw_base_040:2`

**監査 CSV から横並び再現できた項目:** baseline / actual arrival、baseline / Candidate / actual passage、baseline / post-trade local rank、assigned rank / actual passage rank、**G_b / R_s**、**P_b / C_s**、realized gain、satisfaction、**same-inlink FIFO**。

### 30.7 到着・通過時刻の奇偶確認（actual arrival 丸めの否定）

**T=392 代表取引:** 到着・通過時刻が **すべて偶数**であったため、helper が **偶数へ丸めている可能性**を確認した。

**600 台 audit output 全体:** baseline arrival または actual arrival に **奇数**を含む **成立取引が 136 件**存在。

**代表:** **T=41**、**northeast_intersection**

- seller arrivals: **47 / 47**（3 Visit）
- buyer arrival: **49 / 49**
- baseline passage: **51, 53, 55, 57**
- Candidate / actual passage: **52, 54, 56, 50**

**結論:** 監査 helper は **baseline arrival**、**actual arrival**、**baseline passage** を **偶数へ丸めていない**。

**構成上の観察（欠損ではない）:** 600 台 trial では、**同一 inlink に buyer または seller が複数**かつ **奇数到着を含む成立取引は 0 件**だった。これは **監査欠損**ではなく、**今回の成立取引集合の構成**上の結果である。

### 30.8 次回長期trial（3,000台・20% nonparticipating・全車完走・監査接続）

**新規本番スクリプト:** `research_scripts/run_tvt_mp_6x6_grid_3000_vehicle_nonparticipating_20_full_completion_audit_trial.py`

**scenario / output directory:** `tvt_mp_6x6_grid_3000_vehicle_nonparticipating_20_full_completion_audit_candidate_limit_10_seed_0_vot_seed_1_nonparticipation_seed_3`

**条件（§30.1 の plan・道路・TVT-MP と整合、参加のみ変更）:**

| 項目 | 値 |
|------|-----|
| Vehicle | **3000** |
| participating / nonparticipating | **2400 / 600**（**20%**） |
| nonparticipation seed | **3**（4 交差点 20% trial と同型 **`random.Random(3).sample`** + plan 順維持） |
| departure | **T=0〜999** |
| traffic / demand / VOT seed | **0 / 42 / 1** |
| Vehicle plan SHA-256 | `0b1fc2d2b084c3c5ce94d0ec0c476de4b2c60d40543f58f789dd644d1e3d71d9`（**参加は plan digest に含めない**） |
| N / baseline horizon / clearance | **10 / 30 / 1** |
| 道路 | 全 Link **200 m**、**60 km/h**、capacity_in/out **未指定** |
| 実行 | **全車完走・交通解消**まで（**固定 evaluation end T=999 で終了しない**） |
| safety cap（最終 TVT decision 上限） | **T=5000** |
| internal TSIZE | **5031**（5000 + 30 + 1） |
| full-run audit helper | **接続**（§30.4 順序） |
| 想定 wall-clock | **約 12 時間**（**未確定**。単純比例禁止） |
| 実行運用 | **caffeinate**、**console log 保存**（記録上の運用；本メモは実行結果を確定しない） |

**終了条件（スクリプト契約）:**

- end **= 3000**、run **= 0**、wait **= 0**、home **= 0**
- **network 上 Vehicle = 0**、internal Link **= 0**、OD connector **= 0**
- **scheduled departure reached = 3000**
- **traffic clearance complete** / **full trip completion complete**
- 最終 **World.T** > 最終 **actual passage timestep**

**正式出力:** 従来 **8 ファイル** + 監査 CSV **2 本** = **10 ファイル**。

**スクリプト作成・検証（確定）:**

- 作成後 **py_compile** と **static validation** は **通過**
- **初回実行**は **`finalize_scenario()` 前**に **`world.TSIZE`** を参照する **`verify_network_runtime(world)`** により **simulation 開始前 AttributeError** で停止
- **原因:** **`World.TSIZE` は `finalize_scenario()` で初めて作成される**
- **修正:** finalize **前**の **`verify_network_runtime(world)` 呼出しのみ削除**。finalize **後**の **`TSIZE` 検証**と **`verify_network_runtime(world)` は維持**
- **修正後:** **py_compile** と **static validation** は **再度通過**

**現在（2026-11-02 記録時点）:**

- **修正版**の **3,000 台・20% nonparticipating・全車完走・交通解消・full-run audit** 長期 trial を **実行中**
- **正常終了結果は未確定**（最終 World.T、transaction 数、監査行数、実行時間、same-inlink 最大、FIFO、完走成否等は **確定事項として記載しない**）
- **完了後**に正式結果を **本 §30** および進捗 **§19** へ **追記**する

**歴史的参照:** §29.15 の「T=999 未決定」は **T=999 departure-end trial 実施前**の判断記録である。**T=999 trial 結果**は **§30.1**。**全車完走**は **§30.8**（**結果未確定**）。

**最新参照（確定結果）:** 3,000 台・20% nonparticipating **full-completion trial** の **確定結果**、および **FCFS・BATCH・TVT-MP・signalized UXsim** の **総合評価指標設計**の最新正本は **§31**（2026-11-03）。本 §30.8 の上記「実行中」「結果未確定」記述は **歴史的記録**として削除しない。

---

## 31. FCFS・BATCH・TVT-MP・signalized UXsimの総合評価指標と3,000台full-completion結果（2026-11-03）

**最新参照:** 3,000 台・20% nonparticipating full-completion trial の **確定数値**と **方式比較・評価指標**の設計正本は **本 §31**。§30.8 は **実行前・実行中**の歴史的記録（**結果未確定**の記述を含む）。

### 31.0 検索語

**検索語（本 §31 へ到達するための目安）:** AWT、AWWT、ACWT、ACWWT、waiting time、累積waiting time、Vehicle当たり、平均Visit数、FCFS比較、BATCH比較、TVT-MP比較、signalized UXsim比較、総旅行時間、平均旅行時間、総遅延、平均遅延、最終Vehicle完走時刻、makespan、Buyer、Seller、Nonparticipating、Satisfied、Unsatisfied、role別評価、3,000台、20% nonparticipating、full completion、traffic clearance、18時間、pickle.load、GC、高速化、last_vehicle_completion_timestep、conservative makespan、Vbar、true VOT、Seller unsatisfied、最終OD Link、earliest arrival time、actual intersection entry time。

### 31.1 3,000台・20% nonparticipating full-completion trialの確定結果

**実行スクリプト:** `research_scripts/run_tvt_mp_6x6_grid_3000_vehicle_nonparticipating_20_full_completion_audit_trial.py`

**scenario / output directory:** `tvt_mp_6x6_grid_3000_vehicle_nonparticipating_20_full_completion_audit_candidate_limit_10_seed_0_vot_seed_1_nonparticipation_seed_3`（`research_outputs/trial/` 配下）

**条件:**

| 項目 | 値 |
|------|-----|
| Vehicle | **3000** 台 |
| participating / nonparticipating | **2400 / 600**（**20%**） |
| nonparticipation seed | **3** |
| departure | **T=0〜999** |
| traffic seed | **0** |
| demand seed | **42** |
| VOT seed | **1** |
| Candidate Visit 数上限 **N** | **10** |
| baseline horizon | **30** |
| clearance | **1** |
| safety cap（最終 TVT decision 上限） | **T=5000** |
| internal TSIZE | **5031** |
| Vehicle plan SHA-256 | `0b1fc2d2b084c3c5ce94d0ec0c476de4b2c60d40543f58f789dd644d1e3d71d9` |
| full-run audit helper | **接続**（§30.4 順序） |
| 実行運用 | **caffeinate**、**console log 保存** |
| 実行目的 | **全車完走・交通解消**まで |

**確定結果:**

| 項目 | 値 |
|------|-----|
| final **World.T** | **2035** |
| evaluation end timestep | **2034** |
| final actual passage timestep | **1869** |
| final Vehicle state | home **0** / wait **0** / run **0** / end **3000** |
| full trip completion | **True** |
| traffic clearance | **True** |
| transaction count | **4298** |
| transaction audit rows | **4298** |
| visit audit rows | **11871** |
| buyer audit rows | **5013** |
| seller audit rows | **6170** |
| nonparticipating audit rows | **688** |
| actual arrival saved rows | **11871** |
| same-inlink maximum party count | **3** |
| same-inlink maximum buyer count | **3** |
| same-inlink maximum seller count | **3** |
| same-inlink maximum nonparticipating count | **2** |
| FIFO violation total | **0** |
| audit CSV validation | **passed** |
| exec_simulation seconds | **65093.892005** |
| final script total seconds | **65116.178632** |
| wall-clock 目安 | **約 18 時間 5 分** |
| seconds per real-world timestep | **31.987171** |
| output directory bytes | **12463559** |

**正式 10 ファイル:**

1. `tvt_mp_transactions.csv`
2. `tvt_mp_visits.csv`
3. `tvt_mp_vehicles.csv`
4. `tvt_mp_nodes.csv`
5. `tvt_mp_scenario.csv`
6. `tvt_mp_transaction_audit.csv`
7. `tvt_mp_visit_audit.csv`
8. `vehicle_vot.csv`
9. `manifest.json`
10. `run_summary.txt`

**区分:** 本節は **§30.8** で準備した同一 scenario の **正常終了・確定結果**である。§30.1 の **departure-end observation（T=999 固定終了）** とは **別 trial**。

### 31.2 FCFS full-completion結果との同条件性

**FCFS 比較対象 output directory:** `research_outputs/trial/fcfs_6x6_grid_3000_vehicle_all_links_200m_speed_60kph_departure_999_tmax_5000_completion_check_seed_0_demand_seed_42`

**原典確認済み条件:**

| 項目 | 値 |
|------|-----|
| Vehicle | **3000** 台 |
| departure | **T=0〜999** |
| Vehicle plan SHA-256 | `0b1fc2d2b084c3c5ce94d0ec0c476de4b2c60d40543f58f789dd644d1e3d71d9` |
| internal Link length | **200 m** |
| free-flow speed | **16.666666666666668 m/s**（**60 km/h**） |
| jam density | **0.2** |
| 全車正常完走 | **completed_count 3000** / **not_completed_count 0** |
| last_vehicle_completion_timestep | **2296** |
| world_t_after_simulation | **5000** |

**重要な区別:**

- FCFS の **World.T=5000** は **固定観測終了時刻**であり、**処理能力比較値ではない**。
- FCFS の **比較値**は **last_vehicle_completion_timestep=2296**。
- TVT-MP の **final World.T=2035** は、**全車完走・network 空**を確認した後、**評価終了処理**のために **closing timestep を 1 回実行した後**の値。
- TVT-MP では **T=2034** を実行する **前**に、すでに **全車完走・全 Link 空**だった。
- したがって、TVT-MP の **最終 Vehicle 完走**は **遅くとも T=2033**。
- TVT-MP の **個別 Vehicle 最終完走 timestep** は **今回の正式出力に独立保存されていない**。
- **exact** な最終 Vehicle 完走 timestep を **2033 と断定しない**。
- **保守的上限**として **「遅くとも T=2033」** と記録する。

**保守的 makespan 比較:**

| 方式 | 値 |
|------|-----|
| FCFS | **2296** |
| TVT-MP | **遅くとも 2033** |
| 差 | TVT-MP は **少なくとも 263 timestep 早い** |
| 保守的短縮率 | **(2296 − 2033) / 2296 ≈ 11.45%** |

**ただし（一般化禁止）:**

- この結果は **system makespan** の比較である。
- **飽和交通流率が 11.45% 向上した**と表現 **しない**。
- **常に TVT-MP が FCFS より高い処理能力を持つ**と一般化 **しない**。
- **最終 departure T=999 後だけ**の所要時間差から **20.3% 短縮**と評価する **旧解釈は不採用**。
- **理由:** T=999 までの **完走台数**、**残存台数**、**Vehicle 位置**、**queue**、**spillback 状態**が方式間で **異なり得る**ため、**最終 departure 後だけの時間差**は **同じ初期状態からの比較ではない**。

### 31.3 waiting timeの正式定義

各 **Vehicle**・各 **対象交差点 Visit i** について:

**earliest arrival time:** 他 Vehicle が存在しないと仮定した場合に、その Vehicle が **対象交差点へ進入できる最も早い時刻**。

**waiting time:**

\[
W_i = \text{actual intersection entry time}_i - \text{earliest arrival time}_i
\]

**意味:**

- **passive delay** を含む。
- TVT 取引により Seller が **自発的に引き受ける active delay** も含む。
- 一般的な **delay** に近いが、**能動的に受け入れた遅れ**を含むため **waiting time** という用語を **維持**する。

**重要:**

- **Waiting time** は **対象交差点へ進入するまで**の **inlink 上の queue**、**congestion**、**spillback** による遅れを **反映する**。
- **「Link 上の渋滞を表さない」**と記録 **しない**。
- 一方、**対象交差点を通過した後**の **最終 OD Link 走行**など、**独立した次の order-control Visit を形成しない区間**は、そのままでは **別 Visit の waiting time** として **計測されない**。
- したがって **waiting time だけ**で **trip 全体の負担**を **完全に置き換えない**。

### 31.4 AWT・AWWTの原定義

**最新参照（2026-11-04、不採用注記）:** 本節以下（§31.4〜§31.8）の **Visit 単位 AWT・AWWT** と **平均 Visit 数** による **ACWT・ACWWT 導出**は、**定義検討過程の歴史的記録**である。**network 全体**の最新定義は **§31.18**。**order-control Visit** は **全 Node・全 Link・全制御方式を網羅しない**ため、**network-wide ACWT・ACWWT には使用しない**。本節の数式を **最新定義として読まない**。

方式 **m** について、評価対象 Visit 総数を **Z_m** とする。

**Visit 単位 AWT:**

\[
\text{AWT}_m = \frac{1}{Z_m} \sum_i W_{m,i}
\]

**Visit 単位 AWWT:**

\[
\text{AWWT}_m = \frac{1}{Z_m} \sum_i C_i W_{m,i}
\]

**各記号:**

| 記号 | 意味 |
|------|------|
| **W_{m,i}** | 方式 **m** における Visit **i** の waiting time |
| **C_i** | Vehicle の **時間価値**（true VOT） |
| **Z_m** | 方式 **m** で評価対象となる **Visit 総数** |

**方針:** AWWT では **全方式に同じ true VOT** を使用する。TVT-MP の **nonparticipating Vehicle** にも **評価用 true VOT** を適用する。**申告 VOT** や **参加有無**によって総合評価の重みを **欠落させない**。

### 31.5 方式ごとのVisit数差という問題

FCFS、BATCH、TVT-MP、signalized UXsim では、**route choice** や **経路変化**により、各 Vehicle が OD 完遂までに経験する **Visit 数**が **異なり得る**。

**Visit 単位 AWT だけ**を比較すると、

- **1 Visit 当たり**の waiting time が **短い**方式、
- しかし **1 Vehicle 当たり**の Visit 数が **多い**方式、

を **過大評価**する可能性がある。

**当初の提案:** FCFS の平均 Visit 数を **10**、TVT-MP を **15** とした場合、

\[
\text{AWT}_{\text{FCFS}} \quad \text{vs.} \quad \text{AWT}_{\text{TVT}} \times (15 / 10)
\]

として比較する。

**本 §31 の方針:** この発想は **妥当**だが、FCFS 基準で補正した **独自指数**として提示するより、**Vehicle 当たり累積 waiting time** へ変換する **恒等式**として定義する方が **明確**である（§31.6・§31.7）。

### 31.6 ACWTの導出

方式 **m** について:

- Vehicle 数 **N**
- Visit 総数 **Z_m**
- Vehicle 当たり平均 Visit 数: **V̄_m = Z_m / N**
- Visit 単位 AWT: **AWT_m = (1 / Z_m) Σ_i W_{m,i}**

すると:

\[
\text{AWT}_m \times \bar{V}_m = \left(\frac{1}{Z_m} \sum_i W_{m,i}\right) \times \frac{Z_m}{N} = \frac{1}{N} \sum_i W_{m,i}
\]

これは **線形近似ではなく**、**同じ Visit 集合**と **同じ分母**を使用する限り **厳密な恒等式**である。

**正式名称候補:** Average Cumulative Waiting Time (per Vehicle)

**略称:** **ACWT**

**日本語:** Vehicle 当たり平均累積 waiting time

**定義:**

\[
\text{ACWT}_m = \frac{1}{N} \sum_z \sum_{i \in \text{Visits}_m(z)} W_{m,z,i}
\]

**同値:** **ACWT_m = AWT_m × V̄_m**

**単位:** seconds per Vehicle

**名称上の注意:**

- 「Average Cumulative Waiting Time per Vehicle」は **Average** と **per Vehicle** が **重複して見える**。
- 正式表記候補: **Average Cumulative Waiting Time (per Vehicle)**、略称 **ACWT** を維持。
- 名称は **現時点の有力候補**であり、論文本文への **最終採用前**に **既存用語との重複調査**を行う余地を残す。
- **指標の数理的定義**は名称確定前でも **固定可能**。

### 31.7 ACWWTの導出

**Visit 単位 AWWT:**

\[
\text{AWWT}_m = \frac{1}{Z_m} \sum_z \sum_{i \in \text{Visits}_m(z)} C_z W_{m,z,i}
\]

**平均 Visit 数:** **V̄_m = Z_m / N**

したがって:

\[
\text{AWWT}_m \times \bar{V}_m = \frac{1}{N} \sum_z C_z \sum_{i \in \text{Visits}_m(z)} W_{m,z,i}
\]

**正式名称候補:** Average Cumulative Weighted Waiting Time (per Vehicle)

**略称:** **ACWWT**

**日本語:** Vehicle 当たり平均累積 weighted waiting time

**定義:**

\[
\text{ACWWT}_m = \frac{1}{N} \sum_z C_z \sum_{i \in \text{Visits}_m(z)} W_{m,z,i}
\]

**同値:** **ACWWT_m = AWWT_m × V̄_m**

**単位:** VOT が money/second なら **money per Vehicle**。

**重要:**

- **ACWWT** は、各 Vehicle が **全 Visit** で経験した waiting time を **true VOT** で重み付けした **平均**。
- FCFS、BATCH、TVT-MP、signalized UXsim 間で **Vehicle 数 N が同じ**場合に **直接比較**する。
- FCFS 基準の **平均 Visit 数比を掛けた正規化値**は、比較上 **同値**でも **主表には採用しない**（§31.8）。
- 各方式の **Visit 単位 AWWT**、**平均 Visit 数**、**ACWWT 実値**を **直接示す**。

### 31.8 主表の構成

**最新参照（2026-11-04、不採用注記）:** 本節の **旧主表案**は **歴史的記録**である。**Visit 単位 AWT**、**平均 Visit 数**、**Visit 単位 AWWT** を network 全体の主表へ置く案は **不採用**。**最新主表**は **§31.18.9**。

**最終比較の主表**では、方式ごとに次を **直接示す**。

**列:**

- 方式
- Visit 単位 AWT
- 平均 Visit 数
- ACWT
- Visit 単位 AWWT
- ACWWT
- 平均旅行時間
- 総旅行時間
- 平均遅延
- 総遅延
- 最終 Vehicle 完走時刻
- 全車完走
- 交通解消

**行:**

- signalized UXsim
- FCFS
- BATCH
- TVT-MP

**禁止:** FCFS の平均 Visit 数を基準とした **比率補正値**を **主表**へ置かない。**各方式の実値**を直接示す。

**解釈:** Visit 単位 AWT・AWWT は **ACWT・ACWWT の構成要素**として表示する。**Visit 単位 AWT・AWWT だけ**で方式の **総合優劣**を **判定しない**。

### 31.9 ACWT・ACWWTと旅行時間・遅延の関係

全 Link が **200 m**、free-flow speed が **60 km/h** なので、**1 Link** の自由走行時間は:

\[
200 / (60 / 3.6) = 12 \text{ 秒}
\]

Vehicle **z** の実走行 Link 数を **L_z**、累積 waiting time を **CW_z** とすれば、**概念的には**:

\[
\text{TravelTime}_z \approx 12 L_z + \text{CW}_z
\]

という構造を **期待できる**。

**ただし**、これを **正式な旅行時間算定式**には **しない**。

**理由:** OD connector の扱い、trip 終端 Link、order-control 対象外 Node、離散 timestep、Link 内の走行状態、Visit 境界と trip 境界、clearance、route choice 等により、**12 L_z + CW_z** が **実旅行時間と完全一致**するとは **限らない**。

**正式方針:**

- **旅行時間**は **departure から trip end まで直接計測**。
- **実走行経路**の **自由走行時間**を **別に算出**。
- **総遅延**は **実旅行時間 − 実走行経路の自由走行時間** として **独立算出**。
- **ACWT** と **総遅延**の **一致・差**は **整合確認**に使う。
- **ACWT** が **Link 上の渋滞を一切表さない**とは **評価しない**（inlink 上の渋滞・queue・spillback は **対象 Visit の waiting time** へ反映される）。
- **ただし**、**ACWT だけ**で **trip 全体の全負担**を **完全に代表させない**（§31.3・§31.13）。

### 31.10 当面採用する総合評価指標

**正式な中核指標:**

1. AWT
2. AWWT
3. 平均 Visit 数
4. ACWT
5. ACWWT
6. 平均旅行時間
7. 総旅行時間
8. 平均遅延
9. 総遅延
10. 最終 Vehicle 完走時刻
11. 全車完走
12. 交通解消

**Makespan** は **重要な補助指標**だが、AWT・AWWT・ACWT・ACWWT・旅行時間・遅延を **置き換えない**（§31.2 の **保守的 makespan** は **補助**）。

**当面保留:**

- Node 別 AWT・AWWT
- 時間帯別 AWT・AWWT
- 詳細な空間分布
- 時系列 throughput
- VOT 階層別詳細分析

これらは **方式差の原因分析**で必要になった場合に **のみ**追加する。**最初から正式出力要件**へ含め **ない**。

### 31.11 Buyer・Seller・Nonparticipating別評価

**Buyer:**

- TVT-MP で **buyer role** となった対象。
- FCFS より **AWWT** が **大幅に改善**することを **期待**。
- Buyer の **集計単位**を **role 付き Visit** にするか、**buyer 経験 Vehicle の trip 全体**にするかは **未確定**（§31.12）。

**Seller:**

- TVT-MP で **seller role** となった対象。
- **AWT・AWWT** の **悪化**を **できるだけ小さく抑える**ことを **期待**。
- 既存の **Seller Satisfied / Unsatisfied** 評価を **使用**。
- **Seller unsatisfied 率**を **必須指標**とする。
- **新しい補償込み NetLoss、NetBenefit** 等の **独自式は導入しない**。
- Seller 補償の十分性は **既存の事後 satisfaction 評価**で扱う。
- Seller の **集計単位**を **role 付き Visit** にするか、**seller 経験 Vehicle の trip 全体**にするかは **未確定**（§31.12）。

**Nonparticipating:**

- Buyer・Seller と異なり、**出発から trip end まで一貫した Vehicle 属性**。
- **600 台**を **Vehicle 単位**で評価。
- FCFS の **同一 Vehicle 集合**と比較。
- **Vehicle 単位 ACWT・ACWWT** が **不変または改善**することを **期待**。
- **総旅行時間・総遅延**も **同じ Vehicle 集合**で比較。
- **改善 Vehicle 数** / **不変 Vehicle 数** / **悪化 Vehicle 数** / **最大悪化量** を **最低限確認する候補**。

**全 Vehicle:**

- 全 **3000 台**について **ACWT・ACWWT**、**旅行時間**、**遅延**を比較。

### 31.12 Buyer・Seller集計単位の未確定事項

**確定:**

- Buyer・Seller 評価は **必要**。
- TVT-MP で付与された **role** を基準に FCFS 側と **対応付ける**。
- **Seller unsatisfied 率**は **必須**。
- **新規補償込み独自式**は **不要**。

**未確定:**

1. **Role-Visit 方式** — Buyer または Seller となった **各 Visit** を FCFS の対応 Visit と比較。取引の **直接効果**を測りやすい。**同じ Vehicle が複数回集計**される。
2. **Role 経験 Vehicle 方式** — Buyer または Seller を **経験した Vehicle の trip 全体**を比較。**downstream への波及**や **route 変更**を含む。**同一 Vehicle が buyer と seller の双方**を経験した場合の **分類規則**が必要。
3. **両方式の併記** — 情報量が増え、**過剰分析**になる可能性がある。

**方針:**

- 現時点で **いずれかへ固定しない**。
- **小規模の保存済み output**で **両方式を試算**。
- **結果の意味**、**重複**、**説明可能性**を確認してから **正式採用**を決める。
- **コード実装時**に **無断で一方へ固定しない**。

### 31.13 最終OD Linkと計測範囲

- **order-control 対象**の **内部 Node** へ向かう **inlink 上の渋滞**は、**actual entry time** の遅れとして **waiting time** へ **反映される**。
- **最後の内部交差点**を通過した後、**外部 OD Node** へ向かう **最終 Link** が **新しい対象 Node Visit を形成しない**場合、その **最終区間**は **別 Visit の waiting time** としては **計測されない**。
- したがって **ACWT・ACWWT だけ**で **trip 終端までの全所要時間**を **完全には表さない**。
- この問題を **補完**するため、**平均・総旅行時間**と **平均・総遅延**を **必須**とする（§31.10）。
- **最終 OD Link** を **新たな order-control Visit** として **人工的に追加**する方針は **現時点で採用しない**。
- **trip end までの旅行時間**を **直接計測**する方が **適切**。
- 将来必要なら **計測範囲の独立検証**を行う。

### 31.14 次の実装課題1: 評価指標算出基盤

**最新参照（2026-11-04）:** **最新実装方針**は **§31.18**。**Visit 単位指標を先に実装しない**。**`travel_time`**、**`traveled_route`**、**自由流経路時間**、**ACWT**、**ACWWT** を **先に検証**する（§31.18.11）。下記の Visit 単位必須リストは **検討過程の歴史的記録**であり、network-wide 算出の先行実装要件としては **不採用**。

今後、simulation 結果から次を **算出できるよう**コードを **追加・修正**する。

**必須:**

- Vehicle ごとの **全対象 Visit waiting time**
- **Visit 総数**
- Vehicle ごとの **Visit 数**
- 方式別 **平均 Visit 数**
- Visit 単位 **AWT**
- Visit 単位 **AWWT**
- **ACWT**
- **ACWWT**
- **departure timestep**
- **trip end timestep**
- **実旅行時間**
- **実走行 Link 数**または **実走行経路**
- **実走行経路の自由走行時間**
- **Vehicle 別遅延**
- **平均旅行時間** / **総旅行時間**
- **平均遅延** / **総遅延**
- **最終 Vehicle 完走 timestep**
- **全車完走・交通解消**
- **Nonparticipating 600 台**の **Vehicle 単位比較**
- **Seller Satisfied / Unsatisfied 率**

**実装前の必須調査:**

- UXsim **production** で既に保存される **departure**、**trip end**、**Link 通過履歴**、**route 履歴**
- FCFS、BATCH、TVT-MP、signalized UXsim で **共通利用可能な field**
- **earliest arrival** の **正式保存位置**
- **actual intersection entry** の **正式保存位置**
- **外部 OD Link** と **trip end** の扱い
- **revisit** の **Visit ID**
- 各手法で **Visit 対応付け**が可能か
- **最終 Vehicle 完走 timestep** を **今後の trial** で **正式保存**する方法

**禁止:**

- **定義確認前**の **production 変更**
- **trip end** を **推測**
- **実経路**を **Vehicle 名や OD 名から推測**
- **passage から arrival を逆算**
- FCFS 基準 **正規化値だけ**を保存して **原値を失う**
- **Node 別・時間帯別分析**を **最初から過剰に実装**

### 31.15 次の実装課題2: 約18時間実行の高速化

**確定した性能（§31.1）:**

| 項目 | 値 |
|------|-----|
| exec_simulation | **65093.892005 s** |
| final script total | **65116.178632 s** |
| wall-clock | **約 18 時間 5 分** |
| seconds / real-world timestep | **31.987171** |

**観測:**

- **T=600** 時点で **1114 台走行**、計算時間 **約 5447 s**
- **T=1200** 時点で **約 1386 台走行**、計算時間 **約 29804 s**
- **T=1800** 時点で **168 台走行**、計算時間 **約 60294 s**
- **交通混雑が大きい中盤**で **非線形**に重くなった。
- **13.5 時間**時点でも process は **R+**、CPU **約 80%**、演算継続。
- **30 秒観測**で CPU 累積時間が **約 23.9 s 増加**。
- **停止**、**sleep**、**deadlock** では **なかった**。
- **console log** が **約 5 時間更新されない区間**があった。
- **macOS sample** では主負荷が **`_pickle.load`** と **Python GC**。
- **pickle 復元**と **GC** が **大きな負荷**であることは **確認**。
- **正規の共有直列化復元**を **多数回**行っているのか、**想定外の反復経路**かは **実行中には未判定**（**2026-11-08 時点で §31.19 により原因確定・本最適化で受入れ済み**。本 §31.15 は **当時の未解決記録**として **維持**）。
- **py-spy** は macOS で **root** が必要。
- **sudo py-spy** は **Anaconda Python 3.13** process を認識できず、`Failed to find a python interpreter in the .data section` で **失敗**。
- **Python 関数単位**の **実行中 stack** は **取得できなかった**。

**高速化調査の原則:**

- **推測**で **production** を変更 **しない**。
- 前回の **過剰な監査 production 拡張**を **繰り返さない**（§30.3）。
- まず **再現可能な短縮 trial** または **限定 instrumentation** を作る。
- **計測候補:** pickle 復元 **回数** / **bytes** / **時間**、GC **回数** / **時間**、decision timestep 別 **Candidate 数**、Candidate **World 復元数**、Vehicle 数、**living 車両数**、World **serialized size**。
- **production 変更前**に **原因を独立確認**する。
- 既存の **共有直列化最適化**を **覆さない**（§29）。
- **最適化前後**で **取引結果**、**順位**、**passage**、**RNG**、**Vehicle state** の **完全一致**を確認する。
- **長時間本番 trial** を **原因不明のまま繰り返さない**。

### 31.16 次の作業順序

**最新参照（2026-11-04）:** **最新作業順序**は、**§31.18.11** の **単車両・無交通検証を最初に行う**。その後に **評価算出設計を確定**する。下記 1〜12 は **§31 初稿時点**の順序であり、network-wide 定義訂正後の再開順序としては **§31.18.11 および進捗 §21.9** を優先する。

1. **本 §31** と **進捗メモ**への記録
2. **Terminal** による **本文の独立確認**
3. **評価指標算出**に必要な **既存 field・履歴**の **読取り専用調査**
4. **ACWT・ACWWT・旅行時間・遅延・最終完走時刻**の **算出設計**
5. **Buyer・Seller 集計単位**を **小規模 output** で比較
6. **評価算出コード**の **最小実装**
7. **FCFS・BATCH・TVT-MP・signalized UXsim** で **共通定義**を検証
8. **高速化用**の **短縮再現 trial** または **限定 instrumentation** を設計
9. **pickle 復元・GC・Candidate 反復**の **原因計測**
10. **原因確定後**に **のみ** **最適化設計**
11. **小規模一致検証**
12. **必要時のみ** **長期 trial 再実行**

### 31.17 記述上の注意（混同禁止・未確定の明示）

**混同しないこと:**

- Visit 単位 **AWT・AWWT** vs Vehicle 単位累積 **ACWT・ACWWT**
- **総旅行時間** / **総遅延** / **makespan**
- Buyer・Seller の **role** vs Nonparticipating の **固定 Vehicle 属性**
- **Seller satisfaction** vs **金銭補償込みの新規独自指標**

**確定事項として書かないこと:**

- **ACWT**、**ACWWT** という名称が **既存研究で未使用**であること
- Buyer・Seller の **正式集計単位**
- **12 L + cumulative waiting time** が旅行時間へ **厳密一致**すること
- TVT-MP が **一般に FCFS より常に 11.45% 優れる**こと
- **pickle 負荷**が **想定外反復**によると **確定**したこと（**§31.15 執筆時点**。**§29〜§31.15 経路の重複保存**は **§31.19 で確定・解消**。以降の未確定は **§31.19.13**）
- **次の高速化方法**が **確定**したこと（**§31.15 執筆時点**。**baseline・Candidate共通snapshot**は **§31.19**。**さらなる候補**は **§31.19.13**）

### 31.18 ACWT・ACWWTの方式共通network定義への訂正

**最新正本:** **network 全体**の **ACWT・ACWWT** は **本 §31.18**。§31.4〜§31.8 の Visit 数による導出は **採用前の検討過程**として残し、**network 全体の正式定義としては不採用**。

#### 31.18.1 旧定義を訂正する理由

§31.4〜§31.8 では、**order-control Visit** を単位とする AWT・AWWT と平均 Visit 数から、

\[
\text{ACWT} = \text{Visit 単位 AWT} \times \text{平均 Visit 数}
\]

\[
\text{ACWWT} = \text{Visit 単位 AWWT} \times \text{平均 Visit 数}
\]

と導出した。

この恒等式は、対象とする **waiting event 集合を漏れなく網羅する Visit 集合**については **数理的に正しい**。

しかし、現在の UXsim における **order-control Visit** は、TVT-MP・BATCH 等の **order-control 対象 Node への訪問**を表す **内部概念**である。

次の区間・訪問を **必ずしも網羅しない**。

- **order-control 対象外 Node**
- **external Node**
- UXsim の **自動 route choice** により経路途中で通過する **external Node**
- 最後の内部交差点から destination の external Node へ向かう **最終 Link**
- **signalized UXsim** 等、order-control Visit を **同じ形で生成しない**制御方式

したがって、**order-control Visit 数を使う ACWT・ACWWT** は、**network 全体を表す方式共通指標にならない**。

特に、**signalized UXsim、FCFS、BATCH、TVT-MP が Node ごとに混在する network** でも、ACWT・ACWWT は **同じ定義で計算できなければならない**。

**確定判断:**

- **order-control Visit 数**を **network 全体の ACWT・ACWWT 算出に使わない**
- **平均 Visit 数**を **network 全体の経路長や自由流所要時間の代替に使わない**
- §31.4〜§31.8 の Visit 数による導出は、**採用前の検討過程**として残す
- **network 全体の正式定義としては不採用**
- **最新定義は本 §31.18 を正本**とする

#### 31.18.2 UXsimのNode通過時間に関する原典確認

**原典:** `uxsim/uxsim.py`、`Node._transfer_one_vehicle_between_links()`

**確認した処理:**

- 通過を許可された **同じ `W.T` 内**で Vehicle を **inlink から outlink へ移す**
- outlink 進入時に、`vehicle.link_arrival_time = W.T * DELTAT` とする
- Vehicle を outlink の **x=0** へ置く
- inlink で残った **`move_remain`** を outlink へ **引き継ぐ**
- 次の式で同じ timestep 内の残余移動距離を outlink 側へ換算する

\[
x_{\text{next}} = \text{vehicle.move\_remain} \times \text{outlink.u} / \text{inlink.u}
\]

- Vehicle を **同じ timestep 内**で outlink 上の **`x_next` まで進める**
- **Node 自体に物理的長さや固定通過時間を設定していない**
- **無信号、無競合、capacity 制約なし、clearance 制約なし**なら、Node 境界で **固定 1 timestep を追加しない構造**である
- **signal、clearance、下流入口空間不足、capacity、priority** 等により transfer できず待つ時間は **実旅行時間へ含まれる**

**ただし:**

- UXsim の離散 timestep 境界に **オフバイワンがないこと**は、**単車両・無交通・複数 Link の最小 trial** で **実作動確認する**
- **原典読解だけ**で **数値的一致を未検証のまま断定しない**

#### 31.18.3 実旅行時間

Vehicle **z** の実旅行時間を、

\[
\text{TT}_z = t_z^{(\text{trip end})} - t_z^{(\text{departure})}
\]

とする。

UXsim では `Vehicle.end_trip()` で、

- `arrival_time = W.T`
- `travel_time = (arrival_time - departure_time) * DELTAT`

を保存する。

**TT_z** には、出発から trip end までの **全経過時間**が含まれる。少なくとも次を含む。

- 起点で network へ進入できず待つ時間
- Link 上の自由走行
- Link 上の queue、congestion、spillback
- signal 待ち
- FCFS、BATCH、TVT-MP 等による Node passage 待ち
- clearance 待ち
- 下流 Link 入口空間不足
- capacity 制約
- priority 待ち
- 最終 OD Link 走行
- trip end までの全経過時間

#### 31.18.4 同一実走行経路の最短旅行時間

Vehicle **z** の実走行経路を **actual_route_z** とする。

同じ実走行経路を、**他 Vehicle なし**、**待機なし**、**signal・priority・capacity 等による追加待ちなし**で走った場合の **UXsim 上の最短旅行時間**を、

\[
T_{\min,z}
\]

と定義する。

**一般形:**

\[
T_{\min,z} = \sum_{\text{link} \in \text{actual\_route}_z} \frac{\text{length}_{\text{link}}}{\text{free\_flow\_speed}_{\text{link}}}
\]

Node 自体に **固定通過時間がない**ことを原典確認したため、原則として **Link 自由流時間の合計**を用いる。

今回の **全 Link 200 m、free-flow speed 60 km/h** 条件では、

\[
200 / (60 / 3.6) = 12 \text{ 秒}
\]

なので、

\[
T_{\min,z} = 12 \times \text{actual traveled Link count}_z
\]

と **簡約できる**。

**ただし正式実装では固定値 12 を直接使わず**、各実走行 Link について **length / free_flow_speed** を合計する。

**理由:**

- 将来の **異質 Link** へ対応できる
- Link 長・速度条件の変更に耐える
- **signalized UXsim、FCFS、BATCH、TVT-MP、混在 network** へ共通適用できる

**実走行経路の正本:**

- `Vehicle.traveled_route()`
- `Vehicle.log_t_link`
- 実際に通過した **Link object 列**

**禁止:**

- Vehicle 名や OD 名から経路を **推測しない**
- order-control Visit 数から Link 数を **推測しない**
- **Link 数 = Visit 数 + 1** のような **固定補正式を使わない**
- **external Node が中継地点にならないと仮定しない**

**最新参照（2026-11-04、不採用注記）:** 本節の **Σ(length/u)** および **T_{\min,z} = Σ length/u** は **定義検討過程の歴史的記録**である。**CASE 1〜3** では解析和だけでは **UXsim 最短旅行時間**と一致せず、**1 + Σ(length/u)** は **CASE 4** で **反証**された。**正式 T_{\min,z}** は **§31.18.12** の **reference replay**（**uxsim_reference_minimum_trip_time_s**）。本節を **最新定義として読まない**。

#### 31.18.5 Vehicle単位の累積waiting time

Vehicle **z** の **network 全体**における累積 waiting time を、

\[
\text{CW}_z = \text{TT}_z - T_{\min,z}
\]

と定義する。

**意味:**

- 同じ実走行経路を自由流で完遂する最短時間を超えて、実際に追加で要した **全時間**
- **passive delay** を含む
- TVT-MP で Seller が取引により自発的に受け入れた **active delay** も含む
- **signal、FCFS、BATCH、TVT-MP、capacity、queue、spillback** 等による追加時間を **制御方式に依存せず含む**
- **external Node、途中の external Node、最終 OD Link、order-control 対象外 Node** も実旅行時間と実走行経路に含まれるため **欠落しない**

この **CW_z** は、数理的には **actual-route-conditioned delay** と同じ時間量である。

ただし、本研究では **active delay も含む**ことを明示するため、**waiting time** という用語を **維持**する。

#### 31.18.6 ACWTの最新定義

全 Vehicle 数を **N** とする。

**ACWT:**

\[
\text{ACWT} = \frac{1}{N} \sum_z \text{CW}_z = \frac{1}{N} \sum_z \bigl(\text{TT}_z - T_{\min,z}\bigr)
\]

**正式名称候補:** Average Cumulative Waiting Time (per Vehicle)

**日本語:** Vehicle 当たり平均累積 waiting time

**位置付け:**

- **passive delay と active delay を含む Vehicle 当たり平均遅延**
- **特別な独立性能指標ではない**
- 最重要指標 **ACWWT** を定義・解釈するための **前段となる基礎時間量**
- **全方式共通の network-wide 指標**
- **order-control Visit、TVT role、Node の制御方式に依存しない**

§31.6 の Visit 数による ACWT 導出は **network 全体の最新定義として不採用**。**本 §31.18.6 を最新正本**とする。

#### 31.18.7 ACWWTの最新定義

Vehicle **z** の true VOT を **C_z** とする。

**ACWWT:**

\[
\text{ACWWT} = \frac{1}{N} \sum_z C_z \text{CW}_z = \frac{1}{N} \sum_z C_z \bigl(\text{TT}_z - T_{\min,z}\bigr)
\]

**位置付け:**

- 各 Vehicle の **network 全体の累積 waiting time** を **true VOT** で重み付け
- 本研究の方式比較における **最重要指標**
- **high-VOT Vehicle** の時間損失をより大きく評価
- **signalized UXsim、FCFS、BATCH、TVT-MP、混在 network** へ **同じ式**を適用
- TVT-MP の **nonparticipating Vehicle にも true VOT を適用**
- **申告 VOT の有無**や **取引参加状態**によって評価対象から **除外しない**

§31.7 の Visit 数による ACWWT 導出は **network 全体の最新定義として不採用**。**本 §31.18.7 を最新正本**とする。

#### 31.18.8 Visit概念の今後の用途

**order-control Visit** は次の用途に **限定**する。

- TVT-MP 取引形成
- BATCH 形成
- baseline / Candidate / actual passage 比較
- Buyer / Seller role 評価
- Node 単位順位
- transaction audit
- 取引の直接効果分析

**order-control Visit を次には使わない。**

- network 全体 ACWT の母集団
- network 全体 ACWWT の母集団
- network 全体の経路長
- 自由流所要時間
- travel time
- route-conditioned delay
- signalized UXsim を含む共通総合評価の分母

**Visit 単位 AWT・AWWT:**

- **network 全体の中核指標から外す**
- 単一 Node、取引直接効果、Buyer・Seller 評価等で必要になった場合の **補助分析候補**
- **現時点では正式実装を保留**
- Node 別・時間帯別詳細分析と同様、**必要になった場合だけ追加**

#### 31.18.9 主表の訂正

§31.8 の旧主表案は **歴史的検討として残す**が、**最新主表から次を外す**。

- Visit 単位 AWT
- 平均 Visit 数
- Visit 単位 AWWT

**最新主表の候補列:**

- 方式
- 平均実走行 Link 数
- 平均実走行経路自由流時間
- 平均旅行時間
- 総旅行時間
- ACWT
- ACWWT
- VOT 加重累積 waiting time 総量
- 最終 Vehicle 完走時刻
- 全車完走
- 交通解消

**行:**

- signalized UXsim
- FCFS
- BATCH
- TVT-MP
- 必要に応じて **混在制御 network**

**重要:**

- **ACWT は平均遅延と同じ時間量**なので、**平均遅延を別の独立列として重複表示しない**
- **総累積 waiting time** は **N × ACWT**
- ACWWT に対応する総量は **N × ACWWT**
- **平均旅行時間**は **経路長差と waiting time の双方**を含む
- **平均実走行 Link 数**と **平均自由流時間**は **経路差を説明する補助値**

#### 31.18.10 Role別評価との分離

**Network-wide ACWT・ACWWT:**

- **全 Vehicle**、または **固定 Vehicle 集合**について計算する

**Nonparticipating:**

- 出発から trip end まで **固定された Vehicle 属性**
- 同じ **600 台**について FCFS と TVT-MP の ACWT・ACWWT を計算できる

**Buyer・Seller:**

- 固定 Vehicle 属性ではなく **取引ごとの Visit role**
- **network-wide ACWT・ACWWT の定義へ混入しない**
- **Role-Visit 方式**か **role 経験 Vehicle 方式**かは **引き続き未確定**
- **Seller unsatisfied 率は必須**
- **新規補償込み独自式は導入しない**

#### 31.18.11 実装前の最小検証

正式実装前に、**単車両・無交通の最小 trial** で次を確認する。

**最低限:**

- 1 Link
- 複数 Link
- 内部 Node 通過
- external Node を途中経由
- 最終 OD Link
- 全 Link 同一長・速度
- 必要なら異質 Link 長・速度

**確認:**

- `Vehicle.travel_time`
- `Vehicle.traveled_route()` の Link 列
- **Σ length / free_flow_speed**
- Node 通過による **固定追加時間の有無**
- timestep 境界の **off-by-one**
- **trip end 時刻**
- **CW_z** が **0** または **UXsim 離散処理上の期待値**になること
- **`Vehicle.departure_time`**
- **`Vehicle.traveled_route(include_departure_time=True)`** で得られる **予定出発時刻**
- **`Vehicle.log_t_link`** に記録された **最初の Link 進入時刻**
- **予定出発時刻**と **最初の Link 進入時刻**の **差**
- **起点で network へ直ちに進入できる無交通条件**では、その差が **0** または **UXsim の離散処理上の期待値**になること
- **起点で network へ進入できず待つ条件**では、その **待ち時間**が **`Vehicle.travel_time`** および **`CW_z`** へ **含まれる**こと

**起点流入待ち（理由）:**

- `Vehicle.end_trip()` の **`travel_time`** は **`arrival_time − departure_time`** で計算される
- したがって、**予定出発後**に **最初の Link へ入るまでの待ち時間**も **実旅行時間**へ **含まれる**
- **ACWT・ACWWT** の **方式共通 network 定義**では、この **起点流入待ちを欠落させてはならない**
- **単車両・無交通 trial** で、**予定出発時刻**、**最初の Link 進入時刻**、**trip end 時刻**の **境界関係**を **実作動確認**する

この検証前に、**T_{min,z} = Σ length/u** が **数値的に完全一致する**と **確定事項として扱わない**。

**最新参照（2026-11-04）:** 本節で列挙した **単車両・無交通最小検証は完了**した。**詳細結果**は **§31.18.12**。**全 5 ケース合格**。**次の課題**は **reference replay helper** と **route signature / cache** 設計（§31.18.12.9）。

#### 31.18.12 単車両・無交通reference replayによるT_min,z実作動検証

**最新正本（T_{\min,z}）:** 本 **§31.18.12**。**検証スクリプト:** `research_scripts/validate_uxsim_single_vehicle_network_wide_waiting_time_basis.py`（**production・tests 非変更**、**output file なし**、**console 検証**）。

##### 31.18.12.1 検証目的

方式共通 **network-wide** 累積 waiting time の基礎式:

\[
\text{CW}_z = \text{TT}_z - T_{\min,z}
\]

について、**T_{\min,z}** を **どのように算定すべきか**を **実作動検証**した。

**確認対象:**

- `Vehicle.travel_time`
- `Vehicle.traveled_route()`
- `Vehicle.log_t_link`
- `departure_time`
- **最初の Link 進入時刻**
- **trip end 時刻**
- **Node 通過**
- **external Node 中継**
- **最終 OD Link**
- **異質 Link**
- **起点流入待ち**
- **timestep 境界**
- **`move_remain`**
- **浮動小数点境界**

**検証スクリプト:** `research_scripts/validate_uxsim_single_vehicle_network_wide_waiting_time_basis.py`

**変更禁止（実施）:** **production**、**tests**、**既存 research script** は **変更していない**。**output file** は **生成せず**、**console 上**で検証した。

##### 31.18.12.2 初回仮説とCASE 1による反証

**初回仮説:**

\[
T_{\min,z} = \sum (\text{length} / \text{free\_flow\_speed})
\]

**CASE 1:**

- **1 Link**
- length **200 m**、free-flow speed **60/3.6 m/s**
- **解析的自由流時間 12 秒**
- **departure_time T=0**
- **first Link entry T=1**（秒表記は log / traveled_route 上の観測）
- **trip end T=13**
- **`Vehicle.travel_time` = 13 秒**

単純な **Σ(length/u)=12 秒** を使うと、

\[
\text{CW}_z = 13 - 12 = 1 \text{ 秒}
\]

となった。

この **1 秒**は **混雑**や **Node 通過待ち**ではなく、UXsim の **処理順**により、**予定出発 T=0** の Vehicle が **T=0 末尾**に **home から wait** へ移り、**T=1** の **`Node.generate()`** で **最初の Link** へ進入する **起点流入境界**として生じた。

したがって、**Σ(length/u) だけ**では **UXsim 上の最小旅行時間**を **常に表せない**。

##### 31.18.12.3 第二仮説とCASE 4による反証

**CASE 1〜3** の結果から、一時的に次を仮定した。

\[
T_{\min,z} = 1 \text{ 秒} + \sum (\text{length}/u)
\]

しかし **CASE 4** で **反証**された。

**CASE 4:**

- **3 Link**
- Link 1: length **120 m**、speed **10 m/s**、解析時間 **12 秒**
- Link 2: length **200 m**、speed **20 m/s**、解析時間 **10 秒**
- Link 3: length **300 m**、speed **15 m/s**、解析時間 **20 秒**
- **Σ(length/u)=42 秒**
- departure **T=0**
- first Link entry **T=1**
- Link 2 entry **T=13**
- Link 3 entry **T=23**
- trip end **T=42**
- **`Vehicle.travel_time`=42 秒**

したがって、

\[
1 + \sum(\text{length}/u) = 43 \text{ 秒}
\]

ではなく、**実際の無交通旅行時間**は **42 秒**だった。

**不採用:**

\[
T_{\min,z} = 1 + \sum(\text{length}/u)
\]

という **一般式**は **採用しない**。

##### 31.18.12.4 CASE 4 trajectoryによる原因確認

**CASE 4** の **trajectory trace**（`--case4-trajectory-trace`）では次を確認した。

- **T=1** で **l1** へ進入し、**同じ timestep 内**に **x=10 m** まで進行
- **T=13** で **l2** へ進入し、**同じ timestep 内**に **x=20 m** まで進行
- **T=23** で **l3** へ進入し、**同じ timestep 内**に **x=15 m** まで進行
- **T=42** で **l3 終端**へ到達し、**同じ timestep** に **trip end**
- **Node 自体**に **固定通過時間はない**
- **Link 進入 timestep 内の移動**、**move_remain**、**速度比換算**、**trip-end 境界**、**浮動小数点表現**が **UXsim 上の最短旅行時間**へ **影響**する

**重要:**

- **起点流入境界 1 秒**を **常に**解析自由流時間へ **加算してはならない**
- **Node 数**や **Link 数**ごとの **固定補正**も **行わない**
- **解析式**で UXsim の **離散時間挙動**を **完全再現しようとしない**

##### 31.18.12.5 正式なT_min,z定義

Vehicle **z** の **正式な T_{\min,z}** は、次の **UXsim reference replay** によって求める。

**reference World 条件:**

- 実 World で Vehicle **z** が **実際に通過したものと同一の Link 列**
- **同じ Link 順序**
- 各 Link の **length**、**free_flow_speed**、**jam_density**、**number_of_lanes**
- **同じ DELTAT**、**同じ DELTAN**
- **Vehicle 1 台**、**departure timestep 0**
- **route を明示的に固定**
- **他 Vehicle なし**
- **signal なし**、**order-control なし**、**Node capacity なし**
- **capacity_in / capacity_out** による **追加待ちなし**
- **user_function なし**、**congestion なし**

この reference World における **`Vehicle.travel_time`** を **uxsim_reference_minimum_trip_time_s** とし、**正式な T_{\min,z}** とする。

\[
T_{\min,z} = \text{uxsim\_reference\_minimum\_trip\_time\_s}(\text{actual\_route}_z)
\]

\[
\text{CW}_z = \text{TT}_z - T_{\min,z}
\]

**解析値** **Σ(length / free_flow_speed)** は **参考値**として **保持してよい**が、**正式な T_{\min,z} として使用しない**。

##### 31.18.12.6 Route signature

将来の本実装では、Vehicle ごとに reference World を **個別実行せず**、**同一経路条件**を **route signature** でまとめる。

**route signature 候補:**

- **Link 名の順序**
- 各 Link の **length**
- 各 Link の **free_flow_speed**
- 各 Link の **jam_density**
- 各 Link の **number_of_lanes**
- **DELTAT**
- **DELTAN**

**同一 signature** の Vehicle は **同じ reference replay 結果**を **共有**する。

**留保（未確定）:**

- 現在の **検証 script** では **memory 上**に signature を **表示しただけ**
- **永続 cache** は **未実装**
- 本実装の **cache key 構成**は **まだ最終確定していない**
- reference World が **実 World の最小旅行時間**に **影響する全条件**を **保持しているか**、**実装前**に **追加確認**する
- **不要な制御属性**を signature へ **混入させない**
- **最小旅行時間**へ **影響する属性**を **欠落させない**

**最新参照（2026-11-04）:** **route signature 候補属性**の **感度検証**は **§31.18.13** で **完了**。**現時点**の **物理的必須属性**は **Link 順序**、**length**、**free_flow_speed**、**DELTAT**。**最新 cache key 候補**は **§31.18.13.10**。**最終 cache 設計**は **未完了**（本節の **候補リスト**は **検討過程の歴史的記録**として **残す**）。

##### 31.18.12.7 5ケースの確定結果

| CASE | 概要 | analytical Σ(length/u) | replay T_{\min,z} | actual TT_z | CW_z | 結果 |
|------|------|------------------------|-------------------|-------------|------|------|
| **1** | 1 Link | **12 s** | **13 s** | **13 s** | **0 s** | **PASS** |
| **2** | 3 Link・内部 Node | **36 s** | **37 s** | **37 s** | **0 s** | **PASS**（Node 通過ごとの固定追加時間 **なし**） |
| **3** | external 途中経由・3 Link | **36 s** | **37 s** | **37 s** | **0 s** | **PASS**（intermediate external 前後・**最終 OD Link**・**traveled_route() 3 Link**） |
| **4** | 異質 3 Link | **42 s** | **42 s** | **42 s** | **0 s** | **PASS**（**1+Σ** を **反証**） |
| **5** | capacity_in 起点待ち・1 Link | **12 s** | **13 s** | **17 s** | **4 s** | **PASS** |

**CASE 5 補足:**

- **scheduled departure T=0**、**actual first Link entry T=5**、**reference first Link entry T=1**
- **additional origin wait = 4 秒**（**起点 vertical queue 待ち**が **CW_z** へ **含まれる**）

**全体:** **All cases passed**（検証 script 実行結果）。

##### 31.18.12.8 ACWT・ACWWTへの反映

**最新定義:**

\[
\text{TT}_z = \text{実 World の Vehicle.travel\_time}
\]

\[
T_{\min,z} = \text{同一実走行経路の UXsim reference replay における Vehicle.travel\_time}
\]

\[
\text{CW}_z = \text{TT}_z - T_{\min,z}
\]

\[
\text{ACWT} = \frac{1}{N} \sum_z \text{CW}_z
\]

\[
\text{ACWWT} = \frac{1}{N} \sum_z C_z \text{CW}_z
\]

**位置付け:**

- **ACWT** は **active delay** を含む **Vehicle 当たり平均遅延**
- **ACWT** は **ACWWT** の **前段**となる **基礎時間量**
- **ACWWT** が **方式比較の最重要指標**
- **signalized UXsim、FCFS、BATCH、TVT-MP、混在 network** へ **共通適用**
- **order-control Visit 数**は **使わない**
- **external Node、中継 external、最終 OD Link、order-control 対象外 Node** も **欠落しない**

##### 31.18.12.9 次の実装課題

1. **検証 script** の **static validation**、**全 5 ケース**、**failure history** を **正本化**（本 **§31.18.12**）
2. **route signature** に必要な **Link・World 属性**を **読取り専用**で **確定**

**最新注記（2026-11-04）:** **route signature 候補属性**の **感度検証**（**CASE 6A〜6E-2**）は **完了**（**§31.18.13**）。**次**は **float key**、**audit identity**、**DELTAN=1 validation**、**reference 標準条件**、**cache lifecycle** の **設計**（**§31.18.13.11**）。

3. **reference replay helper** の **設計**
4. **memory cache** の **key・value・lifecycle** 設計
5. 実 World **Vehicle ごと**の **actual route 抽出**
6. **route signature ごと**の **reference replay**
7. Vehicle ごとの **TT_z、T_{\min,z}、CW_z** 算出
8. 全 Vehicle の **ACWT** 算出
9. **true VOT** を使った **ACWWT** 算出
10. **Nonparticipating 固定 600 台**の **ACWT・ACWWT** 算出
11. **FCFS、BATCH、TVT-MP、signalized UXsim** **共通検証**
12. **小規模 trial** で **manual 再計算**と **一致確認**
13. **その後**に **3,000 台 output** へ **適用**
14. **評価指標実装後**に **高速化調査**へ進む

**禁止:**

- **Σ(length/u)** を **正式 T_{\min,z}** として **使用**
- **1 + Σ(length/u)** を **正式 T_{\min,z}** として **使用**
- **Visit 数**から **T_{\min,z}** を **推測**
- Vehicle ごとに **無条件**で **reference replay** を **重複実行**
- **route signature 検証前**に **cache** を **production** へ **実装**
- **production** を **直接変更**して **定義検証**を **省略**

#### 31.18.13 Reference replay route signature属性感度検証

**検証スクリプト:** `research_scripts/validate_uxsim_single_vehicle_network_wide_waiting_time_basis.py`（**CASE 1〜5** は **変更なし**。**console のみ**、**file 出力なし**）。

##### 31.18.13.1 目的

**同一実走行経路**の **無交通 UXsim reference replay** を **route signature 単位**で **共有**するため、**物理的 T_{\min,z}** へ **必要な属性**と **不要な属性**を **分離**した。

**追加した感度 CASE:**

- **CASE 6A:** jam_density
- **CASE 6B:** number_of_lanes
- **CASE 6C:** Link 名
- **CASE 6D:** DELTAT
- **CASE 6E-1:** DELTAN 変更、**REACTION_TIME 固定**
- **CASE 6E-2:** DELTAN 変更、**DELTAT 固定**

**全体:** **All cases passed**（**CASE 1〜5** も **再合格**）。

##### 31.18.13.2 共通検証条件

感度 CASE では **原則**として次を使用した。

- **3 Link 直列**
- 各 Link **length = 200 m**
- 各 Link **free_flow_speed = 60/3.6 m/s**
- **Vehicle 1 台**、**departure timestep = 0**、**route 固定**
- **他 Vehicle なし**、**congestion なし**
- **signal なし**、**order-control なし**、**Node flow_capacity なし**、**user_function なし**
- **file 出力なし**

**capacity 経由影響**を **除外**する CASE では、

\[
\text{NON\_BINDING\_CAPACITY} = 1000000.0
\]

を **capacity_in** と **capacity_out** へ **明示的に設定**した。

これにより、

- **自由走行・離散時間境界**への **直接影響**
- **capacity 経由**の **間接影響**

を **分離**した。

##### 31.18.13.3 CASE 6A: jam_density

**変更:** jam_density = **0.05**、**0.12**、**0.45**（Link ごと）

**固定:** **length**、**free_flow_speed**、**number_of_lanes = 1**、**DELTAN = 1**、**REACTION_TIME = 1**、**DELTAT = 1**、**Link 順序**、**route**、**非拘束 capacity**

**結果:**

| 量 | 値 |
|----|-----|
| actual travel_time | **37 s** |
| reference replay | **37 s** |
| CW_z | **0 s** |
| CASE 2 との差 | **0 s** |
| 判定 | **PASS** |

**限定的結論:** **単車両**、**leader なし**、**capacity 非拘束**の reference replay では、**jam_density** は **物理的 T_{\min,z}** を **変えなかった**。**jam_density** は **派生 capacity** へ **影響し得る**ため、reference World では **capacity_in / out** を **非拘束値**へ **固定**する。**この条件**では **jam_density** を **物理 cache key** へ **含める必要はない**。

##### 31.18.13.4 CASE 6B: number_of_lanes

**変更:** number_of_lanes = **2**、**3**、**2**（Link ごと）

**固定:** **length**、**free_flow_speed**、**jam_density**、**DELTAT = 1**、**DELTAN = 1**、**route**、**非拘束 capacity**、**Vehicle 1 台**（**leader なし**）

**結果:**

| 量 | 値 |
|----|-----|
| actual travel_time | **37 s** |
| reference replay | **37 s** |
| CW_z | **0 s** |
| CASE 2 との差 | **0 s** |
| 判定 | **PASS** |

**限定的結論:** **単車両**、**leader なし**、**capacity 非拘束**の reference replay では、**number_of_lanes** は **物理的 T_{\min,z}** を **変えなかった**。**number_of_lanes** は **capacity** や **leader spacing** へ **影響し得る**が、**今回の reference World** では **それらを除外**している。**この条件**では **number_of_lanes** を **物理 cache key** へ **含める必要はない**。

##### 31.18.13.5 CASE 6C: Link名

**変更:** **l1、l2、l3** を使わず、**link_alpha**、**link_beta**、**link_gamma** へ変更。**物理条件**は **CASE 2** と **同一**（**CASE 6C** は **UXsim 既定 capacity**、**NON_BINDING_CAPACITY なし**）。

**結果:**

| 量 | 値 |
|----|-----|
| actual travel_time | **37 s** |
| reference replay | **37 s** |
| CW_z | **0 s** |
| CASE 2 との差 | **0 s** |
| 判定 | **PASS** |

**結論:**

- **Link 名**は **物理的 T_{\min,z}** へ **影響しない**
- **Link 名**は **物理 cache key** の **必須属性ではない**

**ただし** Link 名は **監査情報**として **有用:**

- **route 対応確認**
- **debug**
- **cache 衝突診断**
- **人間による経路確認**
- **出力監査**

したがって **物理 signature** と **audit identity** を **分離**する。

##### 31.18.13.6 CASE 6D: DELTAT

**変更:** **DELTAN = 1** を維持、**REACTION_TIME = 0.5 s**、**DELTAT = 0.5 s**

**結果:**

| 量 | 値 |
|----|-----|
| actual travel_time | **36 s** |
| 同一 DELTAT の reference replay | **36 s** |
| CW_z | **0 s** |
| DELTAT = 1 の **診断 reference**（**CW_z に不使用**） | **37 s** |
| 判定 | **PASS** |

**結論:**

- **DELTAT** は **物理的 T_{\min,z}** へ **影響する**
- **actual World** と **reference World** で **DELTAT** を **一致**させる **必要がある**
- **DELTAT** は **物理 cache key** の **必須属性**

**DELTAT** が **異なる reference 結果**を **CW_z 算出**へ **使用してはならない**。

##### 31.18.13.7 CASE 6E-1: DELTAN変更、REACTION_TIME固定

**条件:** **DELTAN = 2**、**REACTION_TIME = 1 s**、**DELTAT = 2 s**

**結果:**

| 量 | 値 |
|----|-----|
| actual travel_time | **36 s** |
| reference replay | **36 s** |
| CW_z | **0 s** |
| 判定 | **PASS** |

**解釈:**

- **REACTION_TIME 固定**で **DELTAN** を変えたため **DELTAT も変化**した
- **この結果**を **DELTAN 単独**の効果として **読まない**
- **DELTAN 単独影響**は **CASE 6E-2** で **確認**する

##### 31.18.13.8 CASE 6E-2: DELTAN変更、DELTAT固定

**条件:** **DELTAN = 2**、**REACTION_TIME = 0.5 s**、**DELTAT = 1 s**、**capacity_in / out 非拘束**

**結果:**

| 量 | 値 |
|----|-----|
| actual travel_time | **37 s** |
| reference replay | **37 s** |
| CW_z | **0 s** |
| CASE 2 との差 | **0 s** |
| 判定 | **PASS** |

**限定的結論:** **単車両**、**leader なし**、**capacity 非拘束**、**DELTAT 固定**の条件では、**DELTAN** は **物理的 T_{\min,z}** を **変えなかった**。

**ただし** **DELTAN** は **platoon size** であり、**capacity check** や **leader spacing** へ **影響し得る**。**一般的な signature** から **完全に除外**できるかは **未確定**。

**本研究**では **FCFS・BATCH・TVT-MP** が **DELTAN = 1** を **要求**するため、**当面**は次とする。

- **評価対象 World** の **DELTAN = 1** を **前提条件**として **検証**
- **reference World** も **DELTAN = 1**
- **DELTAN** を **可変一般化しない**
- **cache key 最小化**のため **無断で除外**するのではなく、**World 前提条件**として **固定**する

##### 31.18.13.9 属性分類

**1. 物理的 T_{\min,z} に必須と確認済み:**

- **Link 順序**
- 各 Link の **length**
- 各 Link の **free_flow_speed**
- **DELTAT**

**2. 今回の reference 条件では物理的 T_{\min,z} を変えなかった:**

- **jam_density**
- **number_of_lanes**
- **Link 名**
- **DELTAN**（**DELTAT 固定・単車両・capacity 非拘束**に **限定**）

**3. Reference World で待ち要因除外のため固定:**

- **capacity_in = NON_BINDING_CAPACITY**
- **capacity_out = NON_BINDING_CAPACITY**
- **signal なし**、**order-control なし**、**Node flow_capacity なし**
- **Node user_function なし**、**Link user_function なし**
- **Vehicle 1 台**、**route 固定**

**4. 物理計算には不要だが監査・cache 識別に有用:**

- **Link 名列**

**5. 未確定:**

- **production 用 cache key** の **最終形式**
- **float 値**の **正規化または丸め**
- **cache lifecycle**
- **Link 名**を **物理 key** と **別 audit field** へ持つ **具体的方法**
- **DELTAN** を **1 以外**へ **一般化**する場合の **扱い**

##### 31.18.13.10 物理cache key候補

**現時点の有力候補:**

```
(
    DELTAT,
    (
        (length_1, free_flow_speed_1),
        (length_2, free_flow_speed_2),
        ...
    ),
)
```

**重要:**

- **Link 順序**を **維持**する
- **Link 名**を **物理値**として **扱わない**
- **float** を **無断で丸めない**
- **actual World** から取得した **length** と **free_flow_speed** の **値**を **使用**する
- **production 実装前**に、**float key** の **安定性**を **検討**する
- **DELTAN = 1** を **World 前提条件**として **独立検証**する
- **Link 名列**は **audit identity** として **別保持**する **候補**

**本小節**で **cache** を **実装しない**。

**最新参照（2026-11-04）:** **float 安全性**と **物理識別値**の **検証**は **§31.18.14** で **完了**。**数値**は **丸めず**、**actual World** の **float** を **そのまま**使用する。**speed** は **`link.u`** を **使用**する（**`free_flow_speed` 表示値だけ**に **依存しない**）。**Link 名**は **audit identity** へ **分離**。**最新候補**は **§31.18.14.10**。**production 実装**は **未着手**。

##### 31.18.13.11 次の作業

1. **float 値**を **物理 cache key** へ使う **方法**を **確定**

**最新注記（2026-11-04）:** **float key**（**物理識別値**）の **検証**は **完了**（**§31.18.14**）。**次**は **audit identity**、**DELTAN=1 validation**、**reference 標準条件**、**共有辞書**の **所有者・存続範囲・保存値** の **設計**（**§31.18.14.12**）。

2. **audit identity** としての **Link 名列**の **保持方法**を **確定**
3. **DELTAN = 1 前提**の **validation 方法**を **確定**
4. **reference World 標準条件**を **確定**
5. **cache key**、**cache value**、**cache lifecycle** を **設計**
6. **reference replay helper** を **設計**
7. **小規模 route signature 重複 case** で **cache hit** を **検証**
8. **Vehicle 別 CW_z** 算出
9. **ACWT** 算出
10. **ACWWT** 算出
11. **Nonparticipating 固定 600 台**
12. **4 方式共通検証**
13. **小規模 manual 一致確認**
14. **3,000 台 output** 適用
15. **その後**に **高速化調査**

**禁止:**

- **jam_density** や **number_of_lanes** を **根拠なく物理 key** へ **追加**
- **Link 名**を **物理属性**として **扱う**
- **DELTAT** を **key** から **落とす**
- **float 値**を **根拠なく丸める**
- **DELTAN 一般化**を **検証なし**に **採用**
- **reference World** へ **capacity 待ち**を **残す**
- **cache 設計前**に **production** へ **実装**

#### 31.18.14 同一走行条件の物理識別値とfloat安全性の検証

**検証スクリプト:** `research_scripts/validate_uxsim_single_vehicle_network_wide_waiting_time_basis.py`（**CASE 1〜6** **変更なし**。**CASE 7A〜7G** **追加**。**console のみ**）。

##### 31.18.14.1 目的

**同じ走行条件**の **reference replay 結果**を **安全に共有**するため、次を **実作動確認**した。

- **同じ数値条件**を **同一条件**として **扱える**こと
- **異なる Link 順序**を **別条件**として **扱える**こと
- **異なる DELTAT** を **別条件**として **扱える**こと
- **微小に異なる length** を **別条件**として **扱える**こと
- **Python** が **実際に同じ float** として **保持した値**は **同一条件**として **扱う**こと
- **Link 名**を **物理条件**から **分離**できること
- **実際の移動計算**に用いる **`link.u`** を **使用**すること
- **数値**を **無断で丸めない**こと

**追加 CASE:** **7A** 同じ数値、**7B** Link 名のみ、**7C** Link 順序、**7D** DELTAT、**7E** length 微小差、**7F** speed 微小差、**7G** **`link.u`** と **速度変更**

**既存 CASE 1〜6** も **再合格**。**全体:** **All cases passed**

##### 31.18.14.2 正式な物理識別値候補

**同一評価処理内**で **reference replay 結果**を **共有**するための **物理識別値候補:**

```python
physical_route_key = (
    float(W.DELTAT),
    tuple(
        (
            float(link.length),
            float(link.u),
        )
        for link in actual_route_links
    ),
)
```

**意味:**

- **第 1 要素**は **実 World** の **DELTAT**
- **第 2 要素**は **実走行順**を **維持**した **Link 物理条件列**
- 各 Link について **length** と **`link.u`** を **保持**
- **Link 順序**を **変更しない**
- **Link 名**を **物理識別値**へ **含めない**
- **`round`** を **使用しない**
- **表示用文字列**を **正式な識別値**として **使用しない**

**hash 可能な tuple** として、**同一評価処理内**の **memory 辞書**の **key 候補**とする。**永続保存形式**は **未確定**。

##### 31.18.14.3 CASE 7A: 同じ数値

**条件:** **DELTAT=1**、**3 Link**、各 **length=200**、各 **u=60/3.6**。**同じ数値**を **別 object** から **2 本作る**。

**結果:** **物理識別値同一**、**hash 同一**、**1 つ目**で **辞書保存**した値を **2 つ目**で **取得**、**entry 数=1**、**PASS**

**結論:** **同じ数値条件**は **安全に同一条件**として **扱える**。

##### 31.18.14.4 CASE 7B: Link名だけ異なる

**比較:** **l1/l2/l3** と **link_alpha/link_beta/link_gamma**。**length・u・DELTAT・順序**は **同一**。

**結果:** **物理識別値同一**、**hash 同一**、**辞書 entry=1**、**Link 名列は異なる**、**PASS**

**結論:**

- **Link 名**は **物理 T_{\min,z}** を **区別**するためには **不要**
- **物理条件**が **完全に同じ**なら **reference replay 結果**を **共有**できる
- **Link 名列**は **経路対応確認・監査・debug・人間向け表示**のため **別保持**

**確認用 Link 名列候補:**

```python
route_audit_identity = tuple(
    link.name
    for link in actual_route_links
)
```

**物理識別値**と **確認用 Link 名列**を **混同しない**。

##### 31.18.14.5 CASE 7C: Link順序

**比較:**

- 経路 1: **(120, 10)**、**(200, 20)**、**(300, 15)**
- 経路 2: **(200, 20)**、**(120, 10)**、**(300, 15)**

**結果:** **物理識別値異なる**、**hash 異なる**、**辞書 entry=2**、**PASS**

**結論:** **同じ Link 物理条件の集合**でも **通過順序**が **異なれば別条件**。**Link 順序**を **必ず維持**する。

##### 31.18.14.6 CASE 7D: DELTAT

**比較:** **DELTAT=1.0** と **0.5**（**Link 条件同一**）

**結果:** **物理識別値異なる**、**hash 異なる**、**辞書 entry=2**、**PASS**

**結論:** **DELTAT** が **異なる reference replay 結果**を **共有してはならない**。**DELTAT** は **物理識別値の必須要素**。

##### 31.18.14.7 CASE 7E: lengthの微小差

**比較:** **length=200.0** と **200.00000000000003**

**結果:** **Python 保持 float は異なる**、**正式物理識別値は異なる**、**hash 異なる**、**辞書 entry=2**、**PASS**

**診断:** **`round(length, 10)`** では **両方 200.0** となった。

**結論:** **無断の丸め**は **異なる物理条件**を **同じものへ潰す**。**length** を **正式識別値**へ入れる際は **`round` しない**。**actual World** の **float** を **そのまま**使用する。

##### 31.18.14.8 CASE 7F: speedの微小差

**比較:** **u=60/3.6** と **u=(60/3.6)+1e-15**

**実測:** **両方** **16.666666666666668** として **保持**。**物理識別値同一**、**hash 同一**、**辞書 entry=1**、**PASS**

**結論:**

- **10 進表記**上の **式が違う**だけで **別条件**と **判断しない**
- **Python** が **実際に保持した float** に **従う**
- **同じ float** なら **同一条件**、**異なる float** なら **別条件**
- **表示文字列の見た目**で **判断しない**

##### 31.18.14.9 CASE 7G: link.u

**検証用 World** の **Link**（**simulation なし**）。

**変更前:** **free_flow_speed=16.666666666666668**、**u=16.666666666666668**

**`change_free_flow_speed(10.0)` 後:** **free_flow_speed=10.0**、**u=10.0**

**結果:** **変更前後**で **物理識別値異なる**、**hash 異なる**、**辞書 entry=2**、**PASS**

**結論:**

- **自由走行**は **`link.u`** を **使用**
- **物理識別値**も **`link.u`** を **使用**
- **`change_free_flow_speed()`** は **`free_flow_speed`** と **`u`** を **同時更新**

##### 31.18.14.10 確定方針

**物理識別値:** **DELTAT**、**Link 順序**、各 Link の **length**、各 Link の **`u`**

**使用方法:** **Python tuple**、**memory 辞書 key**、**float そのまま**、**round しない**、**文字列化しない**

**別保持:** **Link 名列**は **audit identity**、**物理識別値へ混入しない**

**前提:** **DELTAN=1**、**reference World 標準条件**は **§31.18.13**、**同一評価処理内のみ**、**永続・別 process 共有は未検証**、**production 未実装**

##### 31.18.14.11 未確定事項

- **辞書**の **所有者**（**関数 / 評価処理**）
- **生成・破棄**タイミング
- **保存値**の **構造**
- **同一物理識別値**に **複数 Link 名列**が **対応**した場合の **監査記録**
- **duplicate route 数**、**reuse 回数**等の **軽量 counter**
- **failure 時**の **診断情報**
- **production 実装場所**
- **reference replay helper** との **責務分離**

##### 31.18.14.12 次の作業

1. **Link 名列**を **audit identity** として **保持**する **具体的方法**を **確定**
2. **DELTAN=1 前提**の **validation 方法**を **確定**
3. **reference World 標準条件**を **確定**
4. **同一評価処理内** **共有辞書**の **所有者**と **存続範囲**を **設計**
5. **保存値**の **構造**を **設計**
6. **軽量 counter** を **設計**
7. **failure 時診断**を **設計**
8. **reference replay helper** を **設計**
9. **重複経路**を含む **小規模 case** で **共有動作**を **検証**
10. **Vehicle 別 CW_z** 算出
11. **ACWT** 算出
12. **ACWWT** 算出
13. **Nonparticipating 固定 600 台**
14. **4 方式共通検証**
15. **小規模 manual 一致確認**
16. **3,000 台 output** 適用
17. **その後**に **高速化調査**

**禁止:**

- **float** を **`round`**
- **decimal 文字列**を **正式物理識別値**にする
- **Link 名**を **物理値**として **扱う**
- **Link 順序**を **失う集合型**
- **DELTAT** を **省略**
- **`free_flow_speed` 表示値だけ**を参照し **`link.u`** を **無視**
- **同一評価処理を越えて** **無検証再利用**
- **設計確定前**の **production 実装**

**最新参照（2026-11-04）:** **Link 名 audit identity** の **保持設計**は **§31.18.15** で **確定**。**次**は **実装前設計 2/4** の **DELTAN=1 validation**。**production 実装**は **未着手**。

#### 31.18.15 Link名列をaudit identityとして保持する設計

**位置付け:** **実装前設計 1/4**。**production コードは実装しない**。**CASE 7B**（**§31.18.14.4**）を前提とする。

##### 31.18.15.1 目的

**1 つの physical_route_key** に **複数の route_audit_identity** が対応するとき、**Link 名列**を **失わず**、**重複登録せず**、**最初に観測した順序**で **保持**する。

**physical_route_key** は **reference replay 結果を共有できるか**を判断する値である。**route_audit_identity** は、**どの実走行 Link 列**がその結果を利用したかを **後から確認**する値である。**両者を混同しない**。

##### 31.18.15.2 物理識別値とaudit identityの分離

**物理識別値候補**（**§31.18.14.2**、**変更しない**）:

```python
physical_route_key = (
    float(W.DELTAT),
    tuple(
        (
            float(link.length),
            float(link.u),
        )
        for link in actual_route_links
    ),
)
```

**Link 名を physical_route_key へ追加しない。**

**理由:**

- **Link 名**が違っても **物理条件**が同じなら、**同じ reference replay 結果**を **共有**できる（**CASE 7B**）
- **Link 名**を **物理識別値**へ入れると、**物理的に同じ経路条件**の **再利用**を **不必要に妨げる**
- **Link 名**は **計算条件**ではなく **監査情報**である

##### 31.18.15.3 route_audit_identityの形式

**候補として確定:**

```python
route_audit_identity = tuple(
    str(link.name)
    for link in actual_route_links
)
```

**要件:**

- **実走行順**を **維持**する
- **list** ではなく **tuple** として **保持**する
- **Link 名**を **文字列**として **明示**する
- **名前を並べ替えない**
- **set** へ **変換しない**
- **同じ Link 名**が経路内で **複数回**現れる場合も、**出現順**と **回数**を **保持**する
- **Vehicle 名**、**OD 名**、**Visit 数**から **Link 名列**を **推測しない**
- **`Vehicle.traveled_route()`** から得た **実走行 Link 列**を **正本**とする

##### 31.18.15.4 1つの物理識別値に対する複数Link名列

**概念上の対応:**

```text
physical_route_key
    ->
ordered unique route_audit_identity collection
```

**要件:**

- **最初に観測した順序**を **維持**する
- **同じ route_audit_identity** を **重複登録しない**
- **異なる route_audit_identity** は **すべて保持**する
- **順序を失う単純な set だけ**を **正本にしない**
- **重複確認**を速くする必要があっても、**表示順**を保持する構造を **別に持つ**
- 将来の実装は、**初学者が追える明示的な形**を採る

**現時点の有力な概念構造**（**コードは未実装**）:

```python
audit_identities_by_physical_key = {
    physical_route_key: [
        route_audit_identity_1,
        route_audit_identity_2,
    ]
}
```

##### 31.18.15.5 重複判定と観測順序

**同じ physical_route_key** の **登録済み Link 名列**に、今回の **route_audit_identity** と **完全一致**する **tuple** がある場合:

- **新規追加しない**
- **重複回数**は、将来の **軽量 counter** で数える **候補**とする（**counter 自体は今回実装しない**。**4/4** で扱う）

**完全一致しない**場合:

- **新しい route_audit_identity** として **末尾**へ **追加**する
- **最初に観測した順序**を **維持**する

**同一 Link 名列**の判定に、次を **使わない**。

- **部分一致**
- **Link 名集合**の一致
- **先頭だけ**、または **末尾だけ**の一致

**Link 名列が違うだけ**で、**別の reference replay** を **無条件に実行しない**。

##### 31.18.15.6 Vehicleとの対応

各 **Vehicle** の算出時に、将来 **最低限**次を **対応付けられる**ようにする。

- **Vehicle 名**
- **physical_route_key**
- **route_audit_identity**
- **reference replay 最短旅行時間**

**今回確定するのは、Vehicle ごとの算出時に physical_route_key と route_audit_identity の両方を得られることだけ**である。

**全 Vehicle 名**を、物理識別値ごとの確認記録へ **無制限に重複保存するか**は、**実装前設計 4/4** で決める。**今回は決めない**。

##### 31.18.15.7 将来の確認出力

各 **physical_route_key** について、将来 **最低限**次を **表示できる**ようにする。

- **物理識別値**
- **対応する異なる Link 名列の数**
- **各 Link 名列**
- **最初に観測した順序**
- **同じ Link 名列の重複利用回数**
- **reference replay 結果を共有したこと**

**具体的な出力ファイル形式**は **今回決定しない**。

##### 31.18.15.8 不整合候補

次は **不整合**または **設計違反**として扱う **候補**とする。

- **実走行 Link 列**が **空**
- **Link 名**が **None**
- **physical_route_key** 作成に使った Link 列と、**route_audit_identity** 作成に使った Link 列の **長さが異なる**
- **両者が別の Link 列**から作成された
- **Link 順序**を失った
- **Link 名列**を **physical_route_key** へ **混入**した
- **Link 名列が異なるだけ**で **別の reference replay** を **無条件に実行**した

**どの不整合を即時停止にするか**は、**failure 診断設計**（**4/4** に含む）で **最終確定**する。**今回は確定しない**。

##### 31.18.15.9 未実装事項

次は **今回実装しない**。

- **production 用の共有辞書**
- **reference replay helper**
- **Vehicle 別 CW_z**
- **ACWT**
- **ACWWT**
- **CSV 出力**
- **永続保存**
- **別 process 間共有**
- **全 Vehicle 名の保持方法**
- **counter**
- **failure 時の最終例外設計**

##### 31.18.15.10 残りの実装前設計

**実装前設計 1/4 は本節で完了**した。**残りは 3 つ**である。

- **2/4** **DELTAN=1 前提**の **validation 方法**（**未着手**、**次の作業**）
- **3/4** **reference World** の **標準条件**（**未着手**）
- **4/4** **同一評価処理内**で結果を共有する仕組みの **所有者・存続範囲・保存内容・確認記録**（**未着手**）

**2/4 以降の設計・実装・検証には、本節では進まない。**

**最新参照（2026-11-04）:** **DELTAN=1 validation** の **設計**は **§31.18.16** で **確定**。**実装前設計 2/4 完了**。**残り 2 つ**。**次**は **3/4 reference World 標準条件**。**production 実装**は **未着手**。

#### 31.18.16 DELTAN=1前提のvalidation設計

**位置付け:** **実装前設計 2/4**。**production コードは実装しない**。**3/4 以降**の **reference World 全標準条件**、**共有辞書**、**helper 実装**には **進まない**。

**原典（`uxsim/uxsim.py` の `World.__init__`）:**

- **`W.DELTAN = deltan`** として **引数をそのまま保持**する
- **`W.DELTAT = W.REACTION_TIME * W.DELTAN`**
- 引数注釈は **`deltan: int = 5`** だが、**実行時に型や値 1 を検査しない**
- したがって **World 生成時点**では、**DELTAN が整数 1 であることは保証されない**

**原典（`_validate_order_control_deltan`）:**

- **`isinstance(deltan, int)`** かつ **`bool` ではない** かつ **`deltan == 1`** を要求する
- **`Node` 作成時**に **`order_control_type != "none"`** のときだけ呼ぶ
- **signalized UXsim** など **order-control を使わない World** では **呼ばれない**

##### 31.18.16.1 目的

**FCFS、BATCH、TVT-MP** は **個別 Vehicle object** を制御するため、**DELTAN=1** を前提とする。**評価対象 World** と **reference World** の両方を **DELTAN=1** に限定し、**1 以外の World** へ **ACWT・ACWWT 評価**を **適用しない**。

**DELTAN** を **物理識別値**へ追加して **可変一般化しない**。**評価処理全体の前提条件**として **固定**する。

**CASE 6E-2**（**§31.18.13.8**）では、**DELTAT を同じに保った単車両・非拘束条件**で **最短旅行時間は変わらなかった**。ただし **DELTAN** は **platoon size** であり、**capacity 判定**や **Vehicle 表現**へ **影響し得る**。**一般化してよいとは確認していない**。

##### 31.18.16.2 評価処理入口での実World確認

**ACWT・ACWWT 評価処理の開始時**に、評価対象の **実 World** について **一度だけ**次を確認する。

```text
W.DELTAN == 1
```

**1 でなければ**、次へ **進まない**。

- **Vehicle 別経路抽出**
- **reference replay**
- **CW_z**
- **ACWT**
- **ACWWT**

**各 Vehicle、各経路、各 reference replay** で **同じ確認を繰り返さない**。

**理由:**

- **DELTAN** は評価処理中に変化しない **World 設定**
- **評価開始時**に保証できる **不変条件**
- **Vehicle ごとの繰り返し**は不要
- **後段の原因不明エラー**より、**入口で停止**する

##### 31.18.16.3 型と値の厳密確認

**World 生成**は型を **実行時保証しない**（**§31.18.16** 冒頭の原典）。したがって **評価処理側**で、値と型を **自分で確認**する。

**不適合**として扱う。

- **1 以外の整数**
- **0**
- **負数**
- **None**
- **文字列の `"1"`**
- **`1.0` など、整数設定として保証できない型**
- **`True`**（**`bool` は `int` の派生型**であり、**有効な DELTAN=1 として受け入れない**）

**推奨判定の趣旨**（**今回は実装しない**）:

```text
type(W.DELTAN) is int
and W.DELTAN == 1
```

**`isinstance` だけ**では **`True`** を **int** とみなす。**`type(...) is int`** は **`bool` を除外**する。これは既存 **`_validate_order_control_deltan`** が **`bool` を別拒否**する趣旨と揃う。

**不適合時の診断**へ、最低限次を含める。

- **World 名**
- **実際の `W.DELTAN`**
- **実際の型**
- **要求値 1**
- **ACWT・ACWWT の reference replay 評価**では **DELTAN=1** が必要な理由
- **DELTAN=1** で **World を再構築**する必要があること

##### 31.18.16.4 Reference Worldの確認

**実 World:**

- **評価処理の入口**で **一度**確認する
- **不適合**なら **評価全体を開始しない**

**Reference World:**

- **構築直後**、**replay 開始前**に **一度**確認する
- **DELTAN=1** であることを確認する
- **実 World の DELTAN を無条件にコピーしない**
- **標準条件**として **明示的に 1** を設定する
- **1 以外**なら、その **reference replay を実行しない**

**reference World の他の標準条件**（capacity、signal、DELTAT の作り方など）は **3/4** で扱う。**今回確定するのは DELTAN=1 の確認だけ**である。

##### 31.18.16.5 DELTAT一致確認との分離

**DELTAN=1** であっても、**実 World** と **reference World** の **DELTAT** が一致するとは限らない。**`DELTAT = REACTION_TIME × DELTAN`** であり、**REACTION_TIME** が違えば **DELTAT** も違う（**§31.18.13.6**、**CASE 6D**）。

**混同しない。**

- **両 World がそれぞれ DELTAN=1** であること
- **`reference_W.DELTAT == real_W.DELTAT`** であること

**DELTAT 一致**は、**reference World 構築後**に確認する **候補**とする。**一致確認の具体的な構築方法と標準条件**は **3/4** で確定する。

**2/4 の未完了事項:** **DELTAN=1 の確認だけでは十分ではない**。**DELTAT 一致確認**も **別途必要**である。

##### 31.18.16.6 不適合時の停止

**DELTAN 不適合**は、**警告だけで続行しない**。

**理由:**

- **評価方式間**の比較前提が崩れる
- **個別 Vehicle** を前提とする **FCFS、BATCH、TVT-MP** と整合しない
- **reference replay 結果**の意味が変わる可能性がある
- **誤った ACWT・ACWWT** を生成するより、**評価開始前に停止**する

将来の production 実装では、説明を含む **`ValueError`** または **専用の明示的エラー**を **候補**とする。**最終的な例外型とメッセージ形式**は **4/4** の **failure 診断設計**で確定する。

##### 31.18.16.7 既存order-control validationとの関係

既存の **`_validate_order_control_deltan`** があっても、**ACWT・ACWWT 評価処理側の入口確認を省略しない**。

**理由:**

- **signalized UXsim** など、**order-control を使わない比較方式**も評価対象である
- **reference replay** は **order-control なし**で構築する
- **ACWT・ACWWT** は **制御方式に依存しない共通評価**である
- **既存 validation** が **呼ばれない World** があり得る

**同じ helper を再利用するか、評価専用 helper を分けるか**は、**production 実装場所**の設計時に決める。**今回、production helper は作成しない**。

##### 31.18.16.8 将来の処理順序

将来の評価処理の **順序候補:**

1. 評価対象 World が **全車完走済み**であることを確認
2. **評価対象 Vehicle 集合**を確定
3. **実 World** の **DELTAN=1** を確認
4. 実 World の必要な **時間設定**を取得
5. 各 Vehicle の **実走行経路**を抽出
6. **reference World** を構築
7. **reference World** の **DELTAN=1** を確認
8. 実 World と reference World の **DELTAT 一致**を確認
9. **reference replay** を実行
10. **CW_z、ACWT、ACWWT** を算出

**全車完走確認**や **Vehicle 集合確定**との **最終順序**は **4/4** で再確認する。

**今回確定する核心:**

- **replay 開始前**に **両 World** の **DELTAN=1** を保証する
- **不適合なら停止**する

##### 31.18.16.9 将来の確認記録

将来の確認記録として、最低限次を残す **候補**とする。

- **real_world_deltan**
- **reference_world_deltan**
- **deltan_validation_passed**
- **validation 実施回数**
- **不適合時**の **World 名**と **実値**

**保存場所、出力形式、counter の詳細**は **4/4** で確定する。**通常成功時**に **Vehicle ごとの重複記録**は **行わない**。

##### 31.18.16.10 未実装事項

次は **今回実装しない**。

- **production validation helper**
- **reference World 構築**
- **DELTAT 一致 helper**
- **tests**
- **research validation script**
- **counter**
- **CSV 出力**
- **failure 時の最終例外**
- **ACWT・ACWWT 算出**

##### 31.18.16.11 残りの実装前設計

**実装前設計 2/4 は本節で完了**した。**残りは 2 つ**である。

- **3/4** **reference World** の **標準条件**（**未着手**、**次の作業**）
- **4/4** **同一評価処理内**で結果を共有する仕組みの **所有者・存続範囲・保存内容・確認記録**（**未着手**）

**3/4 以降の設計・実装・検証 script 作成には、本節では進まない。**

**最新参照（2026-11-04）:** **reference World 標準条件**の **設計**は **§31.18.17** で **確定**。**実装前設計 3/4 完了**。**残り 1 つ**。**次**は **4/4**。**production 実装**は **未着手**。

#### 31.18.17 Reference World標準条件設計

**位置付け:** **実装前設計 3/4**。**production コードは実装しない**。**4/4** の共有の仕組み、**helper 実装**、**検証 script 作成**には **進まない**。

**検証 script で合格済みの World 設定**（`research_scripts/validate_uxsim_single_vehicle_network_wide_waiting_time_basis.py` の `_make_world`）を、出力抑制と randomness の基準にする。

- **`random_seed=0`**
- **`hard_deterministic_mode=True`**（UXsim 既定は **False**。物理 key へは **含めない**）
- **`print_mode=0`**、**`save_mode=0`**、**`show_mode=0`**、**`show_progress=0`**
- **`vehicle_logging_timestep_interval`** は **渡していない**。UXsim 既定は **1**（**`-1` は logging 無効**）。**`traveled_route()`** を失わないため **1 を維持**する
- 経路固定は **`Vehicle.enforce_route()`**。出発は **timestep 0**、**`departure_time_is_time_step=1`**
- **`NON_BINDING_CAPACITY = 1000000.0`**

**UXsim `Link` 既定:** **`jam_density=0.2`**、**`number_of_lanes=1`**、**`merge_priority=1`**、**`signal_group=[0]`**。**Node** の **`signal=[0]`** は無信号。

##### 31.18.17.1 目的

**reference World** は、実 World の **交通状態**や **制御**を再現する World ではない。

目的は次の **1 点**だけである。

- **実走行 Link 物理条件列**を、**余計な待ちなし**で UXsim 上に再現し、その経路の **UXsim 最短旅行時間**（**`Vehicle.travel_time`**）を取得する

**再現しないもの:**

- 実 World の **他 Vehicle**、**congestion**、**queue**、**spillback**
- **signal 待ち**、**FCFS**、**BATCH**、**TVT-MP**、**priority 待ち**
- **Node flow capacity 待ち**、**Link capacity 待ち**
- **user_function** による動的変更
- **route choice** による別経路選択

**正式 T_{\min,z}** は、この replay の **`travel_time`** である。**Σ(length/u)** でも **1+Σ(length/u)** でも求めない（**§31.18.12**）。

##### 31.18.17.2 World時間条件

**明示する。**

- **DELTAN = 1**
- **REACTION_TIME = real_W.DELTAT**
- したがって **reference_W.DELTAT = real_W.DELTAT**

**理由:** UXsim では **`DELTAT = REACTION_TIME × DELTAN`**（**§31.18.16**）。**DELTAN を 1 に固定**し、**REACTION_TIME** へ **実 World の DELTAT** を置けば、同じ **DELTAT** を作れる。**実 World の REACTION_TIME をそのままコピーしない**。

**構築直後**に、次を **別々に**確認する。

- **`type(reference_W.DELTAN) is int`**
- **`reference_W.DELTAN == 1`**
- **`reference_W.DELTAT == real_W.DELTAT`**

**DELTAT** は **float** なので、**厳密一致**を基本候補とする。両方とも **同じ実 World の値**から作るため、通常は **同じ float** になる。**最終的な比較方法と failure message** は **4/4** で確定する。

##### 31.18.17.3 Node標準条件

実走行 Link 数を **n** とすると、**n+1 個**の Node を **直列**に作る。

- **起点 Node 1 個**
- **Link 境界 Node n-1 個**
- **終点 Node 1 個**
- **分岐なし**、**合流なし**
- **signal なし**（**`signal=[0]`**）
- **flow_capacity なし**
- **`order_control_type="none"`**、**`order_control_eligible=False`**
- **user_function なし**

**Node 名**は reference World 内部の一意な連番を候補とする。例: **`reference_node_0`** … **`reference_node_n`**。

**実 World の Node 名や Node 制御属性はコピーしない。** **T_{\min,z}** に必要なのは **実走行 Link の物理条件列**である。実 World の Node 制御は **待ち要因**なので持ち込まない。直列化で **route choice の曖昧さ**を除く。

##### 31.18.17.4 Link標準条件

各実走行 Link について、**同じ順序**で reference Link を **1 本ずつ**作る。

**実 World から引き継ぐ物理値:**

- **`length = float(real_link.length)`**
- **`free_flow_speed = float(real_link.u)`**

**speed** は **`real_link.free_flow_speed` ではなく `real_link.u`** から取る（**§31.18.14.9**）。**float を round しない**。**Link 順序を変えない**。

**reference World 側で標準化する値:**

- **`number_of_lanes = 1`**
- **`jam_density = 0.2`**（UXsim 既定の正の標準値）
- **`jam_density_per_lane = None`**
- **`merge_priority = 1`**
- **`signal_group`** は無信号と整合する既定 **`[0]`**
- **`capacity_in = 1000000.0`**、**`capacity_out = 1000000.0`**（**`NON_BINDING_CAPACITY`**）
- **`user_function = None`**
- **attribute**、**user_attribute** は設定しない

**非拘束 capacity** は Vehicle 1 台の流入・流出を制約しない。**infinity は使わない**。**実 World の capacity_in / out はコピーしない**。

**jam_density と車線数をコピーしない理由:** **CASE 6A** では、単車両・leader なし・capacity 非拘束で **jam_density** は **T_{\min,z}** を変えなかった。**CASE 6B** では同条件で **number_of_lanes** も変えなかった（**§31.18.13**）。単純で安定した標準値へ固定する。

検証 script の現行 reference builder は、感度確認のため **jam_density** と **number_of_lanes** を経路から写す場合がある。**正式な標準条件**は、それらを写さず **上記の固定値**とする。

##### 31.18.17.5 Link名とaudit identity

**Reference Link 名**は、内部で一意な連番を候補とする。例: **`reference_link_0`** … **`reference_link_{n-1}`**。

**実 World の Link 名を reference Link 名としてコピーする必要はない。** 実 World の Link 名列は、確定済みの **`route_audit_identity`** として **別保持**する（**§31.18.15**）。

**CASE 6C** と **CASE 7B** で、Link 名は物理的 **T_{\min,z}** を変えなかった。内部名と監査用の実 World 名を分離し、同名の反復や自動 rename の曖昧さを避ける。

##### 31.18.17.6 Vehicle標準条件

**Vehicle は 1 台だけ**作る。

- **departure timestep = 0**
- **`mode = "single_trip"`**
- 起点は **`reference_node_0`**、終点は **`reference_node_n`**
- **route** を reference Link 列へ **明示的に固定**
- **user_function なし**、**他 Vehicle なし**
- **taxi mode なし**、**trip-end の特殊処理なし**
- **order-control 参加属性**を持ち込まない
- **true VOT**、**申告 VOT**、**Buyer**、**Seller**、**Nonparticipating** 等の評価属性を持ち込まない

必要なのは **同一物理経路の最短旅行時間**だけである。取引属性や制御方式は **T_{\min,z}** へ不要である。route choice の結果へ依存せず、実走行 Link 順序を直接再現する。

##### 31.18.17.7 Route固定

Reference Vehicle は、構築した reference Link 列を **順番どおり**通るよう **明示的に固定**する。

- **分岐のない直列 network** でも route を **明示的に固定**する
- **自動 route choice** の結果へ **依存しない**
- Link 順序が実 World の **actual_route_links** と **完全に対応**する
- 固定後に、**route Link 数**と **reference Link 数**が一致することを確認する **候補**とする

公開 API の基本候補は、検証 script で使用済みの **`enforce_route()`** である。**production helper の具体実装は今回行わない。**

##### 31.18.17.8 実行時間上限

Reference Vehicle が完走できる **十分な実行時間**を設定する。

**Σ(length/u)** は正式 **T_{\min,z}** には使わない。**実行時間上限の見積り**には使ってよい。

**保守的候補の趣旨:**

```text
reference_tmax
=
analytical_free_flow_time
+
(n + 2) * real_W.DELTAT
+
fixed_margin_seconds
```

- **analytical_free_flow_time = Σ(length / u)**
- **n** は Link 数
- **fixed_margin_seconds** の候補は **60 秒**

この上限は **T_{\min,z} の算定式ではない**。完走のための実行可能時間を確保するだけである。上限までに完走しなければ、値を推測して続行しない。**未完走は明示的な失敗**とする。同じ処理内で **無制限に延長しない**。

検証 script の小さい CASE は固定 **tmax=600 秒**で完走している。**正式な標準**は上の保守的上限とする。**最終的な式と余裕値**は、実装時の小規模検証で確認する。**未完走なら停止**する方針は、今回確定する。

##### 31.18.17.9 実行後の合格条件

replay 完了後に、最低限次を確認する **候補**とする。

- Reference Vehicle の **state** が **end**
- **arrival_time** が有効
- **travel_time** が **0 以上**
- **`traveled_route()`** の Link 数が期待数と一致
- reference route の **length 列**と **u 列**が **physical_route_key** と一致
- **reference_W.DELTAN == 1**
- **reference_W.DELTAT == real_W.DELTAT**
- **他 Vehicle が存在しない**
- **signal**、**order-control**、**Node flow_capacity**、**user_function** が存在しない
- **capacity 待ち**が発生していない
- **route 固定どおり**完走した

どこまでを毎回確認し、どこまでを構築時保証へ委ねるかは **4/4** で最終整理する。

**基本方針:** 構築時に保証した不変条件を、Vehicle の各 timestep で繰り返し確認しない。**replay 完了後**に、重大な結果整合性だけを確認する。

##### 31.18.17.10 空経路と不正Link値

**actual_route_links** が空なら、reference World を **構築しない**。物理識別値を作れず、経路を定義できず、**T_{\min,z}** を算出できない。**空経路を 0 秒として扱わない。** 不整合として停止する候補とする。即時停止の最終例外形式は **4/4** で確定する。

構築前に、各 Link について次を確認する **候補**とする。

- **length** が有限の数値かつ **length > 0**
- **u** が有限の数値かつ **u > 0**
- Link object が **None** でない

**NaN**、**infinity**、**0**、**負数**は受け入れない。不正値のまま World を作ると、未完走や曖昧な結果を招く。型と値の最終 helper、例外型、message は **4/4** で確定する。

##### 31.18.17.11 Randomness

次により、経路・交通上の不確実性を除く。

- **Vehicle 1 台**
- **分岐なし**、**合流なし**
- **route 固定**
- **signal なし**、**order-control なし**、**user_function なし**

この条件では、**random seed が T_{\min,z} へ影響しない**構造とする。World へ seed を指定する場合は、検証 script と同じ **固定値 0** を候補とする。

**`hard_deterministic_mode`:** route 固定、単車両、分岐・合流なしなら、物理結果の追加条件としては不要である。**実 World からコピーしない。** 物理結果へ不要な設定を **physical_route_key** へ追加しない。

**推奨:** 検証 script で合格済みの設定を基準にする。**`random_seed=0`**。**`hard_deterministic_mode=True`**。どちらも **physical_route_key へ含めない**。

##### 31.18.17.12 Loggingと出力抑制

reference World は内部計算用であり、通常の研究 output を生成しない。

- **print_mode**、**save_mode**、**show_mode**、**show_progress** を抑制する（検証 script と同じ **0**）
- **画像を作らない**、**CSV を書かない**、**output directory を作らない**
- console へ通常進行を大量表示しない

**`Vehicle.travel_time`** と **`traveled_route()`** を取得できる最低限の記録は維持する。

**`vehicle_logging_timestep_interval`** は **1** とする。UXsim 既定であり、検証 script はこれを上書きしていない。**`-1` で logging を無効化しない。**

##### 31.18.17.13 実Worldから持ち込まない属性

次を実 World から **コピーしない**。

- **signal** 設定、**signal phase**
- **Node flow_capacity**
- **order_control_type**、**order_control_eligible**、**batch_size**、**transaction_case**、**TVT-MP 設定**
- **Link capacity_in / out**、**merge_priority**、**signal_group**
- **jam_density**、**jam_density_per_lane**、**number_of_lanes**
- **route_choice_penalty**、**user_function**
- Vehicle の **VOT**、**申告値**、**participating 状態**、**Buyer / Seller 等の role**
- **actual departure time**
- **他 Vehicle**、実 World の **混雑**、**queue**、**Link 上位置**

**物理的に引き継ぐのは次だけ**とする。

- **Link 順序**
- 各 Link の **length**
- 各 Link の **u**
- **real_W.DELTAT**

**Link 名列**は物理条件ではなく、**audit identity** として別保持する。

##### 31.18.17.14 未実装事項

次は **今回実装しない**。

- **production reference World builder**
- **replay helper**
- **validation helper**
- **tests**
- **research validation script**
- **結果共有の仕組み**
- **counter**
- **failure 時の最終例外**
- **CSV**
- **Vehicle 別 CW_z**
- **ACWT**
- **ACWWT**

##### 31.18.17.15 残りの実装前設計

**実装前設計 3/4 は本節で完了**した。**残りは 1 つ**である。

- **4/4** **同一評価処理内**で結果を共有する仕組みの **所有者・存続範囲・保存内容・確認記録**（**未着手**、**次の作業**）

**4/4 の設計・実装・検証 script 作成には、本節では進まない。**

**最新参照（2026-11-04）:** **reference replay 結果共有**の **設計**は **§31.18.18** で **確定**。**実装前設計 4/4 完了**。**4 つすべて完了**。**production 実装**は **未着手**。**次**は **4 設計の独立確認**、**commit・push**、**実装場所候補の読取り専用調査**。

#### 31.18.18 同一評価処理内のreference replay結果共有設計

**位置付け:** **実装前設計 4/4**。**production class、helper、tests、検証 script は作らない。**

**原典:** `Vehicle.end_trip()` は **state を end** にし、**`travel_time = (arrival_time - departure_time) × DELTAT`** とする。実走行 Link 列の正本は **`traveled_route()`** である。正式 **T_{\min,z}** は、この **travel_time** を reference replay で取った値である（**§31.18.12**、**§31.18.14**、**§31.18.17**）。

##### 31.18.18.1 目的

同じ物理的走行条件の複数 Vehicle について、**reference replay を Vehicle ごとに繰り返さない**。結果を **別の評価実行へ持ち越さない**。どの経路が同じ結果を使ったかを確認でき、共有回数と新規計算回数を残す。不整合時は、誤った **ACWT・ACWWT** を出さず **停止**する。

##### 31.18.18.2 所有者と存続範囲

共有結果は、**ACWT・ACWWT を 1 回算出する評価処理**が所有する。

- 評価処理の入口で、**局所的な評価 context** を **1 個**作る
- その context に、共有結果と確認記録を置く
- context は **その評価処理の中だけ**で受け渡す
- **module-level global cache** は使わない
- **World の恒久属性**にしない

**有効範囲**は、その評価処理の **開始から終了まで**である。終了後は memory 上の共有結果を破棄する。次の評価は **空から**始める。別 process、file、serialize、pickle、CSV 再読込へは持ち越さない。同じ実 World を再評価する場合も、**新しい評価処理**として作り直す。

**理由:** World や Link 属性が変わった可能性を無視しない。古い結果の混入を防ぎ、再現性と監査を優先する。初期実装を単純にする。

**class 名と配置**は production 実装時に決める。**今回 class は作らない。**

##### 31.18.18.3 物理識別値

共有判断には **§31.18.14** の物理識別値を使う。

```python
physical_route_key = (
    float(real_W.DELTAT),
    tuple(
        (
            float(link.length),
            float(link.u),
        )
        for link in actual_route_links
    ),
)
```

**Link 順序を維持**する。**float を丸めない**。**Link 名を含めない**。**DELTAT を含める**。**set** も **文字列 key** も使わない。実走行 Link 列から作る。

**DELTAN** は key へ追加しない。評価処理入口で **DELTAN=1** を前提として保証する（**§31.18.16**）。

##### 31.18.18.4 保存するreference結果

1 つの **physical_route_key** について、最低限次を保存する候補とする。

- **uxsim_reference_minimum_trip_time_s**
- **analytical_route_free_flow_time_s**（診断用）
- **reference_route_link_count**
- **reference_world_deltat**
- **reference_world_deltan**
- **reference_vehicle_state**
- **reference_vehicle_arrival_time**
- **reference_vehicle_travel_time**
- **reference_validation_passed**

**正式な T_{\min,z}** として使うのは **uxsim_reference_minimum_trip_time_s** だけである。解析自由流時間は診断用であり、正式値にしない。

**Reference World、Vehicle、Node、Link の object** は、評価処理全体の共有値として **保持し続けない**。完了後に数値と確認情報を取り出し、World object は破棄できる状態にする。大量の終了済み simulation object を残さない。

##### 31.18.18.5 Audit identityの保存

1 つの物理識別値に、複数の **route_audit_identity** を保持する（**§31.18.15**）。

```python
audit_identities_by_physical_key = {
    physical_route_key: [
        route_audit_identity_1,
        route_audit_identity_2,
    ]
}
```

**最初の観測順**を維持する。**完全一致**する Link 名列は重複登録しない。異なる列はすべて残す。**set だけを正本にしない**。Link 名が違うだけでは replay をやり直さない。

重複確認を速くする必要が出た場合は、表示順の **list** と所属確認用の **set** を併用する候補とする。初期実装は可読性を優先し、実測で必要になるまで最適化しない。

##### 31.18.18.6 Vehicle別評価record

Vehicle ごとの最終 record には、最低限次を対応付ける候補とする。

- **vehicle_name**
- **physical_route_key**
- **route_audit_identity**
- **actual_travel_time_s**
- **uxsim_reference_minimum_trip_time_s**
- **cumulative_waiting_time_s**
- **true_vot**
- **weighted_cumulative_waiting_time**
- **participation 区分**
- 必要なら **比較方式名**

```text
cumulative_waiting_time_s
=
actual_travel_time_s
-
uxsim_reference_minimum_trip_time_s

weighted_cumulative_waiting_time
=
true_vot
×
cumulative_waiting_time_s
```

**true VOT** の単位と時間単位は一致させる。単位変換の最終は **ACWWT 実装時**に確認する。**Buyer・Seller** の取引 role 評価とは分離する。participation 区分は、方式間で同じ固定 Vehicle 集合を比較するために使う。

物理識別値ごとの summary へ、**全 Vehicle 名を無制限に重複保存しない**。Vehicle 名は Vehicle 別 record に置き、summary は **件数**を基本とする。

##### 31.18.18.7 軽量counter

評価処理ごとに、最低限次を記録する候補とする。

- **evaluated_vehicle_count**
- **unique_physical_route_count**
- **reference_replay_run_count**
- **reference_reuse_count**
- **unique_audit_identity_count**
- **duplicate_audit_identity_observation_count**
- **validation_failure_count**
- **incomplete_vehicle_count**
- **negative_cumulative_waiting_time_count**
- **near_zero_negative_cumulative_waiting_time_count**

期待する関係は、**reference_replay_run_count == unique_physical_route_count** である。評価対象だけを数えるとき、**evaluated_vehicle_count == reference_replay_run_count + reference_reuse_count** とする。対象外や失敗を除く場合は、その内訳を別に残す。

counter は確認用であり、物理結果を変えない。Vehicle ごとの大量 console 出力はしない。

##### 31.18.18.8 共有処理順序

1. Vehicle の実走行 Link 列を取得する
2. **physical_route_key** を作る
3. **route_audit_identity** を作る
4. audit identity を対応表へ登録する
5. 物理識別値が未登録かを見る
6. 未登録なら reference replay を **1 回**実行する
7. **合格結果だけ**を共有結果へ保存する
8. **reference_replay_run_count** を増やす
9. 登録済みなら保存済み結果を使う
10. **reference_reuse_count** を増やす
11. 実 travel_time と **T_{\min,z}** から **CW_z** を算出する
12. Vehicle 別 record を作る

replay が失敗した場合、失敗結果を成功として登録しない。不完全な値を共有しない。曖昧なまま継続しない。**評価全体を停止**する候補とする。

##### 31.18.18.9 評価対象Vehicle集合

基本対象は、評価対象 World で **完走**した Vehicle である。**state が end**、**travel_time が有効**、**traveled_route() が空でない**。

未完走は通常平均へ混ぜない。黙って除外せず、**incomplete_vehicle_count** と、Vehicle 名・状態を診断へ残す候補とする。

**本研究の正式評価**は **全車完走**を原則とする。未完走があるとき、正式な **ACWT・ACWWT** を確定値として出さない。長期 trial を交通解消・全車完走まで実行する方針と揃える。

##### 31.18.18.10 負のCW_z

同一物理条件の reference replay には余計な待ちがないため、通常は **CW_z >= 0** を期待する。float や境界差によるごく小さい負値は無視しない。

**負値を無条件に 0 へ丸めない。** 小さい負値と実質的な不整合を区別する。許容値を根拠なく決めない。実装時の小規模検証で観測してから許容範囲を決める。許容内でも元値を監査用に残す候補とする。明確な負値は、reference 条件または経路対応の不整合として停止する。

今回確定するのは、**無断で 0 にしない**ことと、**negative_cumulative_waiting_time_count** を記録することである。最終許容値は小規模実装検証後に決める。

##### 31.18.18.11 Validation実施範囲

**毎回確認する。**

- 入口の **real_W.DELTAN** が厳密な int の 1
- 評価対象 Vehicle の完走
- 実走行 Link 列が空でない
- length と u が有限かつ正
- 新規 reference World の **DELTAN=1**
- 実 World と reference World の **DELTAT 一致**
- reference Vehicle の完走
- reference route の Link 数、length 列、u 列の一致
- reference travel_time が有効

**構築時に一度保証し、各 timestep では繰り返さない。**

- Node が直列
- signal なし、order-control なし、Node flow capacity なし、user_function なし
- Vehicle 1 台
- capacity_in / out が非拘束
- route 固定

保存済み結果を再利用するとき、reference World を再確認しない。保存値の **validation_passed が True** であることだけを確認する候補とする。

##### 31.18.18.12 停止対象

次は警告だけで続行せず、評価を停止する候補とする。

- **real_W.DELTAN** または **reference_W.DELTAN** が厳密な int の 1 ではない
- **DELTAT** 不一致
- actual route が空
- length または u が NaN、infinity、0、負数
- reference Vehicle が未完走
- reference route 不一致
- reference travel_time が無効
- 物理識別値と audit identity を別 Link 列から作成した
- 保存済み value が未検証
- 同じ物理識別値へ異なる reference 最短時間を登録しようとした
- 明確な負の **CW_z**
- 未完走がある状態で正式結果を確定しようとした

初期実装の例外は、原因を明示した **ValueError** または **RuntimeError** を候補とする。入力・前提の不適合は **ValueError**、replay 後の重大不整合は **RuntimeError** とする。専用例外 class は、必要性が明確になるまで作らない。

##### 31.18.18.13 Failure診断

停止時の message には、原因に関係する範囲で次を含める。

- evaluation stage、World 名、Vehicle 名
- physical_route_key、route_audit_identity
- Link index、Link 名、length、u
- 両 World の DELTAT と DELTAN
- actual travel_time、reference travel_time、CW_z
- 期待値または満たすべき条件

無関係な項目をすべての失敗へ大量表示しない。

##### 31.18.18.14 成功時の確認記録

通常成功時は、Vehicle ごとの大量 console 出力をしない。評価終了時の summary で、最低限次を確認できるようにする。

- evaluated_vehicle_count
- unique_physical_route_count
- reference_replay_run_count
- reference_reuse_count
- unique_audit_identity_count
- duplicate_audit_identity_observation_count
- incomplete_vehicle_count
- validation_failure_count
- negative_cumulative_waiting_time_count
- **ACWT**、**ACWWT**
- Nonparticipating 固定集合の Vehicle 数、その **ACWT** と **ACWWT**

CSV 列やファイル名は、実装時に既存 output 構造を調査して決める。**今回ファイル形式は確定しない。**

##### 31.18.18.15 保存期間

共有結果、audit identity、counter は、**評価処理の終了まで**保持する。終了後は、外部参照が残らない限り破棄する。World へ恒久保存せず、次回評価へ持ち越さない。

Vehicle 別の最終 record や summary を研究 output へ保存するかは、**ACWT・ACWWT 出力設計**で決める。今回確定するのは、**共有用の途中結果を永続保存しない**ことだけである。

##### 31.18.18.16 直列実装

初期実装は、1 つの評価処理を **直列**で行う。同時更新、lock、multiprocessing 共有、process-global 状態は扱わない。正しさと監査を先にする。並列化は、正しい直列実装と、小規模および 3,000 台評価の後の高速化課題とする。

##### 31.18.18.17 実装場所候補

制御方式に依存しない評価機能として、**TVT-MP 固有の取引処理の内部へ埋め込まない**。

候補は、新しい評価専用 module、analyzer 側の明示的な評価 helper、research 評価専用 module である。

求める条件は、FCFS、BATCH、TVT-MP、signalized UXsim への共通適用、order-control Visit へ依存しないこと、simulation 本体へ不要な状態を足さないこと、通常実行と評価処理の分離、初学者が追える構造である。

最終配置は、production 既存構造の **読取り専用調査**の後に決める。**今回ファイルは作らない。**

##### 31.18.18.18 4つの実装前設計の統合

実装時は、次を **1 つの評価処理**として統合する。分離したまま実装漏れを起こさない。

- **1/4:** 物理識別値と audit identity を分離し、同じ物理条件へ複数 Link 名列を対応させる
- **2/4:** 両 World の **DELTAN=1** を保証し、不適合なら停止する
- **3/4:** reference World を標準条件で構築し、引き継ぐ物理量は Link 順序、length、u、DELTAT だけにする
- **4/4:** 同一評価処理内で共有し、新規物理条件だけ replay し、既存条件は保存結果を使う。audit identity、counter、failure 診断を保持する

##### 31.18.18.19 実装前設計完了後の順序

**実装前設計 4/4 は本節で完了**した。**1/4 から 4/4 まですべて完了**した。**直ちに production 実装へ進まない。**

1. 4 つの設計記録を独立確認する
2. メモ 2 本を **commit・push** する
3. production 内の実装場所候補を **読取り専用**で調査する
4. reference replay helper と評価 context の具体設計
5. 変更影響範囲を報告する
6. 小規模な別 trial または検証 script で共有動作を検証する
7. その後に production 実装判断
8. Vehicle 別 **CW_z**
9. **ACWT**
10. **ACWWT**
11. Nonparticipating 固定 600 台
12. 4 方式共通検証
13. manual 一致
14. 3,000 台 output
15. 高速化

**次の段階**は、**4 設計の独立確認**、**commit・push**、**実装場所候補の読取り専用調査**である。

**最新参照（2026-11-04）:** **4 方式共通評価**の **実装場所**、**変更範囲**、**小規模検証方法**の **読取り専用調査**は **§31.18.19** で **完了**。**signalized UXsim、FCFS、BATCH、TVT-MP** へ **共通適用**する。**いずれか 1 方式の専用処理へ配置しない。** **独立した方式共通評価 module** が **有力**。**既存 validation script** を **拡張**する。**production 実装**は **未着手**。**次**は **具体的な部品設計**。

#### 31.18.19 4方式共通評価の実装場所・変更範囲・小規模検証方法の読取り専用調査

**位置付け:** **調査 1/3〜3/3 すべて完了**。**production ファイルは作成しない。** 本評価は **TVT-MP 専用ではない**。

##### 31.18.19.1 調査目的と4方式共通性

**対象方式:**

- **signalized UXsim**
- **FCFS**
- **BATCH**
- **TVT-MP**

**目的:** 4 方式を **同じ network-wide 累積 waiting time 定義**で比較する。方式ごとに異なる delay 定義を使わない。方式固有の制御記録に依存しない。同じ Vehicle 集合について公平に比較する。**Nonparticipating 固定集合**にも同じ定義を使う。

TVT-MP の評価研究で必要になった機能であるが、**TVT-MP だけへ適用する機能ではない。**

**禁止:**

- TVT-MP 専用評価として位置付ける
- TVT-MP の取引処理、FCFS 専用処理、BATCH 専用処理、signalized UXsim 専用処理へ埋め込む
- 方式ごとに別の ACWT・ACWWT 算定処理を持つ
- **order-control Visit** の存在を前提とする
- Buyer、Seller、Nonparticipating 等の **TVT-MP 固有 role** を、全 Vehicle 共通評価の **必須入力**にする

**共通評価の入口**は、4 方式の **完走済み World** を **同じ形**で受け取れるものとする。方式固有情報は、共通の **CW_z、ACWT、ACWWT** を算出した **後**に、必要な部分集合や比較区分へ付加する。

##### 31.18.19.2 Analyzerと既存評価の確認

**原典確認済み（`uxsim/analyzer.py`）:**

- UXsim の既存結果分析は **`Analyzer`** に集約されている
- **`Analyzer`** は **World への参照**を保持する
- **`Analyzer.__init__`** は **`out{W.name}` directory** を作成する
- **`basic_analysis()`** は既存の **OD 単位 free travel time** を用いて delay を算出する
- **`vehicle_trip_to_pandas()`** は Vehicle 名、起終点、出発時刻、最終状態、**travel_time**、平均速度、走行距離を出力する
- **`vehicle_groups_to_pandas()`** も既存 **OD free travel time** を用いる

**今回確定した同一実走行経路 reference replay による T_{\min,z}** は、既存 Analyzer の delay 計算とは **異なる**。**既存 Analyzer の delay 値を ACWT・ACWWT の正式値として流用しない。**

##### 31.18.19.3 World・Analyzer接続の確認

- 通常の World では **finalize 時**に **`Analyzer(W)`** が作成される
- **`create_analyzer=False`** を使えば、内部仮想 World には Analyzer を作らないことができる
- **reference World** は内部計算用であり、**Analyzer を必要としない**
- reference World で Analyzer を作ることにより、**不要な output directory を作成すべきではない**
- reference World は **4 方式の共通評価の内部**で使う補助 World であり、**いずれか 1 方式の Analyzer ではない**

**`uxsim.py`:**

- **simulation 本体**である
- order-control 関連の production module を一部 import する
- 今回の ACWT・ACWWT 評価は **simulation 進行処理ではなく、完走後の方式共通評価**である
- **simulation 本体へ直接埋め込む必要はない**
- 4 方式のどの World も、**simulation 終了後**に **同じ評価処理**へ渡す構造が望ましい
- **simulation 進行中の方式固有制御**と、**完走後の方式共通評価**を **分離**する

**package 公開（`uxsim/__init__.py`）:**

- **`uxsim.py`、`utils.py`、`analyzer.py`、`scenario_reader_writer.py`** を公開している
- 新しい評価機能を **`from uxsim import *`** で直ちに公開する必要があるかは **未確定**
- 初期の小規模検証前に公開窓口を変更する必要はない
- 4 方式の共通利用に適した公開方法は、小規模検証と正式 test 成立後に判断する

**tests:**

- 一般 UXsim の tests は **`from uxsim import *`** または **`import uxsim`** を用いる
- Analyzer の **`basic_analysis()`** 等を既存 World から呼ぶ形が多い
- order-control、TVT-MP、BATCH、FCFS 名を含む専用 test file は、今回の検索範囲では **存在しなかった**
- 今回の研究機能は、まず **`research_scripts` の独立検証**で確認してきた
- 将来の正式 test は、特定方式名ではなく **方式共通評価**であることが分かる名前にする

**validation script:**

- **`research_scripts`** 内の **`validate_*.py`** は、現時点では **`validate_uxsim_single_vehicle_network_wide_waiting_time_basis.py`** だけである
- この script には **CASE 1〜7** までの reference replay 基礎検証が集約されている
- 既存 CASE を保護したまま、共有動作の小規模検証を追加するのが自然である
- 検証対象は TVT-MP だけではなく、**4 方式へ共通する reference replay 評価基盤**である

##### 31.18.19.4 既存研究moduleと方式共通性

**`uxsim` 直下**には order-control および TVT-MP 専用 module が多数ある。これらは特定制御方式の処理を担う。

今回の ACWT・ACWWT は **4 方式へ共通適用**する。いずれか 1 方式の専用 module へ入れると、方式共通性を失う。

**依存しないもの:**

- TVT-MP の取引 Visit、Buyer、Seller、payment、compensation、Candidate
- FCFS の順位処理
- BATCH のバッチ形成や **t_trigger**
- signalized UXsim の signal phase や信号制御記録

**共通入力:** 完走済み World、**`Vehicle.travel_time`**、**`Vehicle.traveled_route()`**、Link 物理条件、**true VOT** 等。

##### 31.18.19.5 採用する実装場所候補

**採用候補:** signalized UXsim、FCFS、BATCH、TVT-MP の **4 方式に共通する独立評価 module** を **`uxsim` 直下へ新設**する。

**ファイル名の有力候補:** **`uxsim/network_wide_waiting_time_evaluation.py`**

**名称の要件:**

- TVT-MP、order-control、FCFS、BATCH、signal の固有名を使わない
- ACWT・ACWWT と **network-wide waiting time 評価**であることが分かる
- reference replay だけに狭すぎず、Vehicle 別結果と集計結果も扱える
- 初学者が目的を理解しやすい
- **4 方式の共通評価**であることが分かる

**正式なファイル名**は、具体設計時に最終確定する。**今回ファイルは作らない。**

**独立 module を採用する理由:**

- 4 方式へ共通適用でき、同じ入口と同じ定義で評価できる
- simulation 本体から分離できる
- いずれか 1 方式の制御処理、order-control Visit、TVT-MP の取引 role へ依存しない
- Analyzer の既存 delay 定義と混同しない
- reference World の生成と実行を明示的に隔離できる
- output directory の自動作成を避けられる
- 小規模検証後に公開方法を決められる
- 方式ごとの重複実装を避けられる

##### 31.18.19.6 不採用とする配置

**`uxsim/uxsim.py` へ直接実装しない。** simulation 本体を大きくし、完走後評価と進行処理を混在させる。方式共通の補助評価のために core へ状態を足す必要はない。4 方式の進行処理と評価後処理の境界が曖昧になる。

**`uxsim/analyzer.py` へ直接実装しない。** Analyzer 生成時に output directory を作る。既存 delay 定義と今回の reference replay 定義が異なる。reference World 自体に Analyzer を作らない方針と整合しない。Analyzer の責務を大きく増やし、既存 delay と ACWT・ACWWT を混同する危険がある。

**将来:** 独立 module の安定後に、Analyzer から呼び出す **薄い窓口**を追加する可能性は残す。**初期実装では行わない。**

**いずれか 1 方式の専用 module へ実装しない。** 対象は TVT-MP 専用、FCFS 専用、BATCH 専用、signalized UXsim 専用、order-control 共通処理のうち signalized UXsim へ適用できない場所である。ACWT・ACWWT は 4 方式の公平な共通比較指標であり、どの方式でも同じ **`Vehicle.travel_time`** と実走行経路から算出する。方式固有処理へ入れると、他方式で別実装が必要になり、定義差や計算差を生む。

**`research_scripts` だけへ正式実装しない。** 最終的には 4 方式へ共通適用する再利用可能な評価機能である。research script だけでは重複実装を招き、Vehicle 別 **CW_z**、**ACWT**、**ACWWT** の一貫性を保証しにくい。方式ごとの trial script へ個別実装すると公平比較を損なう。

**ただし:** production 実装前の **検証場所**として **`research_scripts` を使用する。**

##### 31.18.19.7 変更範囲候補

**初期の production 実装で変更する候補:**

1. 新規の **4 方式共通評価 module**
2. 新機能専用の **test file**
3. 必要な場合だけ **package 公開用の最小変更**
4. 詳細設計メモ
5. 進捗メモ

**初期段階では変更しない候補:**

- **`uxsim/uxsim.py`**、**`uxsim/analyzer.py`**
- signalized UXsim の信号制御、FCFS 制御、BATCH 制御、TVT-MP 制御・取引処理、order-control module
- 既存 research output writer、既存 trial script、既存評価値、既存 Analyzer の delay
- World の恒久属性

**公開用の `__init__.py` 変更は、小規模検証前には行わない。** 独立 module を直接 import して検証できる。安定後に 4 方式からの利用方法を確定してから公開窓口を判断する。**4 方式の各 trial へ同じ評価コードをコピーしない。**

##### 31.18.19.8 部品構成候補

新しい独立 module 内で、将来次の責務を分ける候補とする。**class、dataclass、function 名は次の具体設計で確定する。今回 production file は作成しない。**

**入力前提の確認:** 実 World の完走、**DELTAN=1**、Vehicle 状態、実走行経路、Link 値。4 方式共通で必要な入力だけを確認する。方式固有制御の存在を必須条件にしない。

**実走行経路の識別:** **physical_route_key**、**route_audit_identity**。4 方式で同じ作成方法を使う。

**reference World の構築:** 標準条件（**§31.18.17**）。直列 Node と Link、Vehicle 1 台、route 固定、実行時間上限。実 World の方式固有制御を持ち込まない。

**reference replay の実行と確認:** 完走、route 一致、DELTAT 一致、有効な travel_time。評価対象方式に関係なく同じ検査を行う。

**評価処理内の結果共有:** 新規物理条件だけ replay。合格結果だけ保存。audit identity、counter。4 方式間で同じ共有規則を使う。

**Vehicle 別評価 record の共通部分:** actual travel time、**T_{\min,z}**、**CW_z**、true VOT、重み付き値、participation 区分。

**方式固有情報:** 共通結果へ **後から付加**する。共通計算の成立条件にしない。signalized UXsim では取引 role がなくても評価可能。FCFS、BATCH でも TVT-MP 固有 field がなくても評価可能。TVT-MP では必要に応じて role 等を別列として追加可能。

**集計 summary:** **ACWT**、**ACWWT**、Nonparticipating 固定集合、replay 実行回数、再利用回数、failure count、方式名、評価対象 Vehicle 集合の識別情報。

##### 31.18.19.9 小規模検証方法

production 実装前に、既存の次の script を拡張する方針を **採用候補**とする。

**`research_scripts/validate_uxsim_single_vehicle_network_wide_waiting_time_basis.py`**

**理由:** CASE 1〜7 の原典検証が既にある。reference replay の定義、属性感度、識別値安全性が同じ場所にある。既存 CASE を回帰確認できる。新しい検証結果を同じ console-only 方針で確認できる。file 出力を発生させない。production 変更前に設計の欠陥を発見できる。検証内容は 4 方式共通の評価基盤であり、特定方式の trial に依存しない。

**新規の別 validation script を作る案は現時点で不採用**とする。基礎検証が分散し、CASE 1〜7 との関係が追いにくくなり、同じ helper や条件を重複定義しやすい。

**ただし:** script が過度に大きくなり、目的が追えなくなる場合には分割を再検討する。分割する場合も、**方式別ではなく機能別**に分ける。

##### 31.18.19.10 CASE 8系列候補

既存 CASE 1〜7 を変更せず、将来 **CASE 8 系列**として次を追加する候補とする。具体的な CASE 数と統合方法は具体設計段階で絞り込む。無意味に CASE を増やさない。**CASE 8K** が他 CASE へ統合できる場合は、独立 CASE にしなくてよい。

- **8A:** 同じ物理経路、同じ Link 名列の複数 Vehicle。replay は 1 回。2 台目以降は同じ結果を使う
- **8B:** 同じ物理経路、異なる Link 名列。replay は 1 回。audit identity は複数保持
- **8C:** 異なる Link 順序。replay は別々に実行
- **8D:** 異なる DELTAT。同じ評価処理内では混在させない。別 World または別評価として扱う
- **8E:** 1 台に起点待ち。同じ **T_{\min,z}** を使い、待ち時間だけ **CW_z** へ反映
- **8F:** DELTAN 不適合。replay 開始前に停止
- **8G:** 空経路、未完走、不正 Link 値のいずれか。正式結果を出さず停止
- **8H:** counters。評価 Vehicle 数、一意な物理経路数、replay 実行数、再利用数、audit identity 数の関係
- **8I:** 同一評価を 2 回実行。2 回目は空の共有状態から開始。前回結果を持ち越さない
- **8J:** Reference World object が評価終了後の共有結果へ保持されていないこと
- **8K:** 4 方式を模した完走済み World または等価な方式ラベル。方式固有の制御記録がなくても共通評価が成立する。同じ物理条件と旅行時間なら、方式名により計算式が変わらない。方式名は集計・監査用であり、**T_{\min,z}** 算定を変えない

##### 31.18.19.11 tests方針

検証 script で共有動作が合格するまで、**正式 tests は追加しない。**

検証合格後の候補:

- 新機能専用の test file を作る
- 既存の一般テストファイルへ散在させない
- test 名は方式共通評価であることを示す
- TVT-MP、FCFS、BATCH、signal の固有名を使わない
- 小さな World で短時間に完了する
- file 出力を行わない
- 既存 Analyzer を必要としない
- 4 方式へ同じ入口を使用できることを確認する

**test file 名の候補:** **`tests/test_network_wide_waiting_time_evaluation.py`**

正式名は production module 名と合わせて決定する。

##### 31.18.19.12 package公開方針

**初期の小規模検証:** 新 module を直接 import する。**`uxsim/__init__.py` を変更しない。**

**production 機能が安定した後:** 4 方式の共通評価として一般利用するなら **`uxsim/__init__.py`** から公開する可能性。Analyzer から薄い窓口を追加する可能性。research 用途だけなら明示的 import を維持する可能性。

**公開方法によって 4 方式のうち一部だけが利用可能になる構造にしない。** 共通 module を正本とし、方式別の薄い呼出し口を作る場合も計算本体を複製しない。

公開方法は、検証後の判断事項として残す。

##### 31.18.19.13 調査1/3〜3/3の結論

**1/3 実装場所:** 4 方式共通の独立評価 module が有力。Analyzer、simulation 本体、いずれか 1 方式の専用処理へ直接入れない。

**2/3 変更範囲:** 新 module を中心に小さくする。既存機能の変更を避ける。公開窓口は検証後に判断する。正式 test は共有動作検証後に追加する。方式別の重複実装を作らない。

**3/3 小規模検証:** 既存 validation script を拡張する。CASE 1〜7 を保護する。同一条件の共有、異条件の分離、audit identity、counter、失敗停止、評価間非持越しを確認する。signalized UXsim、FCFS、BATCH、TVT-MP で共通利用できることも確認する。

##### 31.18.19.14 次の段階

**調査 1/3〜3/3 は完了**した。**直ちに production 実装へ進まない。**

1. 今回の調査結果を独立確認する
2. メモ 2 本を **commit・push** する
3. 4 方式共通 module の class、record、summary、helper の具体設計
4. 変更影響範囲を確定する
5. 既存 validation script への **CASE 8** 追加設計
6. 小規模検証用実装
7. **py_compile**、static validation、CASE 1〜8 実行
8. 検証合格後に production 実装判断
9. 正式 tests
10. 公開方法
11. Vehicle 別 **CW_z**
12. **ACWT**
13. **ACWWT**
14. Nonparticipating 固定 600 台
15. signalized UXsim、FCFS、BATCH、TVT-MP の **4 方式共通検証**
16. manual 一致
17. 3,000 台 output
18. 高速化

**最新参照（2026-11-04）:** **4 方式共通評価**の **production 具体設計**は **§31.18.20** で **完了**。**production 実装開始まで残り 2 工程**。**次**は **2/3 CASE 8 小規模検証**。**production 未実装**。

**最新契約（2026-11-04）:** **`true_vot_per_second`**、**`evaluation_cohort`**、**timestep 差を正本とする CW_z**、**Analyzer なし reference 専用 runner**、**同一 Vehicle plan の 4 方式 paired 比較**は **§31.18.22**。**追加確認 4/4 完了**。**§31.18.22** は **production 実装前の最終統合契約**として **歴史的に有効**。**production 実装後の現行状態**は **§31.18.23** を **優先**する。

#### 31.18.20 4方式共通network-wide waiting time評価のproduction具体設計

**位置付け:** production 実装開始までの **固定工程 1/3**。**今回ファイルは作らない。** 新しい工程区分は追加しない。

**固定工程:**

- **1/3 具体設計:** 本節で完了
- **2/3 CASE 8 小規模検証:** 次
- **3/3** 検証結果の確認と production 実装可否判断
- **その後** production 実装開始

##### 31.18.20.1 目的と固定工程

本機能は **signalized UXsim、FCFS、BATCH、TVT-MP** の **4 方式共通**である。完走済み World を **同じ入口**で受け取り、**同じ式**と **同じ検査**で Vehicle 別 **CW_z**、**ACWT**、**ACWWT** を算出する。

**禁止:**

- 方式ごとに別の計算本体を作る
- TVT-MP の Visit、Buyer、Seller、Candidate を共通評価の必須入力にする
- FCFS 順位、BATCH 形成、signal phase を共通評価の必須入力にする
- 方式名によって **T_{\min,z}** や **CW_z** の計算方法を変える

方式固有情報は、共通結果の算出 **後**に比較区分として付加する。

##### 31.18.20.2 production moduleと公開入口

**正式候補:** **`uxsim/network_wide_waiting_time_evaluation.py`**

**理由:** 4 方式共通である。TVT-MP や order-control の固有名を含まない。Vehicle 別累積 waiting time と集計値を扱うことが分かる。reference replay だけでなく、入力検査、共有、Vehicle 別 record、summary も扱える。

**主要入口の候補名:** **`evaluate_network_wide_waiting_time`**

**入力候補:**

- **real_world**
- **method_name**
- **true_vot_by_vehicle_name**
- **participation_by_vehicle_name**
- optional **evaluated_vehicle_names**

**戻り値候補:** 評価全体の結果 object（**§31.18.20.3** の **NetworkWideWaitingTimeEvaluationResult**）

**要件:**

- 完走済み World を受け取る
- World を変更しない
- simulation を再実行しない
- 評価処理ごとに新しい局所 context を作る
- file を書かない
- console へ Vehicle ごとの大量表示をしない
- 4 方式で同じ入口を使う
- **method_name** は監査・集計用であり、計算式を変えない

初期実装では **`uxsim/__init__.py` から公開しない。** 新 module から明示的に import する。公開方法は小規模検証後に判断する。

##### 31.18.20.3 データ構造

初学者が追えるよう、責務ごとに分ける。高度な汎用 framework にはしない。

**PhysicalRouteKey** は、型 alias または明示的 tuple とする。

```text
(
    float(real_W.DELTAT),
    (
        (float(link.length), float(link.u)),
        ...
    ),
)
```

Link 順序を維持する。**round しない。** Link 名を含めない。**DELTAN を含めない。** 文字列化しない。

**RouteAuditIdentity** は **`tuple(str(link.name) for link in actual_route_links)`** である。実走行順と同名 Link の反復を維持する。physical key と分離する。

**ReferenceReplayResult** の保存候補:

- physical_route_key
- minimum_trip_time_s（正式 **T_{\min,z}**。単位は秒）
- analytical_free_flow_time_s（診断用。単位は秒。正式値ではない）
- reference_route_link_count
- reference_world_deltat（秒）
- reference_world_deltan
- reference_vehicle_arrival_time
- reference_vehicle_travel_time（秒）
- validation_passed

**保存しない:** Reference の World、Vehicle、Node、Link の object。

**VehicleWaitingTimeRecord** の保存候補:

- vehicle_name
- method_name
- physical_route_key
- route_audit_identity
- actual_travel_time_s（秒。実 World の **`Vehicle.travel_time`**）
- minimum_trip_time_s（秒）
- cumulative_waiting_time_s（秒）
- true_vot（単位は **§31.18.20.7**。未確定の換算を推測しない）
- weighted_cumulative_waiting_time（**true_vot × CW_z**。単位は true VOT と秒の積）
- participation_category

**EvaluationCounters** の候補:

- evaluated_vehicle_count
- unique_physical_route_count
- reference_replay_run_count
- reference_reuse_count
- unique_audit_identity_count
- duplicate_audit_identity_observation_count
- incomplete_vehicle_count
- validation_failure_count
- negative_cumulative_waiting_time_count
- near_zero_negative_cumulative_waiting_time_count

**NetworkWideWaitingTimeSummary** の候補:

- method_name
- vehicle_count
- total_cumulative_waiting_time_s
- average_cumulative_waiting_time_s（**ACWT**。秒）
- total_weighted_cumulative_waiting_time
- average_weighted_cumulative_waiting_time（**ACWWT**）
- participation 区分別の台数、**ACWT**、**ACWWT**
- counters

**NetworkWideWaitingTimeEvaluationResult** の候補:

- vehicle_records
- summary
- reference_results_by_physical_key
- audit_identities_by_physical_key
- counters

返却後に必要な監査情報だけを含める。**Reference World object を含めない。**

##### 31.18.20.4 評価context

評価処理中だけ存在する局所 context を使う。

**保持候補:**

- reference_results_by_physical_key
- audit_identities_by_physical_key
- counters
- vehicle_records
- real_world の DELTAT
- method_name

**要件:** 1 回の評価ごとに新規作成する。module global にしない。World 属性へ保存しない。次回評価へ持ち越さない。file へ保存しない。初期実装は直列である。

**推奨:** 責務と不変条件が多いため、**小さな内部 context dataclass** を候補とする。高度な抽象化や汎用 framework にはしない。初学者が処理順を追える構造にする。入口関数内のばらばらな広域変数にはしない。

##### 31.18.20.5 helper責務

名前は分かりやすさを優先する。

- **`_validate_real_world_for_network_wide_waiting_time`:** **DELTAN** が厳密な int の 1、評価対象 Vehicle が存在する、全対象 Vehicle が完走、必要な World 時間値が有効
- **`_collect_evaluated_vehicles`:** 既定は全 Vehicle。optional 指定がある場合はその集合。存在しない Vehicle 名を黙って無視しない。入力順または World 内の安定した順序を維持する
- **`_get_actual_route_links`:** **`traveled_route()`** を正本とする。空経路を拒否する。Link が None でない。length と u が有限かつ正
- **`_build_physical_route_key`**
- **`_build_route_audit_identity`:** 両者は同じ actual_route_links から連続して作り、別 Link 列を使わない
- **`_register_route_audit_identity`:** 最初の観測順を維持する。完全一致は重複追加しない。counter を更新する
- **`_compute_reference_tmax`:** **Σ(length/u) + (Link 数 + 2) × DELTAT + 60 秒**。docstring に、これは **T_{\min,z} の算定式ではない**と明記する
- **`_build_reference_world`:** 標準条件は **§31.18.17**。**`create_analyzer=False`**。引き継ぐ物理量は Link 順序、length、u、DELTAT だけ
- **`_run_reference_replay`:** World 構築、route 固定、simulation、完走確認、route 一致、DELTAT 一致、travel_time 取得、**ReferenceReplayResult** 作成
- **`_get_or_run_reference_replay`:** 未登録なら replay。合格結果だけ保存。登録済みなら再利用。counter を更新する
- **`_build_vehicle_waiting_time_record`**
- **`_build_network_wide_waiting_time_summary`**
- **`evaluate_network_wide_waiting_time`:** 公開入口

##### 31.18.20.6 処理順序

1. 入口引数を確認する
2. real World の前提を確認する
3. 評価対象 Vehicle 集合を確定する
4. 新しい評価 context を作成する
5. Vehicle を安定した順序で 1 台ずつ処理する
6. actual route links を取得する
7. physical key と audit identity を同じ Link 列から作成する
8. audit identity を登録する
9. reference 結果を新規計算または再利用する
10. actual travel time と **T_{\min,z}** から **CW_z** を計算する
11. true VOT と単位を確認する
12. weighted cumulative waiting time を計算する
13. Vehicle record を追加する
14. 全 Vehicle 処理後に counter 整合を確認する
15. summary を作成する
16. 評価結果 object を返す

失敗した replay 結果は共有結果へ登録しない。途中失敗時に暫定 **ACWT・ACWWT** を正式結果として返さない。

##### 31.18.20.7 CW_z・ACWT・ACWWT

**§31.18.12.8** の式を再確認する。時間は UXsim の **`Vehicle.travel_time`** と同じく **秒**である。

```text
CW_z
=
actual_travel_time_s
-
uxsim_reference_minimum_trip_time_s

ACWT
=
sum(CW_z)
/
evaluated_vehicle_count

weighted_CW_z
=
true_VOT_z
×
CW_z

ACWWT
=
sum(weighted_CW_z)
/
evaluated_vehicle_count
```

**C_z** は **true VOT** である。**declared VOT は使わない。** nonparticipating Vehicle にも true VOT を用いる。方式名や role によって式を変えない。Buyer、Seller 等の部分集合は共通値算出後に抽出する。負の **CW_z** を無断で 0 へ変更しない。

**単位:** **§31.18.12.8** は **ACWWT = (1/N) Σ C_z CW_z** と書く。**CW_z** は秒である。**C_z の正式単位**と、時給などを秒へ換算する契約は、この節では一つの数値契約として再掲されていない。**今回は推測しない。** 最終換算は未確定事項とする（**§31.18.20.14**）。実装時に、既存研究契約の単位を読取り専用で確定してから weighted 値を正式比較に使う。

##### 31.18.20.8 participation区分

**基本区分の候補:**

- **participating**
- **nonparticipating**
- **unspecified**

**要件:**

- signalized UXsim、FCFS、BATCH でも同じ Vehicle 集合を対応付けられる
- TVT-MP の World 内 field だけに依存しない
- 方式比較用の外部 mapping を入口で受け取れる
- mapping が不足した Vehicle は **unspecified** とし、黙って participating にしない
- nonparticipating 固定集合の比較が可能

Buyer、Seller、Satisfied、Unsatisfied 等は、共通評価 record の基本区分とは分離する。

##### 31.18.20.9 停止条件

次は警告継続ではなく停止する。

- real World の DELTAN 不適合
- 評価対象 Vehicle 名が存在しない
- 対象 Vehicle が未完走
- actual route が空
- length または u が不正
- reference World の DELTAN 不適合
- DELTAT 不一致
- reference Vehicle 未完走
- reference route 不一致
- reference travel_time 不正
- 保存済み reference 結果が未検証
- 同じ physical key へ異なる正式最短時間を登録しようとした
- true VOT が不足または不正
- 明確な負の **CW_z**
- counter 整合違反

**ValueError 候補:** 入力、型、値、前提条件の違反。

**RuntimeError 候補:** replay 後の不整合、保存結果の矛盾、counter 矛盾。

専用例外 class は初期実装では作らない。

##### 31.18.20.10 結果共有の整合条件

処理終了時に最低限確認する。

- **reference_replay_run_count == unique_physical_route_count**
- **evaluated_vehicle_count == reference_replay_run_count + reference_reuse_count**
- vehicle record 数 == evaluated_vehicle_count
- 各 physical key に検証済み reference 結果が 1 件
- 各 Vehicle record の **T_{\min,z}** が対応する reference 結果と一致
- audit identity が対応する physical key に登録済み
- Reference World object が返却結果に含まれていない
- **validation_failure_count == 0** でなければ正式 summary を返さない

##### 31.18.20.11 CASE 8小規模検証設計

CASE を増やしすぎず、次の **6 群**へ整理する。既存 CASE 1〜7 は変更しない。

**CASE 8A 同一物理条件の共有:** 複数 Vehicle、同じ physical key、同じ Link 名列。replay は 1 回。残りは再利用。counter 整合を確認する。

**CASE 8B 同じ物理条件・異なる Link 名列:** physical key は同一。audit identity は複数。replay は 1 回。観測順を維持する。同じ audit identity は重複追加しない。

**CASE 8C 異なる物理条件の分離:** Link 順序、length、u、DELTAT の違いをこの群で個別確認する。異なる physical key、別 replay、誤共有なし。DELTAT 違いは別 World または別評価とし、1 つの real World 評価内へ異なる World 設定を混在させない。

**CASE 8D CW_z と起点待ち:** 同じ物理経路。起点待ちなしとあり。同じ **T_{\min,z}**。待ちありだけ **CW_z** が増加する。既存 CASE 5 と整合する。

**CASE 8E 停止条件:** 独立した小項目として、DELTAN 不適合、空経路、未完走、length 不正、u 不正、true VOT 不足または不正を確認する。いずれも replay または summary 確定前に停止し、暫定正式結果を返さない。

**CASE 8F 評価間の非持越しと object 非保持:** 同じ評価を 2 回実行する。各評価で新 context。2 回目は空から開始する。1 回目の保存結果を使わない。返却結果に Reference World object を含めない。file 出力なし。

**4 方式共通性**は独立 CASE にしない。**CASE 8A または 8F** へ統合する。**method_name** に **signalized_uxsim**、**fcfs**、**batch**、**tvt_mp** を順に使う。method_name により **T_{\min,z}** と **CW_z** の式を変えない。方式固有 field がなくても共通評価できる。

##### 31.18.20.12 CASE 8実装範囲

**2/3** の小規模検証では、**production module をまだ作らない。**

既存 validation script 内へ、production 候補と同じ責務分離を持つ **検証用の限定実装**を追加する。

- 将来 production へそのままコピーする前提にしない
- 検証用 helper であることを明示する
- CASE 1〜7 を変更しない
- file を書かない。console-only
- **`--static-validate-only`** を維持する
- World 構築なしの static validation を維持する
- CASE 8 実行時だけ必要な World を作る
- production import を追加しない
- tests を変更しない

**2/3 完了時の合格条件:**

- py_compile 成功
- static validation 成功
- CASE 1〜8 全合格
- All cases passed
- 既存 CASE 1〜7 の結果不変
- production 変更なし
- file 出力なし

##### 31.18.20.13 変更影響範囲

**1/3（今回）** で変更するのはメモ 2 本だけである。

**2/3** で変更する予定:

- **`research_scripts/validate_uxsim_single_vehicle_network_wide_waiting_time_basis.py`**
- 必要なメモ更新

**2/3 では変更しない:**

- uxsim production、tests、**`uxsim/__init__.py`**、**analyzer.py**、**uxsim.py**
- 各方式の制御 module、trial scripts、research outputs

**3/3** の判断後、production 実装が承認された場合の候補:

- 新規 **`uxsim/network_wide_waiting_time_evaluation.py`**
- 新規専用 test
- 必要なら後段で **`uxsim/__init__.py`**
- メモ 2 本

##### 31.18.20.14 未確定事項

- package 公開方式
- Analyzer からの薄い呼出し口
- 正式 test の詳細
- CSV 列とファイル名
- 既存 research output への統合
- 負の **CW_z** の最終許容値
- 3,000 台での性能最適化
- 並列化
- **true VOT（C_z）の正式単位**と秒換算。**§31.18.12.8** は積の平均までを定め、単位契約は再掲されていない。推測しない

##### 31.18.20.15 production実装までの残り工程

**1/3 具体設計は本節で完了**した。残りは次だけである。新しい工程は追加しない。

- **2/3:** CASE 8 の限定実装、py_compile、static validation、CASE 1〜8 実行、結果記録（**次**）
- **3/3:** 検証結果の独立確認、production 実装可否判断。問題がなければ production 実装開始。問題があれば CASE 8 で判明した問題だけを修正して再確認
- **その後:** production 実装開始

**最新契約（2026-11-04）:** 本節 **§31.18.20** の **`true_vot`**、**`participation_category`**、秒差中心の **CW_z**、**`near_zero_negative_cumulative_waiting_time_count`**、reference runner 未確定は、**§31.18.22** で **読み替え**。**§31.18.22** は **production 実装前の最終契約**として **有効**。**production 実装・検証完了後**は **§31.18.23** を **優先**する。

#### 31.18.22 production実装前追加確認4項目の最終統合契約

**位置付け:** production 実装前に残っていた **追加確認 4 項目**を **すべて確定**し、**§31.18.20** の曖昧点を **統合**する。**新しい工程区分は追加しない**。**本節執筆時点では production 実装にはまだ着手しない**（**現行の実装・検証完了**は **§31.18.23** を **優先**する）。

##### 31.18.22.1 目的と追加確認4/4完了

**追加確認 4 項目（すべて確定）:**

1. **Analyzer なし reference World** には **基準走行専用 runner** が必要
2. **true VOT** の正式単位は **`true_vot_per_second`**
3. **4 方式比較**は **同一 Vehicle plan** による **paired 比較**
4. **負の CW_z** は **整数 timestep 差**を **正本**として判定

**production 実装前の追加確認:** **4/4 完了**。**残件 0**。

**原典確認（読取り専用）:**

- **`World.finalize_scenario(create_analyzer=False)`** の docstring（**`uxsim/uxsim.py`**）
- **`Vehicle.end_trip()`** の **`arrival_time`**、**`travel_time`**（timestep 表記）
- **`Vehicle.record_log()`** の **`W.analyzer`** 書込み
- **`simulation_terminated()`** の **`W.analyzer.basic_analysis()`**
- TVT-MP 系の **`true_vot_per_second`**（**`Vehicle.vot_true`** から取得する契約。**`uxsim/order_control_tvt_mp_candidate_local_virtual_calculation.py`**、**`uxsim/order_control_tvt_mp_actual_passage.py`** 等）
- CASE 8 検証 script の **Analyzer なし loop**（**production へ無条件コピーしない**旨の確認用）

##### 31.18.22.2 AnalyzerなしReference World専用runner

**UXsim の正式制約（`finalize_scenario(create_analyzer=False)`）:**

- **`W.analyzer` 自体を作成しない**
- **通常の `exec_simulation()`** は **`W.analyzer` の存在**を前提とする
- **`Vehicle.record_log()`** は **`W.analyzer.average_speed`** 等へ書き込む
- **`simulation_terminated()`** も **`W.analyzer.basic_analysis()`** を呼ぶ
- したがって **`create_analyzer=False`** で finalize した World を **通常の `exec_simulation()`** で実行しては **ならない**
- **`create_analyzer=False`** は、**Analyzer へアクセスしない専用 loop** を持つ **内部 virtual World** 用（**Level 2 mimic World** も同方式）

**production reference World の正式方針:**

- **`create_analyzer=False`** を使用する
- **通常の `exec_simulation()`** を **呼ばない**
- **reference World 専用 runner** を **方式共通評価 module**（**`uxsim/network_wide_waiting_time_evaluation.py`** 候補）内に実装する
- 専用 runner は **一本道、Vehicle 1 台、route 固定、信号なし、order-control なし、他 Vehicle なし** の **限定条件だけ**を扱う
- **汎用 simulation runner** として設計しない
- FCFS、BATCH、TVT-MP、signalized UXsim の **方式固有処理**を再現しない
- **実 World の交通状態**を再現しない
- **`T_{\min,z}`** 取得に必要な **物理走行だけ**を実行する

**Reference World 専用 runner の主要更新順序（通常 `exec_simulation()` との横並びで一致）:**

1. **`Link.update()`**
2. **`Node.generate()`**
3. **`Node.update()`**
4. **`Node.transfer()`**
5. **`Vehicle.carfollow()`**
6. **living Vehicle の `Vehicle.update()`**
7. 必要な **route search** と **route preference 更新**
8. **`World.TIME`** 更新
9. **`user_function` 確認**（標準 reference World では **`None`**）

**明記:**

- CASE 8 の **検証用 loop** を **無条件に production へコピーしない**
- production 専用 runner の **責務と限定条件**を docstring で明示する
- 通常 **`exec_simulation()`** との **対応**を docstring に記載する
- 通常 **`exec_simulation()`** の変更に **自動追従しない複製 loop** であることを認識する
- production 実装後に **専用 test** で **主要順序と結果**を固定する
- **reference World 標準条件外**の World へ専用 runner を **適用しない**
- **Analyzer を避ける目的**で **通常 World** の実行方法を **変更しない**

**必要な logging:**

- **`traveled_route()`** 取得に必要な **最小限の記録**を維持する
- **Analyzer への書込み**は行わない
- **output directory** を作らない
- **CSV、画像、通常研究 output** を作らない
- reference Vehicle の **arrival timestep**、**travel_time**、**route** だけを取得する

##### 31.18.22.3 true_vot_per_secondの正式単位契約

**原典:** TVT-MP 処理では **`local_vehicle.vot_true`** を **`true_vot_per_second`** として扱い、**timestep 差 × DELTAT** で秒差を作ったうえで **`true_vot_per_second` を直接乗じる**。**`/3600` 等の時給→秒換算は行わない**。

**検証内容（原典で確認した処理）:**

- **`true_vot_per_second`** として **`vot_true`** を取得
- **`None`、bool、非数値、非有限値、負値**を拒否
- **0 以上の有限な Python int または float** を受け入れ、**float へ変換**して保存
- **追加の 3600 除算**や **時給から秒単位への換算**は **行わない**

**正式 field 名:**

- **`true_vot`** ではなく **`true_vot_per_second`**

**入口 mapping 候補:** **`true_vot_per_second_by_vehicle_name`**

**Vehicle 別重み付き値:**

```text
weighted_cumulative_waiting_time
=
cumulative_waiting_time_seconds
*
true_vot_per_second
```

**ACWWT:**

```text
ACWWT
=
sum(weighted_cumulative_waiting_time)
/
evaluated_vehicle_count
```

**要件:**

- **`vot_declared`** を **使用しない**
- **nonparticipating Vehicle** にも **`true_vot_per_second`** を適用する
- **4 方式**で **同じ true VOT 台帳**を使う
- **方式名や role** によって式を **変えない**
- **`true_vot_per_second` が不足**する Vehicle があれば **停止**する
- **bool** を受け入れない。**NaN、infinity、負値**を受け入れない。**0** は受け入れる
- production コード内で **追加の `/3600`** を **行わない**

**§31.18.20** の **`true_vot`** 表記は、本契約により **`true_vot_per_second`** へ **読み替える**（**§31.18.20.7**、**§31.18.20.14** の未確定記述は **解消**）。

##### 31.18.22.4 同一Vehicle planによる4方式paired比較

**4 方式比較**は、**同一 replication 内**で **同一の生成済み Vehicle plan** を使う **paired 比較**とする。

**対象方式:** signalized UXsim、FCFS、BATCH、TVT-MP。

**将来、統計分布に基づいて Vehicle を生成する場合も、次の順序:**

1. **1 つの replication** について **Vehicle plan を 1 回**生成する
2. **同じ生成済み Vehicle plan** を **4 方式**へ投入する
3. **方式だけ**を変更する
4. **同一 replication 内**で **Vehicle 単位の paired 比較**を行う
5. **複数 replication** でも、**各 replication 内**の **paired 構造**を維持する

**採用しない:** 方式ごとに **別々の需要標本**を生成して **主比較**する案（方式効果と需要標本差が混在するため）。

**同一 replication 内の Vehicle 対応 key:** **`vehicle_name`**

**監査 metadata（CW_z の式を変えない。同一標本の確認用）:**

- **`vehicle_plan_digest`**
- **`demand_generation_seed`**
- **true VOT 生成 seed**
- **cohort assignment seed**
- 必要に応じて **replication identifier**
- 必要に応じて **需要分布設定**

**production 評価入口の正式候補（更新）:**

- **`real_world`**
- **`method_name`**
- **`evaluated_vehicle_names`**
- **`true_vot_per_second_by_vehicle_name`**
- **`evaluation_cohort_by_vehicle_name`**
- optional **`vehicle_plan_digest`**
- optional **comparison metadata**

**評価開始前に確認:**

- **`evaluated_vehicle_names`** に **重複がない**
- 指定された **全 Vehicle 名**が **対象 World に存在**する
- **正式な全 Vehicle 比較**では **World 側**と **評価対象名集合**が **一致**する
- **全評価 Vehicle** に **`true_vot_per_second`** がある
- **全評価 Vehicle** に **evaluation cohort** がある
- **4 方式比較**時に **`vehicle_plan_digest`** が利用可能なら **一致**する
- **`method_name`** は **監査用**であり **計算式を変更しない**

##### 31.18.22.5 TVT-MP nonparticipating比較cohort

**participating / nonparticipating** は **TVT-MP** における **制度上の状態**であり、FCFS、BATCH、signalized UXsim へ **制度上そのまま適用**するもの **ではない**。

**4.1 評価用比較 cohort**

**正式候補 field:** **`evaluation_cohort`**

**例:**

- **`tvt_participating_cohort`**
- **`tvt_nonparticipating_cohort`**

**意味:**

- TVT-MP で **participating** または **nonparticipating** へ割り当てた **Vehicle 集合**
- **他方式**では、**同じ Vehicle** の performance を **抽出するための比較 cohort**
- FCFS 等の Vehicle を **制度上 nonparticipating** と **呼ぶものではない**

**例:** TVT-MP で **nonparticipating** に割り当てた **600 台**について、**同じ Vehicle 名**の 600 台を signalized UXsim、FCFS、BATCH、TVT-MP で比較する。

**4.2 方式固有の参加状態**

必要な場合は **別 field:** **`method_specific_participation_status`**

**値の例:**

- TVT-MP: **participating** または **nonparticipating**
- 他方式: **`not_applicable`**

**共通 CW_z、ACWT、ACWWT 算出**では、**方式固有 field** を **必須入力にしない**。

**§31.18.20** の **`participation_category`**（participating / nonparticipating / unspecified）は、最新契約では **`evaluation_cohort`** へ **置き換える**。

**`unspecified`:**

- **汎用的な単独評価**では許容 **候補**を残せる
- **正式な 4 方式 paired 比較**では **認めない**
- **正式比較**で cohort mapping が **不足**する場合は **停止**する

##### 31.18.22.6 整数timestep差を正本とするCW_z

**UXsim 原典（`Vehicle.end_trip`）:**

```text
arrival_time = World.T   （timestep 表記）

travel_time
=
(arrival_time - departure_time)
*
DELTAT
```

**`departure_time`** も **timestep 表記**である（**`uxsim.py`** の TODO コメントと整合）。

**CW_z の正本は秒 float 差ではなく、整数 timestep 差**とする。

```text
actual_trip_timesteps
=
actual_arrival_timestep
-
actual_departure_timestep

reference_minimum_trip_timesteps
=
reference_arrival_timestep
-
reference_departure_timestep

cumulative_waiting_time_timesteps
=
actual_trip_timesteps
-
reference_minimum_trip_timesteps

cumulative_waiting_time_seconds
=
cumulative_waiting_time_timesteps
*
real_world.DELTAT
```

**要件:**

- **actual** と **reference** の **DELTAT** は **一致済み**であること
- **actual** と **reference** の各 **arrival / departure timestep** は **厳密な non-bool int** として検証する **候補**
- **`cumulative_waiting_time_timesteps` が負**なら **停止**する
- **浮動小数点 tolerance** を **設けない**
- **小さい負値を 0 へ丸めない**
- **負値を警告だけで継続しない**
- **`near_zero_negative_cumulative_waiting_time_count`** は **正式設計から削除**する
- **`negative_cumulative_waiting_time_count`** は **failure 診断用**に残せるが、**正式結果**には **負値を含めない**
- **秒値**は **整数 timestep 差の検証後**に算出する

**整合確認:**

```text
actual_travel_time_s
==
actual_trip_timesteps * DELTAT

minimum_trip_time_s
==
reference_minimum_trip_timesteps * DELTAT

cumulative_waiting_time_s
==
cumulative_waiting_time_timesteps * DELTAT
```

**float 秒値**の比較では、**両辺を同じ整数 timestep と同じ DELTAT から作る**。既存 **`Vehicle.travel_time`** も **整合確認**に使う。

##### 31.18.22.7 Vehicle別recordの最新field

**VehicleWaitingTimeRecord（最新候補）:**

- **`vehicle_name`**
- **`method_name`**
- **`physical_route_key`**
- **`route_audit_identity`**
- **`actual_departure_timestep`**
- **`actual_arrival_timestep`**
- **`actual_trip_timesteps`**
- **`reference_departure_timestep`**
- **`reference_arrival_timestep`**
- **`reference_minimum_trip_timesteps`**
- **`cumulative_waiting_time_timesteps`**
- **`actual_travel_time_s`**
- **`minimum_trip_time_s`**
- **`cumulative_waiting_time_s`**
- **`true_vot_per_second`**
- **`weighted_cumulative_waiting_time`**
- **`evaluation_cohort`**
- optional **`method_specific_participation_status`**

**ReferenceReplayResult** には **`reference_vehicle_arrival_time`**、**`reference_vehicle_travel_time`**（秒）に加え、production では **timestep 列**を **明示保存**する **候補**とする。

##### 31.18.22.8 §31.18.20からの修正事項

| §31.18.20 の概念 | 最新契約（§31.18.22） |
|---|---|
| **`true_vot`** | **`true_vot_per_second`** |
| **`participation_category`** | **`evaluation_cohort`**（＋ optional **`method_specific_participation_status`**） |
| 秒 **travel time 直接差**中心の **CW_z** | **整数 timestep 差**を正本とする **CW_z** |
| **`near_zero_negative_cumulative_waiting_time_count`** | **廃止** |
| reference runner **未確定** | **Analyzer なし reference 専用 runner** |
| 4 方式比較の Vehicle 対応 | **同一生成済み Vehicle plan** の **paired 比較**＋ **digest 等**の監査 |

**§31.18.20** の本文は **削除・改番しない**。**歴史的記録**として残し、**最新参照**で **§31.18.22** を **優先**する。

##### 31.18.22.9 production実装へ進む条件

**追加確認 4 項目はすべて確定**した。

1. reference 専用 runner
2. **`true_vot_per_second`**
3. paired Vehicle plan と TVT-MP 比較 cohort
4. **timestep 差**を正本とする **CW_z**

**production 実装前の追加確認:** **4/4 完了**。**残件 0**。

**CASE 8** 小規模検証 script と本契約の **整合**は、**独立確認**の対象とする（**script 本体は今回変更しない**）。

##### 31.18.22.10 次の作業

**新しい工程区分は追加しない。**

1. **本統合記録**の **独立確認**
2. **CASE 8 検証 script**、**具体設計メモ**、**進捗メモ**を **まとめて commit・push**
3. **その後** **production 実装開始**

**production 実装の初期変更範囲:**

- 新規 **`uxsim/network_wide_waiting_time_evaluation.py`**
- 新規 **`tests/test_network_wide_waiting_time_evaluation.py`**
- 必要な **メモ更新**

**初期 production 実装では変更しない:**

- **`uxsim/uxsim.py`**
- **`uxsim/analyzer.py`**
- **`uxsim/__init__.py`**
- 各方式の **制御処理**
- 既存 **trial script**
- 既存 **research output writer**

**最新参照（2026-11-04、Route-Conditional production 実装・独立検証完了）:** **4 方式共通 network-wide** の **実走行ルート基準** **production module** と **専用 test** は **§31.18.23**。**§31.18.22** は **実装前の最終契約**として **維持**する。**Route-Conditional 実装内容・51 test 回帰・未実装事項**は **§31.18.23** を **優先**する。

**最新参照（2026-11-08、baseline・Candidate 共通 snapshot 最適化・full-completion 正式受入れ）:** **TVT-MP performance 正本**・**約 18 時間問題の解決**・**3,000 台 full-completion 完全一致**は **§31.19**。**進捗**は **§21.9.15**（**歴史**）。**§29** は **Candidate 集合内共有直列化**の **歴史正本**（**本最適化と混同しない**）。**§31.15** は **未解決だった当時の記録**。

**最新参照（2026-11-09、signalized UXsim 3,000 台 OD 基準 AWT・AWWT 正式算出・3 方式暫定比較）:** **signalized UXsim 主指標正式結果**・**FCFS・TVT-MP との暫定比較**・**次の TVT-MP VOT 五分位・取引経験別分解**は **§31.21**。**進捗**は **§21.9.17**。**TVT-MP 正式結果・FCFS 比較**は **§31.20**。**共通評価関数・FCFS 正式値**は **§31.18.25**。**高速化・full-completion 受入れ**は **§31.19**。

**最新参照（2026-11-09、TVT-MP 3,000 台 OD 基準 AWT・AWWT 正式算出・FCFS 比較）:** **TVT-MP full-completion の主指標正式結果**・**FCFS との差分**・**AWT と AWWT 改善率の未解決点**は **§31.20**。**進捗**は **§21.9.16**（**歴史**）。**共通評価関数・FCFS 正式結果**は **§31.18.25**。**高速化・full-completion 受入れ**は **§31.19**。

**最新参照（2026-11-07、OD 基準 AWT・AWWT・OD Reference production と FCFS 3,000 台正式検証）:** **network-wide** の **OD 間最短自由流 Reference**、**主指標 AWT・AWWT**、**Route-Conditional 明示名称**、**detour**、**FCFS 3,000 台正式算出**、**route_pref 原典確認**は **§31.18.25**。**§31.18.23** と **§21.9.12** は **Route-Conditional production 完了**の **歴史**。**§31.18.24** と **§21.9.13** は **実装前設計と事前検証（320 OD・監査予測）**の **歴史**。**旧 ACWT・ACWWT** 表記は **Route-Conditional 指標**の **歴史的呼称**として **§31.18.23** 等に **残す**。

#### 31.18.23 network-wide ACWT・ACWWT production moduleと専用testの実装・独立検証完了

**位置付け:** **§31.18.22** で確定した **production 実装前の最終統合契約**に基づき、**方式共通評価 module** と **専用 test** を **新規作成**し、利用者による **Terminal 独立確認**まで **完了**した。**§31.18.22 の計算式・Reference World 条件・timestep 正本・true VOT 単位・evaluation cohort 契約は変更していない**。**新しい設計追加は行わない**。**実装済みコードと検証済み事実**を記録する。

**§31.18.22 との関係:** **§31.18.22** は **production 着手前**の **最新正本**であった。**本節**は **実装後**の **最新正本**である。**矛盾時**は **§31.18.22 の契約を維持**し、**実装が §31.18.22 と一致した**ことを **独立検証**で **確認**した。**§31.18.20** 以前の **`true_vot`** / **`participation_category`** 読み替えは **§31.18.22** のまま **有効**。

##### 31.18.23.1 実装範囲

**新規作成のみ**（既存 production・test・trial・validation script・制御処理は **変更なし**）。

- **`uxsim/network_wide_waiting_time_evaluation.py`**（**1,407 行**）
- **`tests/test_network_wide_waiting_time_evaluation.py`**（**933 行**）
- **合計 2,340 行**

**行数が大きい理由:** **network-wide waiting time**、**CW_z**、**ACWT**、**ACWWT**、**Reference replay**、**Reference World**、**Reference 専用 runner**、入力 **validation**、**physical_route_key**、**route_audit_identity**、**true_vot_per_second**、**evaluation_cohort** 集計、**counter 整合**、**simulation object 非保持**、異常停止、**専用 test** の正常系・異常系を、**短縮や高度な Python 技巧より処理順序の明示**で記述したためである。**Python 初心者向け可読性**を **研究用コードの正しさ**と **並列**に **優先**した。

**初期公開:** **`uxsim/__init__.py` からは公開しない**（**package 公開**は **未実装**）。

##### 31.18.23.2 新規ファイル

| ファイル | 役割 |
|---|---|
| `uxsim/network_wide_waiting_time_evaluation.py` | **4 方式共通** **production 実装** |
| `tests/test_network_wide_waiting_time_evaluation.py` | **公開入口契約**の **専用 test**（**51 件**） |

**最終 diff 確認時点:** **tracked 変更なし**。**新規未追跡**は **上記 2 ファイルのみ**（メモ更新前）。

##### 31.18.23.3 公開入口

**関数:** **`evaluate_network_wide_waiting_time`**

**対象方式（監査用 `method_name`、計算式は共通）:**

- **`signalized_uxsim`**
- **`fcfs`**
- **`batch`**
- **`tvt_mp`**

**主な引数:**

- **`real_world`**
- **`method_name`**
- **`evaluated_vehicle_names`**
- **`true_vot_per_second_by_vehicle_name`**
- **`evaluation_cohort_by_vehicle_name`**
- **optional** **`method_specific_participation_status_by_vehicle_name`**
- **optional** **`vehicle_plan_digest`**
- **optional** **`comparison_metadata`**

**基本契約（実装済み）:**

- **完走済み real World** のみ評価
- **real World を変更しない**
- **real World の simulation を再実行しない**
- **評価ごとに新しい局所 `_EvaluationContext`**
- **module global の可変 cache なし**
- **World へ評価状態を保存しない**
- **file 出力なし**
- **大量 console 出力なし**
- **Reference replay** は **同一評価内**の **physical_route_key** 共有のみ
- **正式結果に simulation object を保持しない**

**Vehicle 処理順:** **`evaluated_vehicle_names` の順**。**cohort 集計順**も **初出順**。

##### 31.18.23.4 dataclassと内部context

**公開・返却用（frozen dataclass 等）:**

- **`ReferenceReplayResult`**
- **`VehicleWaitingTimeRecord`**
- **`EvaluationCounters`**
- **`CohortWaitingTimeSummary`**
- **`NetworkWideWaitingTimeSummary`**
- **`NetworkWideWaitingTimeEvaluationResult`**

**内部のみ:** **`_EvaluationContext`**（**呼出しごとに新規**。**module global・real World・次回評価へ保存しない**）。

**返却の安全化（技巧のためではなく契約のため）:**

- **frozen dataclass**
- **tuple**
- **`MappingProxyType`**（**Reference 結果辞書**、**audit identity 辞書**、**comparison_metadata** の **トップレベル変更防止**）

##### 31.18.23.5 入力validation

**ValueError（代表）:** **DELTAN** が **厳密な Python int の 1** でない（**`True` 拒否**）、**DELTAT** 不正、**method_name** 不正、**evaluated_vehicle_names** 空・重複・不存在、**true_vot_per_second** 不足・**None**・**bool**・非数値・非有限・負、**evaluation_cohort** 不足・空文字、**optional status** 指定時の不足、**未完走**、**空 route**、**Link** 不正、**length** / **link.u** 不正、**timestep** が **non-bool int** でない、**actual arrival < departure**。

**RuntimeError（代表）:** **Reference** 未完走、**route** と **physical key** 不一致、**未検証 Reference**、**DELTAT** 不一致、**負の cumulative waiting timesteps**、**counter** / **summary** / **cohort** 矛盾、**simulation object 混入**。

**途中失敗:** **暫定 summary や部分正式結果を返さない**。

##### 31.18.23.6 physical_route_key

```text
(
    float(DELTAT),
    (
        (float(link.length), float(link.u)),
        ...
    ),
)
```

- **`Vehicle.traveled_route()`** を **actual route 正本**
- **順序維持**、**float 丸めなし**、**Link 名・DELTAN・文字列 key・set 不使用**
- **speed は `link.u`**

##### 31.18.23.7 route_audit_identity

```text
(str(link.name), ...)
```

- **同一 actual route** から構築
- **初出順**、**完全一致 tuple の重複登録なし**
- **Link 名のみ異なる**場合も **Reference replay は再実行しない**

##### 31.18.23.8 Reference replay共有

- **同一評価内**、**同一 physical_route_key** で **Reference replay 1 回**
- **2 台目以降**は **検証済み `ReferenceReplayResult` を再利用**
- **失敗した Reference** は **共有 dict へ保存しない**
- **評価間非持越し**（**global cache なし**）

**counter（正常終了時整合）:** **`evaluated_vehicle_count`**、**`unique_physical_route_count`**、**`reference_replay_run_count`**、**`reference_reuse_count`**、**`unique_audit_identity_count`**、**`duplicate_audit_identity_observation_count`** 等（**§31.18.22** と同型）。**`reference_reuse_count = evaluated − unique physical`** 等を **終了時に検証**。

##### 31.18.23.9 Reference World条件

**§31.18.22** / **§31.18.17** と **一致**（実装済み）。

- **`finalize_scenario(create_analyzer=False)`**
- **`DELTAN=1`**、**`REACTION_TIME=real_world.DELTAT`**
- **`random_seed=0`**、**`hard_deterministic_mode=True`**
- **print/save/show/show_progress=0**
- **直列 Node n+1**、**signal=[0]**、**order_control なし**、**flow_capacity なし**
- **Link:** **lanes=1**、**jam_density=0.2**、**capacity_in/out=1000000.0**、**内部名 reference_link_***
- **Vehicle 1 台**、**departure timestep=0**、**enforce_route**

**引き継がないもの:** 信号・各方式制御・実 World 混雑・他 Vehicle・actual departure 等（**§31.18.22** 同様）。

##### 31.18.23.10 Reference専用runner

**通常 `exec_simulation()` は使用しない**（**Analyzer なし World** の **UXsim 正式制約**。**§31.18.22.2** の **原典確認結果**と **一致**）。

**限定条件:** 一本道、**Vehicle 1 台**、route 固定、信号なし、order-control なし、他 Vehicle なし、**user_function なし**、**Reference replay 専用**。

**主要更新順序（現行 `exec_simulation()` 原典と独立照合済み）:**

1. **`Link.update()`**
2. **`Node.generate()`**
3. **`Node.update()`**
4. **`Node.transfer()`**
5. **`Vehicle.carfollow()`**
6. **living Vehicle の `Vehicle.update()`**
7. **route search** と **route preference 更新**
8. **`World.TIME` 更新**

**除外:** TVT-MP driver、downstream boundary observer、progress、World **user_function**、**simulation_terminated()**、**Analyzer.basic_analysis()** 等。

**ループ範囲:** **`T=0` から `TSIZE-1`**（通常 **`exec_simulation()`** と **同じ実処理対象**）。**Reference Vehicle が `end` になった timestep で停止**。**off-by-one 修正は不要**（独立確認済み）。

**完走上限（T_min,z 算定式ではない）:**

```text
sum(length / u) + (link_count + 2) * DELTAT + 60.0  [秒]
```

##### 31.18.23.11 Reference専用logging

**誤解を避ける正確な記述:**

- **「`log_t_link` だけを残す」ではない**
- **UXsim 本体の通常 Vehicle 走行記録と `log_t_link` を維持**する **Reference 専用 `record_log`** へ **差し替え**
- **`Vehicle.update()`** から **安全に呼べる**（**`create_analyzer=False`** の **Reference World** 用）
- **除外するのは Analyzer への average_speed 関連書込みのみ**

**維持する主な記録:**

- **`log_t`**, **`log_state`**, **`log_link`**, **`log_x`**, **`log_s`**, **`log_v`**, **`log_lane`**, **`log_t_link`**

**除外:**

- **`W.analyzer.average_speed_count`**
- **`W.analyzer.average_speed`**

**理由:** **`Vehicle.traveled_route()`** は **`log_t_link`** を使用する（**UXsim 原典独立確認**）。**本体 `record_log()`** に **近い明示的処理**とした。

##### 31.18.23.12 timestepを正本とするCW_z、ACWT、ACWWT

**§31.18.22.6 と一致**（実装済み）。

```text
cumulative_waiting_time_timesteps
=
(actual_arrival_timestep - actual_departure_timestep)
-
(reference_arrival_timestep - reference_departure_timestep)

cumulative_waiting_time_seconds
=
cumulative_waiting_time_timesteps * real_world.DELTAT
```

- **負の timestep 差** → **RuntimeError**（**tolerance なし**、**0 へ丸めない**）
- **`near_zero_negative_cumulative_waiting_time_count` は作らない**
- **`Vehicle.travel_time`** は **整合確認**のみ（**差分の正本にしない**）

**true VOT:** **`true_vot_per_second`**。**秒値へ直接乗算**。**3600 換算なし**。**0 許容**。

**ACWT / ACWWT:** 全体は **`evaluated_vehicle_count`** を分母。**cohort 別平均**は **その cohort の Vehicle 数**を分母。

##### 31.18.23.13 evaluation cohort集計

- **`evaluation_cohort`:** TVT-MP で割り当てた集合を **他方式でも同じ Vehicle 名**で追跡（例: **`tvt_participating_cohort`**、**`tvt_nonparticipating_cohort`**）
- **`method_specific_participation_status`:** **任意**（共通式の **必須入力にしない**）
- **summary:** 全体＋**cohort 別**（**vehicle_count**、**total/average CW**、**total/average weighted**）
- **cohort 順:** **`evaluated_vehicle_names` 初出順**

**nonparticipating 固定 Vehicle 集合**の **正式 4 方式比較**は **本節の scope 外**（**未実装**）。

##### 31.18.23.14 simulation object非保持

**正式結果に含めない:** Reference World/Vehicle/Node/Link、**Analyzer**、**real World**、actual Vehicle/Link、**`_EvaluationContext`**。

**返却前検査:** **dataclass**、**Mapping**、**list**、**tuple** を辿り、**World / Vehicle / Node / Link / Analyzer** があれば **RuntimeError**。**id による循環検出**（**短縮のためではなく混入防止契約**）。

##### 31.18.23.15 専用testの対象

**ファイル:** **`tests/test_network_wide_waiting_time_evaluation.py`**

**件数:** **51 passed**（**16.02 s**、利用者 **pytest -q**）

**カバー（代表）:** Reference **共有**、**Link 名のみ差**、**audit identity**、**physical key 分離**（順序・length・u・**DELTAT**）、**CW_z=0**、**起点待ち 4 s**、**負 CW_z 停止**、**未検証 Reference 非包含**、**4 方式同一計算**、**true VOT**、**cohort**、入力 **validation**、**評価間非持越し**、**global cache なし**、**side effect なし**、**CASE 8 主要契約**（**script 実行はしない**）。

##### 31.18.23.16 独立確認結果

**利用者 Terminal 確認（Cursor 外）:**

| 確認 | 結果 |
|---|---|
| **変更範囲** | tracked 変更なし。**新規未追跡 2 ファイルのみ**（メモ更新前） |
| **`python -m py_compile`**（上記 2 module） | **成功** |
| **`pytest -q` 専用 test** | **51 passed**, **16.02 s** |
| **CASE 1〜8 validation script** | **All cases passed.** |

##### 31.18.23.17 UXsim原典との照合結果

**利用者が `Vehicle.traveled_route()`、`Vehicle.record_log()`、`World.finalize_scenario()`、`World.exec_simulation()` を独立確認:**

1. **`traveled_route()`** は **`log_t_link`** を使用
2. **`record_log()`** の **Analyzer 依存**は主に **average_speed** 書込み
3. **`create_analyzer=False`** では **`W.analyzer` 属性を作らない**
4. **Analyzer なし World** を **通常 `exec_simulation()`** で実行しては **ならない**
5. **Reference 専用 runner** の更新順序は **現行 exec_simulation()** と **一致**
6. **両者とも `T=0`〜`TSIZE-1`** を実処理対象
7. **`end` で停止**する現方式に **off-by-one 修正不要**

##### 31.18.23.18 Python初心者向け可読性の確認

**独立評価:** **if / for / while / 中間変数**中心。**Vehicle 1 台処理**、**Reference World 構築**、**runner 更新順**、**CW_z 計算**、**集計**、**異常停止**、**test の準備→実行→期待**が **追える**。

**局所的に高度:** **`MappingProxyType`**、**再帰的 simulation object 検査**、**循環 id 検出** → **安全契約のため**。**短縮再構成は行わない**。

##### 31.18.23.19 CASE 8歴史的記述の扱い

**`research_scripts/validate_uxsim_single_vehicle_network_wide_waiting_time_basis.py`** の **CASE 8 summary** に **`Production implementation has not started.`** が **残る**。

- **CASE 8 script 作成時点**の **歴史的表示**
- **今回 script は変更しない**（**CASE 1〜8 回帰**維持）
- **現行状態**は **本 §31.18.23** および **進捗 §21.9.12** を **優先**（**Route-Conditional production 単体**）。**OD 基準 AWT・AWWT・OD Reference・FCFS 正式検証の現行**は **§31.18.25** / **進捗 §21.9.14**。**実装前設計**は **§31.18.24** / **§21.9.13**（**歴史**）。

##### 31.18.23.20 未実装事項

**本節完了範囲外（完了扱いしない）:**

- **`uxsim/__init__.py` package 公開**
- **Analyzer 薄い呼出し口**
- **CSV / JSON / DataFrame**、**research output 統合**
- **既存 trial 組込み**
- **3,000 台**からの **ACWT・ACWWT 正式算出**
- **signalized UXsim / FCFS / BATCH / TVT-MP の正式 4 方式比較**
- **nonparticipating 固定 Vehicle 集合**の **正式 4 方式比較**
- **performance 最適化**、**並列化**、**persistent cache**

##### 31.18.23.21 次の再開地点

1. **メモ更新後**、利用者が **対象 4 ファイル**（**2 code + 2 memo**）を **Terminal で確認**
2. **`py_compile`**
3. **専用 pytest**
4. **CASE 1〜8 回帰**
5. **`git diff`**
6. **`git add`**
7. **cached diff 確認**
8. **`commit`**（**document を含む**。メッセージは **利用者が diff 確認後に確定**）
9. **commit 結果・最新 commit・残存変更**
10. **別指示で push**
11. **push 後 status・最新 commit・local/remote 一致**

**commit 候補（利用者確定）:**

- `uxsim/network_wide_waiting_time_evaluation.py`
- `tests/test_network_wide_waiting_time_evaluation.py`
- `ORDER_EXCHANGE_TIME_VALUE_TRANSACTION_DESIGN_NOTES_5.md`
- `ORDER_EXCHANGE_PROGRESS_4.md`

#### 31.18.24 OD間最短自由流Reference、AWT・AWWT、Route-Conditional指標の実装前設計確定

**歴史的記録（執筆時点）:** **§31.18.23** で **Route-Conditional**（実走行ルート基準）の **production module** と **専用 test 51 件**まで **完了**した。**本節**は、その上に **主指標 AWT・Average Waiting Time per Vehicle**、**AWWT・Average Weighted Waiting Time per Vehicle**、**補助指標 Route-Conditional AWT・Route-Conditional AWWT**、**迂回時間 detour time**、**OD 間最短自由流 Reference** を **production へ追加する前**の **設計正本**であった。**production 実装後の現行**は **§31.18.25**。**599.0436666666666 秒**等は **監査予測**であり、**§31.18.25** で **正式結果**として **再確認**した。

**Git 基準（Route-Conditional production）:** branch **`feature/intersection-order-control`**、commit **`89145c6`**（message: implement and document shared network-wide ACWT and ACWWT evaluation…）。**local/remote 一致確認済み**。**本節執筆時点**、**FCFS 3,000 台検証 script**、**320 OD 検証 script**、**research output** は **未 commit**（**既存多数の未追跡 file には触れない**）。

**§31.18.23 との用語:** **§31.18.23** 本文の **ACWT・ACWWT** は **当時の表記**であり、**実走行ルート基準**を指す。**本節以降**、同じ量は **Route-Conditional AWT・Route-Conditional AWWT** と呼ぶ。**579.2676666666666 秒**は **Route-Conditional AWT** であり **主指標 AWT ではない**。

##### 31.18.24.1 FCFS 3,000台 Route-Conditional 実算

**検証 script（新規・未 commit）:** `research_scripts/run_fcfs_6x6_grid_3000_vehicle_network_wide_acwt_acwwt_validation.py`

**位置付け:** 現行 UXsim・現行 FCFS・現行 Vehicle plan・seed 契約・true VOT・evaluation cohort に **限定**した **3,000 台** **network-wide waiting time 接続検証**。**4 方式共通 trial 基盤ではない**。BATCH/TVT-MP/seed/需要/routing/終了条件変更時は **自動追従せず再検証または作り直し**。

**固定条件:** 6×6 grid、Vehicle **3,000**、Link **168** 本 **200 m**、**60 km/h**、departure **T=0..999**、traffic seed **0**、demand gen seed **42**、true VOT seed **1**、cohort seed **3**、**TMAX=5000**、**`World.exec_simulation()` 1 回**、全 Vehicle 完走、traffic clearance 完了。

**Vehicle plan SHA-256:** `0b1fc2d2b084c3c5ce94d0ec0c476de4b2c60d40543f58f789dd644d1e3d71d9`（**FCFS・TVT-MP と Terminal 確認で一致**）。

**evaluation cohort（TVT-MP 由来・FCFS 制度上の participating ではない）:**

| 監査 | SHA-256 |
|---|---|
| participation_assignment | `240948f02de649c69963f54ae6be0cfc387295517a0c01ea5c0a616cf1fe727c` |
| nonparticipating names | `d03652284a7e07af117c0c60b77b627a52d2185c4cd316a7506710f0680d2529` |
| participating names | `79866a40a53f065634d7766b6c944a3083e19cad5558f0b1c4a1306bbabb9481` |

- **tvt_participating_cohort:** 2,400 台
- **tvt_nonparticipating_cohort:** 600 台

**true VOT:** **`true_vot_per_second`**（**1 秒当たり**）。**VOT_SEED=1**、lognormal（**VOT_LOG_MU**、**VOT_LOG_SIGMA**）。**3600 換算なし**。**declared VOT** は weighted 計算に **使用しない**。

**実行:** `caffeinate -i python research_scripts/run_fcfs_6x6_grid_3000_vehicle_network_wide_acwt_acwwt_validation.py` — **正常終了**。

**現行 production が算出した Route-Conditional 値（正式名称は本節以降 Route-Conditional）:**

| 集合 | Route-Conditional AWT 相当 [s] | Route-Conditional AWWT 相当 |
|---|---|---|
| 全 3,000 台 | **579.2676666666666** | **553.3012723371289** |
| participating 2,400 | **585.22** | **569.6540244275218** |
| nonparticipating 600 | **555.4583333333334** | **487.89026397555836** |

**実走行ルート Reference 共有:** unique physical route **27**、replay **27**、reuse **2,973**（**§31.18.23 契約が 3,000 台で成立**）。

**所要時間（循環記録なし）:** FCFS simulation **≈5.33 s**、network-wide **Route-Conditional** 評価 **≈24.21 s**、output build **≈0.025 s**、output write **≈0.035 s**、script 全体 **≈67.86 s**。**manifest** は書込み前確定時間のみ、**run_summary** は manifest 後まで。**run_summary 書込み時間**と **script 全体時間**は **console のみ**。**manifest/run_summary を時間更新のため再書込みしない**。

**正式 output directory（Route-Conditional 歴史結果・上書きしない）:**

`research_outputs/trial/fcfs_6x6_grid_3000_vehicle_network_wide_acwt_acwwt_validation_departure_999_seed_0_demand_seed_42_vot_seed_1_cohort_seed_3`

**7 件:** manifest.json、run_summary.txt、network_wide_waiting_time_vehicles.csv、cohorts.csv、summary.json、vehicle_vot_and_cohort.csv、vehicle_plan_audit.json。

##### 31.18.24.2 実走行ルート監査（遠回り）

Vehicle CSV から: 平均実走行 Link 数 **10.3627**（最小 **7**、最大 **44**）、**12 Link 超 562 台（18.73%）**。実走行ルート自由流旅行時間: 平均 **125.352 s**（最小 **85 s**、最大 **529 s**）。**veh_1481**（**44 Link**）は **同一 Link 付近往復を含む遠回り**。**現行 Route-Conditional 基準**では **529 s** が **actual_route_free_flow_trip_time** 側の基準となり、**OD 間最短からの迂回**は **Route-Conditional waiting time に含まれない**。

##### 31.18.24.3 指標の正式定義

**主指標 AWT（Average Waiting Time per Vehicle）:**

```text
od_based_waiting_time = actual_trip_time - OD_minimum_free_flow_trip_time
AWT = sum(od_based_waiting_time) / evaluated_vehicle_count
```

**主指標 AWWT（Average Weighted Waiting Time per Vehicle）:**

```text
weighted_od_based_waiting_time = od_based_waiting_time * true_vot_per_second
AWWT = sum(weighted_od_based_waiting_time) / evaluated_vehicle_count
```

**補助 Route-Conditional AWT / AWWT:**

```text
route_conditional_waiting_time = actual_trip_time - actual_route_free_flow_trip_time
weighted_route_conditional_waiting_time = route_conditional_waiting_time * true_vot_per_second
```

（**現行 production field** **`cumulative_waiting_time_*`** / **`weighted_cumulative_waiting_time`** は **同一の Route-Conditional 量**。**意味を変更しない**。）

**迂回 detour time:**

```text
detour_time = actual_route_free_flow_trip_time - OD_minimum_free_flow_trip_time
```

##### 31.18.24.4 timestep 恒等関係と負値停止

**Vehicle ごと（timestep 正本）:**

```text
od_minimum_free_flow_trip_timesteps = od_reference_arrival - od_reference_departure
route_conditional_minimum_trip_timesteps = route_reference_arrival - route_reference_departure
od_based_waiting_time_timesteps = actual_trip_timesteps - od_minimum_free_flow_trip_timesteps
route_conditional_waiting_time_timesteps = actual_trip_timesteps - route_conditional_minimum_trip_timesteps
detour_time_timesteps = route_conditional_minimum_trip_timesteps - od_minimum_free_flow_trip_timesteps
```

**必須:** `od_based_waiting_time_timesteps = route_conditional_waiting_time_timesteps + detour_time_timesteps`

**同集合・同分母:**

```text
AWT = Route-Conditional AWT + average_detour_time
AWWT = Route-Conditional AWWT + average_weighted_detour_time
```

**秒値:** 整数 timestep 差を **検証した後**に **`× DELTAT`**。**浮動小数点一致**は **§31.18.23** と同様 **`_SECONDS_MATCH_ABS_TOL = 1e-6`**（**負値判定には使わない**）。

**負値 → RuntimeError（0 へ丸めない）:** `od_based_waiting_time_timesteps < 0`、`route_conditional_waiting_time_timesteps < 0`、`detour_time_timesteps < 0`。**負値 counter が増えた正式 summary を返さない**。

##### 31.18.24.5 既存 field の後方互換（方式 B + 段階移行 C 第 1 段階）

**既存 field を削除・意味変更しない**（**backward compatibility**）。**黙って主指標へ読み替えない**。

- **維持（Route-Conditional）:** `reference_*`、`minimum_trip_time_s`、`cumulative_waiting_time_*`、`weighted_cumulative_waiting_time`、summary の **`total/average_cumulative_*`**
- **追加（主指標・迂回）:** `od_*`、`od_based_*`、`average_waiting_time_s`、`average_weighted_waiting_time`、`detour_*` 等（**§31.18.24.10**）
- **Route-Conditional 明示名称:** **同値を dataclass に二重保存せず**、**既存 field を返す property**（例: **`route_conditional_waiting_time_timesteps`** → **`cumulative_waiting_time_timesteps`**）

**不採用:** 方式 A（既存 field の正式 rename のみ）。

##### 31.18.24.6 320 OD 検証（All 320 OD pairs passed）

**script（新規・未 commit）:** `research_scripts/validate_uxsim_3000_vehicle_od_minimum_free_flow_reference_route_choice.py`

**目的:** 3,000 台 plan の **unique OD 320** について、**Vehicle 1 台**・**自由流**・**specified_route なし**・**enforce_route なし**・**UXsim 通常経路選択**で **自由流最短コスト**と一致するか。**production ではない**。**正式 AWT・AWWT は算出しない**。

**実行:** `caffeinate -i python research_scripts/validate_uxsim_3000_vehicle_od_minimum_free_flow_reference_route_choice.py` — **All 320 OD pairs passed.**

| 項目 | 結果 |
|---|---|
| unique OD | **320** |
| 各 OD **2 回** replay | **320/320** shortest cost match |
| route identity 安定 | **320/320** |
| Reference travel time 安定 | **320/320** |
| route loop | **0** |
| 代表同率最短経路 | **37** 件、Reference 時間一致 **37/37** |
| simulated World count | **677**（640 replay + 代表 enforced 等） |

**OD Reference 旅行時間:** 最小 **85 s**、最大 **145 s**、plan 頻度加重平均 **105.576 s**。

**監査（実装前）:** 実走行ルート平均 **125.352 s** − OD 平均 **105.576 s** = **19.776 s**（**production Vehicle record からの正式集計ではない**）。

**AWT 監査予測:** Route-Conditional **579.2676666666666** + **19.776** = **599.0436666666666 s**。**実装後は整数 timestep 合計から再計算**（**表示平均の加算だけにしない**）。**AWWT 側恒等関係**も **Vehicle 別 true VOT** から確認。

##### 31.18.24.7 UXsim 通常経路選択を OD Reference に使う根拠

**320/320** で **shortest cost mismatch 0**。**評価 module 側に別ダイクストラ/NetworkX 最短経路を新設しない**（**production 内再計算もしない**）。

**各 unique OD:** 独立 Reference World → **Network 物理構造を新規 object で再構成** → Vehicle 1 台、**origin/destination**、departure **0**、**route 固定なし** → 完走後 **route・timestep・travel_time** 検証 → **OD minimum free-flow trip time** 保存。**real World の Node/Link/Vehicle を Reference へ共有しない**。

**検証済み UXsim 順序（代表 OD）:** T=0 終了で **wait**・generation queue・**route preference 更新**、T=1 で **最初の Link 進入**、instantaneous travel time ≈ **length/u**。

##### 31.18.24.8 OD Reference World（Route-Conditional との共通・相違）

**共通:** `create_analyzer=False`、`DELTAN=1`、`REACTION_TIME=real DELTAT`、`random_seed=0`、`hard_deterministic_mode=True`、表示/保存 off、logging interval **1**、Vehicle **1**、departure **0**、`single_trip`、信号待ちなし、order-control なし、capacity 非拘束、**Reference 専用 runner**、**file 出力なし**。

**Route-Conditional:** 実走行 Link 列を **直列化** → **`enforce_route`**

**OD Reference:** **Network 全体**を再構成 → **enforce_route 不使用** → **`route_search_all` + preference 更新が不可欠**（**§31.18.23.10 runner 再利用**。**runner へ方式分岐を増やさない**。差分は **World 構築**と **完走後検証**）。

**TMAX:** 全 Link **`length/u` 合計 + 余裕 + 60 s**（**600 s 固定は 6×6 検証 script の doc 根拠**。**巨大 network 一般化は初期 scope 外**）。

##### 31.18.24.9 route_choice_penalty と capacity_in == 0（現行適用範囲）

**主要設計論点ではない。** **現行 6×6 grid 前提**として記録する。

- **`route_choice_penalty`:** 経路コストは **`length/link.u` のみ**。現 grid では **0**。**非ゼロ導入時は OD Reference 定義を再検討**（**将来再検討**）。
- **`capacity_in == 0`:** 恒久通行禁止 Link は **今回の grid 前提に含めない**。**production へ先取り一般化しない**。**導入時は OD Reference 定義を再検討**（**将来再検討**）。

**初期 Network signature（§31.18.24.11）** では **`route_choice_penalty` と `capacity_in==0` を主要契約に含めない**（**§31.18.24 設計確定**）。

##### 31.18.24.10 Vehicle record・summary・counter 拡張（設計）

**新規保存（例）:** `origin_name`、`destination_name`、`od_reference_signature_digest`、`od_reference_route_audit_identity`、`od_reference_*`、`od_minimum_free_flow_*`、`od_based_*`、`weighted_od_based_*`、`detour_*`。

**property（Route-Conditional 明示）:** `route_conditional_minimum_trip_*`、`route_conditional_waiting_time_*`、`weighted_route_conditional_waiting_time` → **既存 field**。

**summary 追加:** `total/average_od_based_*`、`average_waiting_time_s`、`average_weighted_waiting_time`、`total/average_route_conditional_*`、`total/average_detour_*`。**既存 cumulative summary は Route-Conditional のまま**。

**counter 追加:** `unique_od_reference_count`、`od_reference_replay_run_count`、`od_reference_reuse_count`、audit/validation/negative 系。**正常時:** `od_reference_replay_run_count = unique_od_reference_count`、`od_reference_reuse_count = evaluated_vehicle_count - unique_od_reference_count`（**320 固定しない**。**FCFS 期待監査: unique 320、reuse 2680**）。

##### 31.18.24.11 OD Reference 共有 key と Network free-flow signature

**1 評価 = 1 `_EvaluationContext`**。**module global / World 属性 / persistent cache なし**。

**評価開始時に 1 回:** Network **free-flow signature**（**DELTAT**、Node **安定順序**、Link **安定順序**、start/end identity、**float(length)**、**float(link.u)** — **Link 名は signature に入れず audit identity 分離**）。

**同一 context 内 OD key:** **`(origin_name, destination_name)`**（**同一 real World 前提**）。**signature digest** を result に **1 回**保持。**Vehicle ごとに巨大 tuple を重複格納しない**。

##### 31.18.24.12 origin / destination 正本と公開 API

**正本:** **`Vehicle.orig` / `Vehicle.dest`**（**方式 A**）。**`mode=single_trip`**、有効 Node、origin≠dest、完走済み。**taxi・複数 destination は scope 外**。

**`evaluate_network_wide_waiting_time` 引数は増やさない**（**origin/destination 台帳は公開 API に要求しない**）。**`vehicle_plan_digest`** は **方式間同一 plan の監査**として **維持**。

##### 31.18.24.13 production 内で行わないこと（初期）

NetworkX/別ダイクストラ、OD route の **enforce_route**、global/persistent cache、並列化、taxi/複数 dest、**非ゼロ penalty・恒久禁止 Link の先取り一般化**、**600 s 超 OD の一般化**、**既存 field 削除・意味変更**。

##### 31.18.24.14 test 方針

**既存 51 test:** **`tests/test_network_wide_waiting_time_evaluation.py` は変更せず**回帰。

**新規:** `tests/test_network_wide_waiting_time_od_reference.py`（OD 共有/分離、恒等関係、AWT/AWWT/Route-Conditional/detour、評価間非持越し、小規模 runner vs **exec_simulation** 一致等）。**320 OD 全件は pytest に入れず validation script 回帰**。

##### 31.18.24.15 performance

Route-Conditional: **27 replay ≈24.21 s**（FCFS 3,000）。OD 追加: **unique OD 320 replay**（**3,000 回にしない**）。**並列化なし**。**OD Reference 時間**と **Route-Conditional Reference 時間**を **別計測**。

##### 31.18.24.16 FCFS 実装後の再算出（新 script・新 output）

**既存 FCFS Route-Conditional 検証 script は凍結**（**579.2676666666666 s を主指標と誤認しない**）。**主指標 AWT・AWWT 用の新 script と新 output directory** を **別途作成**。

**期待監査（timestep 再計算で確認）:** unique OD **320**、OD reuse **2680**、actual route **27/2973**、平均 OD min **105.576 s**、actual-route min 平均 **125.352 s**、平均 detour **19.776 s**、Route-Conditional AWT **579.2676666666666 s**、AWT **599.0436666666666 s**（**予測**）。

##### 31.18.24.17 変更予定 file と実装順序

1. **`uxsim/network_wide_waiting_time_evaluation.py`**
2. **`tests/test_network_wide_waiting_time_od_reference.py`**（新規）
3. **実装後:** 新 FCFS AWT 検証 script、メモ更新、commit 準備

**変更しない予定:** `uxsim.py`、`Utilities.py`、既存 **51 test file**、既存 FCFS Route-Conditional script、**320 OD script**、既存 research output。

##### 31.18.24.18 次の再開地点（歴史的記録）

**当時の次の直接作業:** **OD 間最短自由流 Reference・AWT・AWWT・Route-Conditional 明示名称・detour** を **production へ追加する**。

**当時の実装対象候補:** `uxsim/network_wide_waiting_time_evaluation.py`、`tests/test_network_wide_waiting_time_od_reference.py`（**既存 51 test 変更なし**）。

**完了後:** **§31.18.25** / **進捗 §21.9.14** を **優先**する。

**本節の位置付け:** **実装前設計の歴史**。**最新**は **§31.18.25**。**Route-Conditional production 完了**は **§31.18.23**。**進捗**は **§21.9.14**（**§21.9.13** は **320 OD 事前検証まで**）。

#### 31.18.25 OD間最短自由流Reference・AWT・AWWT production実装とFCFS 3,000台正式検証完了

**位置付け:** **`evaluate_network_wide_waiting_time`** に **OD 間最短自由流 Reference**、**主指標 AWT・AWWT**、**迂回**、**Route-Conditional 明示 property**、**Network free-flow signature**、**OD Reference counter** を **追加した production 実装**と、**専用 test**、**全回帰**、**FCFS 3,000 台正式算出**、**route_pref 原典確認**を **記録**する。**§31.18.24** は **実装前設計**、**本節**は **実装後・検証後**の **現行正本**である。

##### 31.18.25.1 production 変更概要

**更新 file:** `uxsim/network_wide_waiting_time_evaluation.py`

**変更規模（記録時点）:** **952 insertions**、**10 deletions**、**変更後 2,349 行**。

**維持:** 既存 **Route-Conditional**（実走行ルート基準）の **計算式と field**。次は **引き続き Route-Conditional 値**を表す。**名称・型・意味は変更していない**。

- `cumulative_waiting_time_timesteps`
- `cumulative_waiting_time_s`
- `weighted_cumulative_waiting_time`
- `average_cumulative_waiting_time_s`（summary：**Route-Conditional AWT** と **同値**。**主指標 AWT ではない**）
- `average_weighted_cumulative_waiting_time`（summary：**Route-Conditional AWWT** と **同値**）

**追加（代表）:** OD Reference、**od_based**、**detour**、**明示 property**、**Network signature digest**、**OD counter**、**負値停止**、**simulation object 非保持**。詳細は **§31.18.24** の設計と **本節以下**に **整合**。

##### 31.18.25.2 指標と表現（分解の言い方）

**Vehicle timestep 正本:**

```text
od_based_waiting_time_timesteps = actual_trip_timesteps - od_minimum_free_flow_trip_timesteps
route_conditional_waiting_time_timesteps = actual_trip_timesteps - actual_route_free_flow_trip_timesteps
detour_time_timesteps = actual_route_free_flow_trip_timesteps - od_minimum_free_flow_trip_timesteps
```

**恒等:** `od_based_waiting_time_timesteps = route_conditional_waiting_time_timesteps + detour_time_timesteps`

**主指標（production field）:**

- **AWT** = `average_waiting_time_s`（**OD 基準**）
- **AWWT** = `average_weighted_waiting_time`（**OD 基準**。**true_vot_per_second × 秒**。**3600 換算なし**）

**補助指標（property 経由で既存 cumulative と同値）:**

- **Route-Conditional AWT** = `route_conditional_average_waiting_time_s`
- **Route-Conditional AWWT** = `route_conditional_average_weighted_waiting_time`

**分解の正しい言い方:** **AWT を Route-Conditional AWT と Average Detour Time に分解する**。**「AWT と Route-Conditional AWT へ分解する」**という **誤表現は用いない**。

全体でも次を **成立**（秒・weighted は **§31.18.24** と同様の **tolerance** で **検証 script** が確認）:

```text
AWT = Route-Conditional AWT + Average Detour Time
AWWT = Route-Conditional AWWT + Average Weighted Detour Time
```

**正式確認:** **表示済み平均の足し算ではなく**、**Vehicle 別整数 timestep** および **weighted 合計**から **再構成**して **summary** と **一致**すること（**FCFS 検証 script**）。

##### 31.18.25.3 OD Reference production（要点）

**各 unique OD** について **実 World と独立した Reference World**。**Vehicle 1 台**、**departure timestep 0**、**specified_route なし**、**enforce_route なし**、**UXsim 通常経路選択**、**hard_deterministic_mode=True**、**混雑なし**、**信号・order-control なし**、**capacity 非拘束**、**実 World と同じ DELTAT**、**既存 Reference 専用 runner 再利用**。**World / Vehicle / Node / Link / Analyzer は正式結果に保持しない**。

**同一評価内共有 key:** `(origin_name, destination_name)`。**前回評価・module global・World 属性・persistent cache なし**。

##### 31.18.25.4 Network free-flow signature

評価開始時 **1 回**。**DELTAT**、**Node 安定順序と番号**、**Link 安定順序**、**start/end Node 番号**、**length**、**link.u**。**Link 名は物理 signature に含めず**、**監査 identity** で **分離**。**公開結果**には **SHA-256 digest** のみ。

##### 31.18.25.5 現行適用範囲（初期 production）

**single_trip**、有効な **`Vehicle.orig` / `Vehicle.dest`**、**origin ≠ destination**、**完走済み**、**static network**、**route_choice_penalty = 0**、**恒久的通行禁止 Link なし**（**`capacity_in == 0`**）、**正の有限** **length** と **link.u**。**`duo_update_time` = 600 秒は変更しない**。**OD Reference 旅行時間が 600 秒以上であることだけ**を理由に **停止しない**。**320 OD 検証**では **最大 145 秒**。**600 秒超 OD は未検証範囲**。

##### 31.18.25.6 新規 OD 専用 test

**file:** `tests/test_network_wide_waiting_time_od_reference.py`（**793 行**、**23 件**）。

**結果（記録時点）:** **23 passed**、**約 21.52 s**。

**初回不合格 2 件の原因と修正（test のみ）:** **Link 作成後**に **`capacity_in = 0`** としたため **`capacity_in_remain` 等**が **再初期化されず**、**起点待ちが発生しなかった**。**`addLink` 呼出し時**に **`capacity_in=0.0`** と **user_function** を **渡す**よう **test helper を修正**。**production は変更していない**。**修正後 23 件全合格**。

**確認内容（代表）:** detour 0 / 正、**同一 OD 共有**、**異なる OD**、**cohort**、**AWT・AWWT** と **Route-Conditional**、**恒等関係**（Vehicle・全体・cohort・weighted）、**validation 異常系**、`specified_route` なし・**`enforce_route` 非使用**（**OD World**）、**runner と `exec_simulation` 一致**（**twin World**）、**signature digest**、**評価間非持越し**、**real World 非変更・再 simulation なし**、**file 出力なし**、**simulation object 非保持**、**true VOT = 0**、**既存 field の Route-Conditional 維持**。

##### 31.18.25.7 既存回帰

**`tests/test_network_wide_waiting_time_evaluation.py`:** **未変更**。**51 passed**、**約 20.05 s**。**合計 pytest 74 件合格**（**51 + 23**）。

**CASE 1〜8 validation:** **All cases passed.**

**320 OD validation:** **320/320** shortest cost match、**mismatch 0**、route identity **320/320**、Reference travel time **320/320**、**loop 0**、同率最短 **37/37** 時間一致、**All 320 OD pairs passed.**

**production 変更後の 320 OD 出力:** 旧結果は **`research_outputs/trial/validate_uxsim_3000_vehicle_od_minimum_free_flow_reference_route_choice_before_awt_production`** へ **退避**。**新結果**は **元の directory 名**へ **出力**。

##### 31.18.25.8 FCFS 3,000 台 AWT・AWWT 検証 script

**file:** `research_scripts/run_fcfs_6x6_grid_3000_vehicle_awt_awwt_od_reference_validation.py`

**位置付け:** 更新後 **production** で **同一 FCFS 3,000 台 World** の **主指標・Route-Conditional・迂回**を **正式算出**。**既存 Route-Conditional 検証 script** と **既存 output** は **変更しない**。

**static validation:** **passed**

**実行例:** `caffeinate -i python research_scripts/run_fcfs_6x6_grid_3000_vehicle_awt_awwt_od_reference_validation.py`

**正常終了（記録時点）:** **済**

##### 31.18.25.9 FCFS 3,000 台正式結果（主・補助・迂回）

**主指標:**

- **AWT:** **599.0436666666667 s**（`average_waiting_time_s`）
- **AWWT:** **571.69001350099**（`average_weighted_waiting_time`）

**補助指標:**

- **Route-Conditional AWT:** **579.2676666666666 s**（`route_conditional_average_waiting_time_s`）
- **Route-Conditional AWWT:** **553.3012723371289**（`route_conditional_average_weighted_waiting_time`）

**迂回:**

- **Average Detour Time:** **19.776 s**（`average_detour_time_s`）
- **Average Weighted Detour Time:** **18.388741163860672**（`average_weighted_detour_time`）

**Reference 平均:**

- **Average OD minimum free-flow trip time:** **105.576 s**
- **Average actual-route free-flow trip time:** **125.352 s**

**恒等（表示差を除き Vehicle・全体・cohort・weighted で確認）:**

```text
599.0436666666667 = 579.2676666666666 + 19.776
571.69001350099 = 553.3012723371289 + 18.388741163860672
```

##### 31.18.25.10 Reference 共有（counter）

**OD Reference:** **unique 320**、**replay 320**、**reuse 2,680**

**Route-Conditional（actual-route physical key）:** **unique 27**、**replay 27**、**reuse 2,973**

**注:** **27** は **地理的に異なるルート本数ではない**。**DELTAT** と **実走行 Link 列の length・link.u・順序**が同じ **physical_route_key** の **固有数**。**Link 名**は **physical_route_key に含めず** **audit identity** で保持。**異なる OD** でも **同一 physical 列**なら **Route-Conditional Reference を共有**。**OD Reference** は **(origin, destination)** 単位で **共有**。

##### 31.18.25.11 performance（記録時点）

**FCFS simulation:** **約 6.446697834064253 s**

**production evaluation:** **約 53.871755542000756 s**（**Route-Conditional のみ** **約 24.21 s** 時と比べ **OD Reference 320 回追加**）

**script total:** **約 117.55838270799723 s**

**初回 production:** **並列化なし**。

##### 31.18.25.12 正式 output

**directory:** `research_outputs/trial/fcfs_6x6_grid_3000_vehicle_awt_awwt_od_reference_validation_departure_999_seed_0_demand_seed_42_vot_seed_1_cohort_seed_3`

**file:** `manifest.json`、`run_summary.txt`、`network_wide_waiting_time_vehicles.csv`、`network_wide_waiting_time_cohorts.csv`、`network_wide_waiting_time_summary.json`、`vehicle_vot_and_cohort.csv`、`vehicle_plan_audit.json`

**確認（要点）:** evaluation **completed**、**full trip**、**traffic clearance**、**Vehicle rows 3,000**、**cohort rows 2**、**overall / cohort / weighted identity**、**7 file すべて存在**

**manifest 表示用 key（例）:** `AWT_s`、`AWWT`、`route_conditional_AWT_s`、`route_conditional_AWWT`、`average_detour_time_s`、`average_weighted_detour_time`

**production summary 正式 field（対応）:** `average_waiting_time_s`、`average_weighted_waiting_time`、`route_conditional_average_waiting_time_s`、`route_conditional_average_weighted_waiting_time`、`average_detour_time_s`、`average_weighted_detour_time`

##### 31.18.25.13 route_pref 原典確認（実 World）

**誤説明の訂正:** Vehicle ごとに **600 秒ごとに全体ルートを固定する**わけではない。

**World デフォルト（本 FCFS 検証で明示変更しない）:**

- `duo_update_time` = **600 s**
- `duo_update_weight` = **0.5**
- `route_choice_update_gradual` = **False**
- `hard_deterministic_mode` = **False**

**`RouteChoice.route_pref` の形:** **第 1 軸 = 目的地 Node**、**第 2 軸 = Network 内の Link**（**目的地ごとに各 Link の選好**）。**車両**は **`dest.id` に対応する行**を参照。**交差点**では **そのノードから出る Link** の **選好だけ**を使う。**`hard_deterministic_mode=False`** では **選好比率に応じた確率選択**。**`True`** では **最大選好の Link**。

##### 31.18.25.14 route_pref の更新（600 秒ごとの `route_search_all`）

**`route_search_all`:** 各 Link の **instantaneous travel time** から **全 Node 間の最短方向**を計算。**特定 Vehicle の目的地だけ**ではない。**T = 300** 出発の Vehicle でも **T = 0** に計算された **全 Node 間情報**を **利用し得る**。

**`homogeneous_DUO_update`:** 目的地 **Node ごと**、**Link ごと**に、**最短方向 mask** を **`route_pref` へ反映**。

**`route_choice_update_gradual=False` のとき:** `weight0 = DUO_UPDATE_WEIGHT = 0.5`。

```text
route_pref = old route_pref * (1 - weight) + weight * current_shortest_direction_mask
```

**初回**は **旧値が空**のため **weight 相当 1** で **現在の最短方向がそのまま入る**。**以降**は **旧値の半分**と **今回最短の半分**。**以前最短と今回最短の両方に正の選好が残り得る**。

##### 31.18.25.15 route_pref の情報数（本 Network）

**Node 60**、**Link 168**、**外部 24**、**内部十字路 36**。

**実質的な選好パラメータ数（origin==destination を除く）:** **24 × 59 × 1 + 36 × 59 × 4 = 168 × 59 = 9,912**

**コード上の `route_pref` 配列:** **60 × 168 = 10,080 要素**。**差 168** は **目的地 = 現在 Node** の **行**に対応し、**通常の次 Link 選択では使わない**と理解する。**「各 Node が 168 Link と接続」**の意味ではない。

##### 31.18.25.16 本評価との関係

**production 評価**と **FCFS 検証**では **`route_pref`・600 秒更新・確率的 Link 選択を変更していない**。**同一実 World 結果**に対し **AWT を分解**して評価した。

```text
AWT = Route-Conditional AWT + Average Detour Time
```

**経路選択条件の変更**による交通結果の差と、**評価指標の変更**による差を **混同しない**。**経路更新間隔の感度分析**は **実行時間短縮後の別作業**。

##### 31.18.25.17 未実装事項

**TVT-MP 3,000 台の AWT・AWWT 正式算出**（**完了・§31.20**）、**signalized UXsim**、**BATCH**、**4 方式比較**、**経路更新間隔感度**、**route_pref 感度**、**production 最適化**、**並列化**、**persistent cache**、**package 公開**、**Analyzer 呼出し口**、**taxi**、**複数 destination**、**非ゼロ route_choice_penalty 一般化**、**通行禁止 Link 一般化** 等。

##### 31.18.25.18 次の再開地点（メモ更新直後）

**利用者 Terminal:** **`py_compile`**、**新規 23 test**、**既存 51 test**、**CASE 1〜8**、**320 OD validation**、**FCFS 3,000 台 AWT・AWWT 正式結果確認**、**git diff / add / commit**（**別指示で push**。**commit 名に document を含む**）。

**最新正本（§31.18.25 節末・歴史）:** **§31.19**（snapshot 受入れ）、**§31.20**（**TVT-MP 主指標正式結果**）。**OD 基準 AWT・AWWT production・FCFS 正式算出**は **本 §31.18.25**。**進捗**は **§21.9.16**（**§21.9.15**・**§21.9.14** は **歴史**）。

### 31.19 baseline・Candidate共通snapshot production最適化と3,000台full-completion完全一致検証

**執筆日:** 2026-11-08

**検索語:** baseline・Candidate共通snapshot、共有dumps、serialize_baseline_real_world_snapshot、build_baseline_fork_from_serialized_world、serialized_real_world_snapshot、§29、Candidate独立性、T=0〜199診断、A/B、35.6%短縮、47.39%短縮、816取引、4298取引、full-completion、formal_production_acceptance_ready、777 test、weakref、18時間、9時間半。

##### 31.19.1 位置付け（§29との関係）

**§29** は **Candidate 集合内**で **同一 real World を FIFO True Candidate ごとに dumps していた重複**を除いた **第1段階**である。

| 段階 | dumps（real World） | loads |
|------|---------------------|-------|
| §29 前 | Candidate ごとに dumps | Candidate ごとに loads |
| §29 後 | Candidate **集合**ごとに dumps **1 回** | Candidate ごとに loads **1 回**（**独立 World**） |
| **本 §31.19 前** | **baseline dumps 1 回** + **Candidate 集合 dumps 1 回** | baseline loads **1 回** + Candidate ごとに loads |
| **本 §31.19 後** | **baseline・Candidate 共通 dumps 1 回** | baseline loads **1 回** + Candidate ごとに loads |

**Candidate 間独立性**（§29 以降の契約）は **維持**する。**正式 driver 経路**では **baseline 由来の snapshot bytes** を Candidate 側でも使い、**Candidate 集合 module による 2 回目の dumps は行わない**。**§29 の実装を失敗時 fallback として残したわけではない**。

単独 API **`serialize_tvt_mp_candidate_real_world_snapshot`**（`order_control_tvt_mp_candidate_local_state`）は **後方互換 test 等**のため **残す**。**正式 driver 経路では使用しない**。

##### 31.19.2 非技術的な最適化の説明

**同一 real timestep** の **同一交通状態**を、従来は次の **2 用途**で **別々に保存**していた。

1. **通常順位のまま** Network 全体を進める **baseline 予測**
2. **順位を変更した Candidate** の **局所仮想予測**

**変更後:**

1. **baseline 準備時**に交通状態を **1 回だけ**保存（**immutable な snapshot bytes**）
2. **baseline 予測**はその bytes から **全体 World** を復元
3. **Candidate 予測**も **同じ bytes** から **Candidate ごとに独立 World** を復元し、**対象 Node の順位を Candidate 順位へ変更**して **局所仮想計算**
4. **次の real timestep** へ **bytes を持ち越さない**

**共有するのは bytes のみ**。**共有しない:** baseline World、Candidate local World、Node、Link、Vehicle、registry、mutable な仮想計算状態。

##### 31.19.3 production 変更（要点）

**変更 module:**

- `uxsim/order_control_baseline_driver.py`
- `uxsim/order_control_tvt_mp_local_virtual_calculation_set.py`
- `uxsim/order_control_tvt_mp_candidate_local_state.py`（**docstring・単独 API**。**正式 driver は 2 回目 dumps なし**）

**明示的 helper・結果 field（実装原文どおり）:**

- `serialize_baseline_real_world_snapshot(real_W) -> bytes`
- `build_baseline_fork_from_serialized_world(real_W, serialized_real_world_snapshot) -> World`
- `OrderControlBaselineForkResult.serialized_real_world_snapshot: bytes | None`（`repr=False`）

**契約:**

- baseline 準備で **dumps 1 回**、**同じ bytes** から baseline fork を **loads 復元**（**正式 driver で `World.copy` は使用しない**。`World.copy` **API 自体は未変更**）
- bytes を **baseline 結果の連鎖**で Candidate 集合へ **明示受渡し**
- Candidate 集合側で **新しい dumps なし**。**不足・空 bytes・stale timestep** は **停止**。**黙って再 serialize する fallback なし**
- **module global cache なし**、**World 属性 cache なし**、**persistent cache なし**、**timestep 間持越しなし**

##### 31.19.4 snapshot 取得時点と正本

**snapshot** は **real timestep の TVT-MP driver 開始後**、次 **より前**に取得する。

- 当該 timestep の **新しい未確定 Visit 登録**
- **既着未確定 Visit** の確定
- **先頭非参加 Visit** の確定

**取得前の主な処理:** driver 開始 timestep の記録、対象 Node の rank state 未作成なら **空 rank state** 作成。

**取得後**、実 World の **交通状態・時刻・Vehicle 位置・Link 状態・traffic RNG・order-control RNG** は、**Candidate 側が bytes を受け取るまで** **変更されない**（**主に rank ledger が変わる**）。

**正本:**

- **Candidate binding 順位:** 後段から渡される **`binding rank sequence`**
- **baseline:** baseline collector、baseline fork result
- **Candidate 復元 World 内の古い rank ledger** を **新しい正本として使わない**

##### 31.19.5 変更していない研究条件

baseline horizon **30**、Candidate Visit 上限 **10**、decision window **6**（production `_DECISION_WINDOW_STEPS`）、Vehicle 数・Network・plan・参加・非参加集合・各 seed・VOT・route choice・RNG・Candidate 形成以降の **FIFO・経済・選択・payment・rank・passage・audit・full completion・traffic clearance** 等、**§31.1 full-completion 条件**と **§29 benchmark 条件**の **研究契約**（**本最適化は実装経路のみ**）。

##### 31.19.6 約18時間 trial と T=0〜199 原因確定

**保存済み旧 full-completion**（§31.1）: `exec_simulation` **65093.892005 s**、wall-clock **約 18 h 5 min**、`final World.T` **2035**、**約 31.99 s / real timestep**。**macOS sample** で **`_pickle.load` と GC** が主負荷（**deadlock ではない**）。**当時は反復経路未判定**（§31.15）。

**診断 script:** `research_scripts/diagnose_tvt_mp_6x6_grid_3000_vehicle_performance_first_200_timesteps.py`（**T=0〜199**、production **未変更** wrapper）。

| 項目 | 秒 |
|------|-----|
| simulation loop | 707.807 |
| driver total | 707.086 |
| baseline prepare（**内訳 World.copy 200 回**） | 326.042（copy **326.039**） |
| baseline forward | 14.950 |
| Candidate serialize **157 回** | 273.654 |
| Candidate loads **834 回** | 86.391 |
| Candidate local calculation 全体 | 364.734 |
| audit wrapper | 0.018 |

**結論:** 最初の 200 timestep の **約 97%** が **World 全体の保存・複製・復元**。**baseline forward 自体 ~15 s**。**局所仮想交通計算は主因ではない**。**serialized bytes 平均 ~38.1 MB、最大 ~46.7 MB**。**T=150〜199** で driver **~300 s**、平均 **~44.2 MB**。**登録 Visit 0 は 200 回中 2 回**のみ（copy 前スキップは **本条件では主短縮策ではない**）。

##### 31.19.7 production 前 A/B（T=0〜299）

**diagnostic:** `diagnostics/order_control/tvt_mp_baseline_candidate_shared_snapshot_ab.py`

- **方式 A:** baseline dumps + Candidate 集合 dumps + Candidate loads
- **方式 B:** **共通 dumps 1 回**、baseline loads + Candidate loads、**Candidate 専用 dumps 0**

**Round 1:** A **1643.501 s** → B **1063.882 s**。**Round 2:** B **1081.948 s** → A **1690.198 s**。**平均短縮 ~593.93 s（~35.6%、~1.55×）**。**transactions 816**、Candidate loads **2132**、B で **shared bytes reuse 268**、**Candidate 専用 serialize 0**。**全 run・全 round 完全一致**（`first difference` **なし**）。

**A/B 初回失敗（diagnostic のみ）:** `A Candidate local World is the baseline fork World`。**id() 再利用誤判定**。**weakref 比較へ修正**。**production 欠陥ではない**。

##### 31.19.8 関連 test 横断監査（777 件）

production 方式変更後に古くなった前提（**World.copy patch**、**集合 module 旧 serialize**、**helper identity**、**invalid 入力で helper 先行停止**、**fork result field 契約**）を **一括監査・更新**。**test を通すため production を旧方式へ戻していない**。**World 独立性・real World 不変・RNG・順位・payment・passage 検査を維持**。

| file（代表） | 件数 |
|--------------|-----:|
| tests_order_control_baseline_driver.py | 74 |
| tests_order_control_tvt_mp_local_virtual_calculation_set.py | 44 |
| tests_order_control_baseline_downstream_boundary_driver.py | 15 |
| tests_order_control_tvt_baseline_driver_registration.py | 35 |
| tests_order_control_tvt_baseline_fork_alignment.py | 25 |
| tests_order_control_tvt_baseline_alignment.py | 25 |
| tests_order_control_tvt_mp_evaluation_end.py | 38 |
| tests_order_control_tvt_mp_physical_transfer.py | 82 |
| その他関連（driver・atomic・final・payment 等） | 残り |
| **合計** | **777** |

##### 31.19.9 T=0〜299 production 回帰

**script:** `research_scripts/run_tvt_mp_6x6_grid_3000_vehicle_200m_60kph_eval_300_timestep_baseline_candidate_shared_snapshot_validation.py`

**結果:** exec **1021.933 s**（§29 最適化後 **~1637.95 s** から **~37.6% 短縮**）、**transactions 816**、`final World.T` **300**、研究 CSV **scenario_name 以外完全一致**。validation script の **REFERENCE 名全文検索誤判定**・**Python 3.13 sys.modules 登録不足**は **script 側修正**（**simulation / production 問題ではない**）。

##### 31.19.10 3,000 台 nonparticipating 20% full-completion 完全一致

**新 validation script:** `research_scripts/run_tvt_mp_6x6_grid_3000_vehicle_nonparticipating_20_full_completion_audit_baseline_candidate_shared_snapshot_validation.py`

**Reference:** `research_outputs/trial/tvt_mp_6x6_grid_3000_vehicle_nonparticipating_20_full_completion_audit_candidate_limit_10_seed_0_vot_seed_1_nonparticipation_seed_3`

**新 output:** `..._baseline_candidate_shared_snapshot_validation_..._nonparticipation_seed_3`

**条件:** §31.1 と同一（**3,000 台・20%・T=0〜999 departure・full completion・audit** 等）。**完走・traffic clearance**。`final World.T` **2035**、evaluation end **2034**。**transactions 4298**、**Visits 11871**、**FIFO violation 0**。

**比較:** 研究 CSV 5（**scenario_name 除外**）、監査 CSV 2、**vehicle_vot.csv** **全列完全一致**。**manifest 研究結果 key 完全一致**（**`production_unchanged_by_script`**、**`fcfs_pretrial_completion_timestep_not_assumed`（2296）**、**`formal_output_file_names`** を **比較対象に含める**）。**`full_completion_reference_match: true`**、**`formal_production_acceptance_ready: true`**。**first difference なし**。

**除外（比較対象外）:** scenario_name、timing、output path/bytes、CSV SHA-256、**本 run 専用 snapshot 有効 flag**、AWT・AWWT 未比較注記。**`shared_serialization_production_is_active`** は **Reference に存在する場合のみ**従来どおり比較。

##### 31.19.11 性能（参考）と正式受入れ

| | 旧 Reference | 新 run |
|--|--:|--:|
| exec_simulation (s) | 65093.892 | 34245.226 |
| wall-clock | ~18 h 5 min | ~9 h 31 min |
| speedup | — | **~1.901×** |
| runtime reduction | — | **~47.39%** |
| 平均 s / timestep（2035 除算） | ~31.99 | **~16.83** |

**性能は受入れ条件ではない**。**受入れ条件**は **保存済み研究結果との完全一致**。

**正式採用してよい**（根拠）: A/B 両順序一致、関連 **777 test**、T=0〜299 一致、full-completion で **研究 CSV 5 件・監査 CSV 2 件・VOT 台帳・manifest 研究結果 key** が **完全一致**（**first difference なし**）、**正式出力 10 ファイル**に加えて **比較結果 JSON・txt** を生成したが **run_summary.txt 全体の一致は受入れ条件ではない**、**研究結果を変えず重複保存を除いた実装最適化**であること。

##### 31.19.12 AWT・AWWT

保存済み **~18 h trial の正式 10 file** に **OD 基準 AWT・AWWT 出力はない**。**本 Reference 比較では AWT・AWWT・Route-Conditional・detour の一致を主張しない**。交通・取引・Visit・順位・payment・passage・Vehicle・最終時刻の **完全一致は確認済み**。

**次工程（§31.19 執筆時点・歴史）:** 高速化後 World から **TVT-MP AWT・AWWT 正式算出**。**TVT-MP 算出完了**は **§31.20**。**signalized UXsim 算出完了**は **§31.21**。**script** `run_tvt_mp_6x6_grid_3000_vehicle_awt_awwt_od_reference_validation.py` / `run_signalized_uxsim_6x6_grid_3000_vehicle_awt_awwt_od_reference_validation.py`。**次**は **VOT 五分位・取引経験別分析**（**§31.21.17**）。

##### 31.19.13 残る高速化候補（本最適化と混在させない）

1. snapshot から **仮想計算に不要な過去ログ・履歴**の安全除外
2. Candidate **全 World 復元**の **局所状態への縮小**
3. **ログ・履歴**による bytes 増加抑制
4. Candidate なし時の省略
5. baseline **安全な早期終了**
6. **GC** 確認
7. **並列化**

**優先調査候補:** 仮想計算で使わない過去記録の **結果不変**除外。**別作業**・**小規模 A/B**・**T=0〜299**・**必要なら full-completion 一致**を要求。

**歴史的 diagnostic:** `diagnostics/order_control/tvt_mp_candidate_shared_serialization_ab.py` は **正式 Candidate 集合が baseline snapshot 必須**へ変わったため **現 production で再実行時は更新が必要**（**過去診断結果は歴史として有効**）。

##### 31.19.14 主要 file・失敗履歴

**production・test・新 diagnostic・新 validation** は **§31.19 執筆時点の workspace 変更一覧**（**commit 前**）。**production 欠陥として確認されたもの: なし**。**diagnostic:** weakref 修正。**test:** 横断監査・一括修正（**初期の個別修正ループは終了**）。**validation script:** REFERENCE 名検査、sys.modules、削除禁止 AST、manifest key 除外の誤り、等。

##### 31.19.15 次の再開地点

**当時の performance・TVT-MP snapshot 受入れ正本: 本 §31.19**（**進捗 §21.9.15 は歴史**）。

**最新 signalized UXsim 主指標正式結果正本: §31.21**。**最新進捗再開地点: §21.9.17**。**TVT-MP 主指標正本: §31.20**（**§21.9.16 は歴史**）。

**§31.18.25** は **評価関数・FCFS 正式算出**の **技術正本**。**§31.15** は **約 18 h 未解決時点**の **歴史**。**§29** は **Candidate 集合内共有直列化**の **歴史正本**。

### 31.20 TVT-MP 3,000台OD基準AWT・AWWT正式算出とFCFS比較

**執筆日:** 2026-11-09

**検索語:** TVT-MP AWT、AWWT、run_tvt_mp_6x6_grid_3000_vehicle_awt_awwt_od_reference_validation、458.569、599.043、FCFS比較、AWWT改善率、VOT五分位、signalized UXsim、59 0 59 0、full-completion Reference match、ef8f514d。

##### 31.20.1 位置付け

高速化後 **TVT-MP production**（**§31.19**）で完走した **3,000 台・nonparticipating 20%・full-completion** の **実 World** に、**§31.18.25** の **`evaluate_network_wide_waiting_time`** を **完走直後 1 回**接続し、**OD 基準 AWT・AWWT** および **Route-Conditional**・**detour**・**cohort 別**・**Vehicle 別**を **正式算出・保存**した。**評価関数は実 World を再 simulation せず読み取るのみ**。**method_name** は **`tvt_mp`**。**AWT・AWWT 出力は旧 full-completion Reference に無い**ため **Reference 比較対象外**。**交通・TVT-MP 既存 10 file** は **保存 Reference と完全一致**（**本節 §31.20.11**）。

##### 31.20.2 script・出力

**script:** `research_scripts/run_tvt_mp_6x6_grid_3000_vehicle_awt_awwt_od_reference_validation.py`

**output:** `research_outputs/trial/tvt_mp_6x6_grid_3000_vehicle_awt_awwt_od_reference_validation_departure_999_seed_0_demand_seed_42_vot_seed_1_nonparticipation_seed_3`

**追加正式評価 file（FCFS validation と同名・同 schema）:**

- `network_wide_waiting_time_vehicles.csv`
- `network_wide_waiting_time_cohorts.csv`
- `network_wide_waiting_time_summary.json`

**維持:** TVT-MP **正式 10 file**（研究 5・監査 2・`vehicle_vot.csv`・`manifest.json`・`run_summary.txt`）および **Reference 比較 JSON・txt**（**run_summary.txt 全体一致は受入れ条件ではない**）。

##### 31.20.3 実行条件（交通・TVT-MP）

6×6 grid、**3,000 台**、departure **T=0〜999**、traffic seed **0**、demand seed **42**、VOT seed **1**、nonparticipation seed **3**、参加 **2,400**・非参加 **600**、baseline horizon **30**、Candidate 上限 **10**、decision window **6**、clearance **1**、内部 **36 Node**、free route choice、full completion、traffic clearance、full-run audit、**baseline・Candidate 共通 snapshot** 最適化。**final World.T 2035**、**evaluation end 2034**。

##### 31.20.4 評価入力

| 項目 | 内容 |
|------|------|
| evaluated_vehicle_names | Vehicle plan 順 **3,000**（**未完走 0**） |
| true_vot | `VehicleVotRecord.true_vot_per_second` |
| evaluation_cohort | `tvt_participating_cohort` **2,400** / `tvt_nonparticipating_cohort` **600** |
| method_specific_participation_status | `participating` **2,400** / `nonparticipating` **600**（**cohort と field・意味を混同しない**。集合は同一） |
| vehicle_plan_digest | plan audit **`vehicle_plan_sha256`** |
| comparison_metadata | scenario、seeds、horizon、cohort 数、**final_world_t**、**full_completion**、**traffic_clearance** 等 |

##### 31.20.5 時刻・経路の取得

**別台帳は渡さない。**完走 **実 World** の Vehicle から **出発・到着・actual travel time・OD・traveled route** を取得。**各 Node 到着・通過時刻を AWT 用に新規保存しない**。**Route-Conditional** と **detour** は **`traveled_route`** 由来。

##### 31.20.6 TVT-MP 全体結果（3,000 台）

| 指標 | 値 |
|------|--------:|
| **OD 基準 AWT** | **458.56966666666665** |
| **OD 基準 AWWT** | **440.37078581524503** |
| Route-Conditional AWT | 445.52166666666665 |
| Route-Conditional AWWT | 429.6243885615386 |
| Average Detour Time | 13.048 |
| VOT-weighted Average Detour Time | 10.746397253706345 |

**単位:** **AWT**、**Route-Conditional AWT**、**Average Detour Time** の単位は **秒 (s)**。**AWWT**、**Route-Conditional AWWT**、**VOT-weighted Average Detour Time** は **秒ではない**。各 Vehicle の **待ち時間 (s) × true_vot_per_second（価値/s）** を **Vehicle 数で平均**した **現行 production の加重平均**（**AWWT を秒と表記しない**。**AWWT 定義・計算式は変更しない**）。

**合計:** total OD-based waiting **1,375,709 s**、weighted OD **1,321,112.357445735**、total Route-Conditional **1,336,565 s**、weighted Route-Conditional **1,288,873.1656846157**、total detour **39,144 s**、weighted detour **32,239.191761119033**。

##### 31.20.7 cohort 別

**tvt_participating_cohort（2,400）:** AWT **461.0229166666667 s**、AWWT **453.38712606333263**、Route-Conditional AWT **447.91291666666666 s**、Route-Conditional AWWT **442.4582782994069**、detour avg **13.11 s**、weighted detour avg **10.928847763925901**（**§31.20.6 単位注記**）。

**tvt_nonparticipating_cohort（600）:** AWT **448.75666666666666 s**、AWWT **388.3054248228945**、Route-Conditional AWT **435.95666666666665 s**、Route-Conditional AWWT **378.2888296100665**、detour avg **12.8 s**、weighted detour avg **10.016595212828127**（**§31.20.6 単位注記**）。

##### 31.20.8 評価監査（要点）

evaluated **3,000**、incomplete **0**、unique OD Reference **320** / replay **320** / reuse **2,680**、unique physical route **22** / Route-Conditional replay **22** / reuse **2,978**、**network_free_flow_signature_digest** `ef8f514d49fed66361cda58721e49870c941c223e68127cda1737a1d1a8df439`。**trip = arrival − departure**、**travel time = timestep × DELTAT**、待ち時間・detour **非負**、**OD = Route-Conditional + detour**（加重含む）、**summary と Vehicle・cohort 再集計一致**。

##### 31.20.9 性能（参考）

| 項目 | 秒 |
|------|---:|
| exec_simulation | 34,757.753409 |
| network-wide waiting-time evaluation | 39.787578 |
| AWT・AWWT 出力書出し | 0.070933 |
| final script total | 約 34,819.611082 |

**39.8 s** は **約 9.5 h 交通 simulation 終了後**の **集計のみ**。**exec_simulation に含めない**。

##### 31.20.10 FCFS 比較（同一 plan・seed・cohort・評価関数）

**FCFS 正式値の正本:** **§31.18.25**・`run_fcfs_6x6_grid_3000_vehicle_awt_awwt_od_reference_validation.py`。

| 指標 | FCFS | TVT-MP | 差 (TVT−FCFS) | TVT 削減率 |
|------|-----:|-------:|--------------:|-----------:|
| OD AWT | 599.0436666666667 | 458.56966666666665 | −140.474 | **約 23.4497%** |
| OD AWWT | 571.69001350099 | 440.37078581524503 | −131.319 | **約 22.9704%** |
| Route-Conditional AWT | 579.2676666666666 | 445.52166666666665 | — | **約 23.0888%** |
| Route-Conditional AWWT | 553.3012723371289 | 429.6243885615386 | — | **約 22.3525%** |
| Average Detour | 19.776 | 13.048 | — | **約 34.0210%** |
| Weighted Detour | 18.388741163860672 | 10.746397253706345 | — | **約 41.5599%** |

**表の単位:** **AWT**・**Route-Conditional AWT**・**Average Detour** 行は **秒**。**AWWT**・**Route-Conditional AWWT**・**Weighted Detour** 行は **VOT 加重平均**（**秒ではない**。§31.20.6 と同じ）。

**参加 cohort（2,400）:** AWT 削減 **約 23.8293%**（605.25 s → 461.023 s）、AWWT **約 22.9920%**（588.753 → 453.387）。

**非参加 cohort（600）:** AWT **約 21.8491%**（574.218 s → 448.757 s）、AWWT **約 22.8691%**（503.437 → 388.305）。

##### 31.20.11 full-completion Reference 一致

**Reference:** `.../tvt_mp_6x6_grid_3000_vehicle_nonparticipating_20_full_completion_audit_candidate_limit_10_seed_0_vot_seed_1_nonparticipation_seed_3`

**transactions 4,298**、**Visits 11,871**、**FIFO 0**、研究 CSV 5・監査 2・**vehicle_vot.csv**・manifest 研究 key **完全一致**、**first difference なし**、**`full_completion_reference_match: true`**。**AWT・AWWT 追加接続後も TVT-MP 研究・監査結果は不変**。

##### 31.20.12 研究上の未解決点（AWT と AWWT 改善率）

**期待:** 高 VOT 車が TVT 取引で相対的に大きく短縮するなら、**AWWT 改善率 > AWT 改善率** の **可能性**。

**観測（全体）:** AWT **約 23.45%**、AWWT **約 22.97%**（**AWWT は AWT を上回らない**）。**参加 cohort** も AWT **約 23.83%**、AWWT **約 22.99%**（**期待と逆方向**）。差は **現時点では小さい**が **VOT 選別効果が集計で確認できていない**。

**現時点で断定しない:** TVT-MP 制度失敗、high VOT 非優先、payment 誤り、seller 負担、production 欠陥等。**原因分析前に設計変更しない**。

##### 31.20.13 次の VOT 五分位・取引経験別分析

**signalized UXsim 正式 simulation の後**、Vehicle 別 **FCFS OD waiting − TVT-MP OD waiting** を区分集計。

**区分:** 全体、participating、buyer 経験、seller 経験、双方、buyer のみ、seller のみ、**取引未経験**（buyer_count=0 かつ seller_count=0）。**buyer/seller は重複許容と排他的の両方**。

**各区分:** true VOT 五分位、台数、平均 VOT、平均 FCFS/TVT-MP waiting、平均短縮、短縮・悪化割合、VOT と短縮の相関、buyer/seller 回数、OD、経路、detour、必要なら payment・補償。

**切り分け候補:** 高 VOT 優先不足、seller 負担、両経験の相殺、OD・経路・detour 差、取引機会偏り、高 VOT の元々混雑の少ない OD 偏り、**AWWT 分母が Vehicle 数である現行定義の集計上の意味**（**定義変更の提案ではない**）。

##### 31.20.14 signalized UXsim の順序（次工程前提・script 未着手）

**歴史（2026-11-09 追記）:** 本小節は **signalized UXsim 着手前**の **作業順・信号前提**を記録した。**正式算出完了**・**3 方式暫定比較**・**分布分析**の **現行正本**は **§31.21**。**進捗**は **§21.9.17**。

1. 本メモ更新
2. **signalized UXsim** 3,000 台正式 simulation 設計・実行
3. 同評価関数（**`method_name=signalized_uxsim`**、**method-specific participation status なし**）
4. **§31.20.13** の TVT-MP 分析
5. 原因確認後のみ設計変更要否
6. **FCFS・signalized UXsim・TVT-MP 3 方式比較**

**信号正本（記録のみ・今回 script 変更なし）:**

**正式 `signal_setting`（3 方式比較で使用）:** **`[59, 0, 59, 0]`** のみ。

**API 設定上の cycle length:** `sum(signal_setting) = 59+0+59+0 = **118**` timestep。

**staggered offset（UXsim 既存式）:**
`signal_offset = ((row + column) % 4) × (sum(signal_setting) / 4)`
→ `sum(signal_setting)/4 = 118/4 = **29.5**` timestep（**実効時系列の合計 122 ではなく、API 合計 118 を offset 計算に使用**。間隔は **30.5 ではなく 29.5 timestep**）。

**offset 値（`(row+column) % 4` により規則的。ランダムではない）:** **0**、**29.5**、**59**、**88.5** timestep。隣接交差点は周期上 **29.5 timestep** ずつ位相がずれる。

**API 設定と実効 transfer 時系列の区別:** 設定 **59** → 実効 **青 60** timestep。設定 **0** → 実効 **全赤相当 1** timestep。実効現示は **青 60 → 全赤 1 → 青 60 → 全赤 1**（実効合計 **122** timestep 相当）。

**phase・signal_group:** **phase 0** 東西青（通行 Link **`signal_group` 0**）、**phase 1** Link 割当なし・全赤相当、**phase 2** 南北青（**`signal_group` 2**）、**phase 3** Link 割当なし・全赤相当。**phase 1・3 には Link を割り当てない**。**外部 OD Node** は **非信号**。

**歴史探索（正式比較に不使用）:** **`[60, 1, 60, 1]`** → 実効 **青 61・全赤 2** ×2。**`[59, 1, 59, 1]`** → 実効 **青 60・全赤 2** ×2（**正式条件ではない**）。

##### 31.20.15 次の再開地点

**当時（§31.20 執筆時点・歴史）:** **最新 TVT-MP 主指標・FCFS 比較正本: 本 §31.20**。**進捗: §21.9.16**。**直接作業**は **signalized UXsim 正式算出**であった。

**現行:** **最新 signalized UXsim 正式結果・3 方式暫定比較正本: §31.21**。**進捗: §21.9.17**。**TVT-MP・FCFS 比較: §31.20**。**評価関数・FCFS: §31.18.25**。**snapshot 受入れ: §31.19**。

**直接作業:** **TVT-MP VOT 五分位・取引経験別分解 analysis script 設計**（**§31.21.17**）。**その前**に **signalized script**・**TVT-MP script**・**本メモ**の確認と **必要な commit・push**。

### 31.21 signalized UXsim 3,000台OD基準AWT・AWWT正式算出と3方式暫定比較

**執筆日:** 2026-11-09

**検索語:** signalized UXsim AWT、AWWT、run_signalized_uxsim_6x6_grid_3000_vehicle_awt_awwt_od_reference_validation、391.899、59 0 59 0、3方式比較、final World.T 2117、validate-signal-timing-only。

**最新参照（2026-11-12 追記）:** 本節は **signalized 全赤あり `[59, 0, 59, 0]`** を正式算出した **当時の記録**である。その後の **TVT-MP VOT 効果**の **buyer のみ悪化 17 台**原因分析、**FCFS clearance=0** 候補、**signalized 全赤なし** 候補、**主条件未確定**・**感度分析未確定**の条件再評価は **§31.22** を **優先参照**する。**本節の数値と当時の正式条件記述は削除しない。**

##### 31.21.1 位置付け

**FCFS・TVT-MP** と同一の **3,000 台 Vehicle plan、OD、departure、true VOT、seed、evaluation cohort（2,400 / 600）** で、**UXsim 標準信号制御**（**order control 不使用**）を **全車完走・交通解消**まで実行した。**完走直後の実 World** に **`evaluate_network_wide_waiting_time`**（**§31.18.25**）を **1 回**接続。**`method_name`** は **`signalized_uxsim`**。**`method_specific_participation_status_by_vehicle_name` は渡さない**（全 Vehicle で **None**）。**cohort** は **共通比較群**（**TVT-MP 制度参加を意味しない**）。**評価関数は実 World を再 simulation せず読み取るのみ**。

##### 31.21.2 script・出力

**script:** `research_scripts/run_signalized_uxsim_6x6_grid_3000_vehicle_awt_awwt_od_reference_validation.py`

**output:** `research_outputs/trial/signalized_uxsim_6x6_grid_3000_vehicle_awt_awwt_od_reference_validation_departure_999_seed_0_demand_seed_42_vot_seed_1_cohort_seed_3_signal_59_0_59_0`

**正式出力（主）:**

- `network_wide_waiting_time_vehicles.csv`
- `network_wide_waiting_time_cohorts.csv`
- `network_wide_waiting_time_summary.json`
- `vehicle_vot_and_cohort.csv`
- `vehicle_plan_audit.json`
- `signal_control_summary.json`
- `manifest.json`
- `run_summary.txt`

##### 31.21.3 共通比較条件

6×6 grid、**3,000 台**、departure **T=0〜999**、traffic seed **0**、demand generation seed **42**、VOT seed **1**、cohort seed **3**、参加 evaluation cohort **2,400**、非参加 **600**、minimum OD Manhattan distance **5**、内部 Link **200 m**、OD connector **200 m**、free-flow speed **60 km/h**、jam density **0.2**、**1 車線**、merge priority **1**、reaction time **1**、**DELTAN 1**、**DELTAT 1 s**、UXsim **free route choice**、**specified_route 不使用**、**full completion**、**traffic clearance**、**order control 不使用**。

**digest（FCFS・TVT-MP と一致）:**

| 項目 | SHA-256 |
|------|---------|
| vehicle plan | `0b1fc2d2b084c3c5ce94d0ec0c476de4b2c60d40543f58f789dd644d1e3d71d9` |
| cohort assignment | `240948f02de649c69963f54ae6be0cfc387295517a0c01ea5c0a616cf1fe727c` |
| nonparticipating names | `d03652284a7e07af117c0c60b77b627a52d2185c4cd316a7506710f0680d2529` |
| participating names | `79866a40a53f065634d7766b6c944a3083e19cad5558f0b1c4a1306bbabb9481` |

##### 31.21.4 signal 正式設定

**正式 `signal_setting`:** **`[59, 0, 59, 0]`**（**内部 36 交差点のみ**。**外部 OD 24 Node** は **非信号**）。

**API cycle length:** `59+0+59+0 = **118**` timestep。

**実効現示（DELTAT=1、現行 `uxsim/uxsim.py`）:**

| phase | 内容 | API 設定 | 実効 timestep |
|:-----:|------|:--------:|:-------------:|
| 0 | 東西青 | 59 | **60** |
| 1 | Link 割当なし・全赤相当 | 0 | **1** |
| 2 | 南北青 | 59 | **60** |
| 3 | Link 割当なし・全赤相当 | 0 | **1** |

**`signal_group`:** 東西進入 Link **0**、南北進入 Link **2**。**phase 1・3 に Link を割り当てない**（**group 1・3 の Link 本数 0**）。

**Link 本数（実行監査）:**

| 区分 | group 0 | group 2 |
|------|--------:|--------:|
| 内部 Node への進入 Link | 72 | 72 |
| 全 Link | 84 | 84 |

**`order_control_used`:** **false**。

##### 31.21.5 offset

**式:** `signal_offset = ((row + column) % 4) × (sum(signal_setting) / 4)`（**ランダムではない**）。

**API 合計 118** を使用（**実効合計 122 は使わない**）。

**offset 間隔:** **29.5** timestep（**30.5 ではない**）。

**offset 値:** **0**、**29.5**、**59**、**88.5** timestep。隣接交差点は周期上 **29.5** timestep ずつ位相がずれる。

**6×6 実分布（最新参照・§31.22.14）:** 本項は offset **値**を記録した当時の記述であり、**各 offset が 9 交差点ずつ**と読める場合がある。**offset 式は変更していない**。`GRID_SIZE=6` では `((row + column) % 4)` の出現回数は均等ではなく、実件数は **0.0: 9**、**29.5: 10**、**59.0: 9**、**88.5: 8**（合計 **36**）。**古い文言は削除しない。**

##### 31.21.6 原典確認と信号時系列検査

**原典:** `uxsim/uxsim.py` — phase 変更 **`signal_t > signal[signal_phase]`**、その後 **`signal_t += DELTAT`**、`cycle_length = sum(signal)`。

**軽量検査:** script **`--validate-signal-timing-only`**（**3,000 台未生成・本格 simulation なし・output directory 未作成**）。

**結果:**

- Static contract validation passed
- Signal timing validation passed
- `signal_setting`: `[59,0,59,0]`
- effective phase durations: `[60,1,60,1]`
- offset 29.5 初期 phase: **2**
- offset 29.5 初期 `signal_t`: **29.5**

**検査は交差点 1 個・流入 Link 2 本の小規模 World** で **信号時系列のみ**確認。

##### 31.21.7 過去 signal 設定との区別

**正式比較に使用しない:**

- **`[60, 1, 60, 1]`** — 実効 **青 61・全赤 2**（歴史探索）
- **`[59, 1, 59, 1]`** — 実効 **青 60・全赤 2**（歴史探索）

**正式条件は `[59, 0, 59, 0]` のみ**（**§31.20.14** と同一）。

**当時の記録（2026-11-12 追記）:** 上記「正式条件は `[59, 0, 59, 0]` のみ」は **§31.21 執筆時点**の **正式比較条件**であった。**後の候補条件再評価**（**全赤なし `[59, 59]`**、**clearance=0** 等）と、**どれが主条件か未確定**であることは **§31.22** を参照。**本項の古い文言は削除しない。**

##### 31.21.8 full-completion 結果

| 項目 | 値 |
|------|-----|
| Vehicle | 3,000 |
| full completion | **true** |
| traffic clearance | **true** |
| final `World.T` | **2117** |
| evaluation end timestep | **2116** |
| incomplete Vehicle | **0** |

**simulation safe cap:** **12,000** timestep（**2117 を事前終了時刻として仮定していない**）。

##### 31.21.9 signalized UXsim 正式結果（全体 3,000 台）

| 指標 | 値 |
|------|--------:|
| **OD 基準 AWT** | **391.899** |
| **OD 基準 AWWT** | **396.73046930775473** |
| Route-Conditional AWT | 377.283 |
| Route-Conditional AWWT | 381.5590786870213 |
| Average Detour Time | 14.616 |
| VOT-weighted Average Detour Time | 15.171390620733844 |

**単位:** **AWT**、**Route-Conditional AWT**、**Average Detour Time** は **秒**。**AWWT**、**Route-Conditional AWWT**、**VOT-weighted Average Detour Time** は **秒ではない**（**§31.20.6** と同じ加重定義。**定義・計算式は変更していない**）。

##### 31.21.10 cohort 別結果

**`tvt_participating_cohort`（2,400）:** AWT **392.88875 s**、AWWT **398.5479221857943**、Route-Conditional AWT **378.57875 s**、Route-Conditional AWWT **384.0596969329981**、Average Detour **14.31 s**、VOT-weighted Average Detour **14.488225252796253**。

**`tvt_nonparticipating_cohort`（600）:** AWT **387.94 s**、AWWT **389.46065779559626**、Route-Conditional AWT **372.1 s**、Route-Conditional AWWT **371.55660570311215**、Average Detour **15.84 s**、VOT-weighted Average Detour **17.904052092484196**。

**method_specific_participation_status:** **全 Vehicle None**。

##### 31.21.11 性能（参考）

| 項目 | 秒 |
|------|---:|
| exec_simulation | 4.607316249981523 |
| network-wide waiting-time evaluation | 39.72392683394719 |
| 出力書出し | 0.0798094579949975 |
| script total | 58.647586875013076 |

**評価時間は exec_simulation に含めない**。

##### 31.21.12 3 方式の主指標比較（暫定）

**同一 plan・true VOT・cohort・OD Reference・評価関数**。

| 指標 | FCFS | TVT-MP | signalized UXsim |
|------|-----:|-------:|-----------------:|
| OD AWT | 599.0436666666667 | 458.56966666666665 | **391.899** |
| OD AWWT | 571.69001350099 | 440.37078581524503 | **396.73046930775473** |
| Route-Conditional AWT | 579.2676666666666 | 445.52166666666665 | **377.283** |
| Route-Conditional AWWT | 553.3012723371289 | 429.6243885615386 | **381.5590786870213** |
| Average Detour Time | 19.776 | 13.048 | **14.616** |
| VOT-weighted Average Detour | 18.388741163860672 | 10.746397253706345 | **15.171390620733844** |

**FCFS 正式値:** **§31.18.25**。**TVT-MP:** **§31.20.6**。**表の単位注記:** **§31.20.6** / **§31.21.9**。

##### 31.21.13 signalized UXsim と TVT-MP の差（単一条件）

| 指標 | TVT-MP | signalized | 差 (signalized−TVT) | signalized は TVT より |
|------|-------:|-----------:|--------------------:|------------------------|
| OD AWT | 458.56966666666665 | 391.899 | **−66.67066666666665 s** | **約 14.54% 低い** |
| OD AWWT | 440.37078581524503 | 396.73046930775473 | **−43.6403165074903** | **約 9.91% 低い** |

**現時点で一般化しない:** signalized が常に TVT-MP より優れること、TVT-MP 制度失敗、信号周期・offset の最適性、複数 seed での順位不変、VOT 選別効果の有無（**§31.20.12** と同様の慎重さ）。

##### 31.21.14 到着時刻・waiting 分布（Vehicle 名対応）

**Vehicle 別 CSV を Vehicle 名で対応付け**した分位点比較。

**到着時刻（timestep）:**

| 指標 | FCFS | TVT-MP | signalized UXsim |
|------|-----:|-------:|-----------------:|
| 中央値 | 1292.0 | 1134.0 | **1022.5** |
| 95% 点 | 2039.05 | 1810.0 | **1660.0** |
| 99% 点 | 2131.01 | 1898.04 | **1793.01** |
| 最大 | 2296 | 2033 | **2116** |

**OD 基準 waiting time（秒）:**

| 指標 | FCFS | TVT-MP | signalized UXsim |
|------|-----:|-------:|-----------------:|
| 中央値 | 588.5 | 439.0 | **327.0** |
| 95% 点 | 1258.05 | 1000.05 | **892.0** |
| 99% 点 | 1509.03 | 1196.01 | **1091.03** |
| 最大 | 1856 | 1442 | **1451** |

##### 31.21.15 final World.T と AWT の関係

- **signalized:** `World.T` **2117**、AWT **391.899 s**
- **TVT-MP:** `World.T` **2035**、AWT **458.570 s**

signalized は **final World.T が TVT-MP より 82 timestep 長い**一方、**AWT は約 66.67 s 短い**。**矛盾ではない**（**AWT は 3,000 台平均**、**final World.T は末尾少数に支配され得る**）。

**記述:** signalized UXsim は、**到着時刻**および **OD 基準 waiting time** の **中央値・95% 点・99% 点**が TVT-MP より小さい一方、**最大値**はわずかに大きく、**分布末尾に長い値を残した**。

**証拠の範囲（本 run で確認したこと・未確認）:**

- 今回比較したのは **各方式の分布統計**である（**§31.21.14** の分位点表）。
- **分位点の大小だけから**、個々の Vehicle の **過半数**または **99%** が signalized で早かったとは **判断しない**。
- **Vehicle ごとの paired 比較**による **早着 Vehicle 数・遅着 Vehicle 数は未集計**である。
- **個別 Vehicle の優劣割合**は、**今後の Vehicle 単位分析**で確認する。

**書かない:** 「少なくとも 99% の全 Vehicle が個別に TVT-MP より早い」（**分位点比較 ≠ 個々の方式間優劣割合**）。

##### 31.21.16 AWWT と VOT に関する注意

**signalized:** AWT **391.899 s**、AWWT **396.730**（**AWWT > AWT**）。**高 VOT Vehicle の待ちが相対的に長い可能性**を示唆するが **断定しない**。

**TVT-MP:** AWT **458.570 s**、AWWT **440.371**（**AWWT < AWT**）。**FCFS からの改善率**は AWT **約 23.45%**、AWWT **約 22.97%**（**§31.20.12**）。**平均の大小**と **方式間改善率**は **別の問い**。**VOT 選別効果は §31.20.13 / 本節 §31.21.17 の分解分析で確認**。

##### 31.21.17 次の分析

**signalized UXsim 正式 simulation は完了**。

**次:** **§31.20.13** で確定した **TVT-MP VOT 五分位・取引経験別分解**（**signalized 完了後**に実施）。

**短縮定義:** FCFS OD-based waiting − TVT-MP OD-based waiting。

**区分:** 全体、participating、buyer 経験、seller 経験、双方、buyer のみ、seller のみ、**取引未経験**（buyer_count=0 かつ seller_count=0）。**重複許容と排他的の両方**。

**各区分:** true VOT 五分位、台数、平均 VOT、平均 waiting、平均短縮、短縮・悪化割合、相関、buyer/seller 回数、OD、経路、detour、必要なら payment 等。**設計変更は原因分析後のみ**。

**当時の再開地点（歴史・2026-11-12 追記）:** 本 §31.21.17 は **signalized 全赤あり正式算出直後**の再開地点である。**VOT 分解後の buyer のみ悪化 17 台原因分析**と **clearance・signal 候補条件再評価**は **§31.22** で完了・継続した。**現在の直接作業**は **§31.22.18**。

##### 31.21.18 次の再開地点

**当時の最新 signalized UXsim 正式結果・3 方式暫定比較正本: 本 §31.21**。**当時の進捗: §21.9.17**。**TVT-MP・FCFS 比較: §31.20**。**評価関数・FCFS: §31.18.25**。**snapshot: §31.19**。

**当時の直接作業:** **TVT-MP VOT 五分位・取引経験別分解 analysis script 設計**。**その前**に **signalized script**・**TVT-MP script**・メモの確認と **必要な commit・push**。

**最新参照（2026-11-12 追記）:** **§31.22** / 進捗 **§21.9.18**。**直接作業:** **§31.22.18**。

### 31.22 TVT-MP VOT効果の17台原因分析とclearance・signal候補条件再評価

**執筆日:** 2026-11-12

**進捗メモ:** `ORDER_EXCHANGE_PROGRESS_4.md` **§21.9.18**。

**検索語:** AWWTがAWTより改善しない、VOT効果、buyerのみ悪化17台、経路差、route choice、seed交絡、確率的経路選択、往復、再訪、共通Link、方式固有Link、clearance=0、clearance=1、次timestep、全赤あり、全赤なし、offset 0、signalized比較、TVT-MP clearance=0未実行、主条件未確定、感度分析未確定。

**単位注記（§31.20.6・§31.21.9 と同一）:** **AWT**、**Route-Conditional AWT**、**Average Detour Time** の単位は **秒 (s)**。**AWWT**、**Route-Conditional AWWT**、**VOT-weighted Average Detour Time** は **秒ではない**。各 Vehicle の **待ち時間 (s) × true_vot_per_second** を Vehicle 数で平均した加重平均である。**AWWT を秒と表記しない。**

##### 31.22.1 背景と分析目的

**FCFS から TVT-MP への改善率**（同一 plan・seed・cohort、clearance=1、**§31.20.10 / §31.20.12**）は、**AWT 約 23.45%**、**AWWT 約 22.97%** であった。期待していた関係は、「高 VOT 車がより大きく改善されるなら **AWWT 改善率が AWT 改善率より大きくなる**」というものであった。観測では **AWWT が AWT より改善しない**。この **VOT 効果**が集計上確認できなかった原因を、**設計変更前**に切り分けるため、全体・参加車・buyer 経験車・seller 経験車等の **VOT 五分位分析**へ進んだ（方針は **§31.20.13 / §31.21.17**）。

その分解から、**buyer のみ経験しながら FCFS より悪化した対象車両**が抽出され、そのうち **17 台**を個別原因分析対象とした。目的は、**TVT-MP の buyer 優先効果が実現していないのか**、それとも **経路差・混雑・seller 以外の交通状態変化**によって局所的利益が失われたのかを調べることであった。

**本 17 台分析は単一 seed の探索的事例分析**である。**VOT と効果の集団的相関の正式判定ではない。** 単一 seed の今回結果だけで **VOT 効果**や方式の一般的優劣を確定しない。

**対象 17 台（Vehicle 名）:**

- `veh_1781`
- `veh_2172`
- `veh_1402`
- `veh_1618`
- `veh_1812`
- `veh_2838`
- `veh_2975`
- `veh_1947`
- `veh_1502`
- `veh_1896`
- `veh_2647`
- `veh_989`
- `veh_2525`
- `veh_1705`
- `veh_1649`
- `veh_524`
- `veh_124`

##### 31.22.2 TVT-MP timing trace診断の実装とproduction一致

**新規 script:** `research_scripts/diagnose_tvt_mp_6x6_grid_3000_vehicle_buyer_only_worsened_17_timing_trace.py`

**出力 directory:** `research_outputs/diagnostic/tvt_mp_6x6_grid_3000_vehicle_buyer_only_worsened_17_timing_trace_seed_0_vot_seed_1_nonparticipation_seed_3`

**実行条件:** 6×6 grid、**3,000 台**、traffic seed **0**、demand seed **42**、VOT seed **1**、nonparticipation / cohort seed **3**、**full completion**、**traffic clearance**、**TVT-MP clearance=1 の既存条件**。

| 項目 | 値 |
|------|-----:|
| execution time | 34526.48409558297 秒 |
| final `World.T` | 2035 |
| evaluation end timestep | 2034 |

**Reference 完全一致:**

| 項目 | 値 |
|------|-----|
| `transaction_count` | 4298 |
| `visit_count` | 11871 |
| FIFO violation total | 0 |
| AWT | 458.56966666666665 秒 |
| AWWT | 440.37078581524503（**秒ではない**） |
| `full_reference_match` | true |
| raw_trace | complete |
| reference inputs | complete |
| derived tables | complete |
| failure marker | なし |

**保存した主要出力:**

- `raw_trace/raw_vehicle_histories.json`
- `raw_trace/node_arrivals.json`
- `raw_trace/wait_events.json`
- `raw_trace/snapshots.json`
- `raw_trace/raw_trace_complete.json`
- `target_vehicle_first_link_entry_timing.csv`
- `target_vehicle_link_timeline.csv`
- `target_vehicle_node_timeline.csv`
- `target_vehicle_node_wait_reasons.csv`
- `target_vehicle_post_buyer_segments.csv`
- `diagnostic_summary.json`
- `run_status.json`
- `run_summary.txt`

**復旧設計:** **raw trace を派生表作成前に確定**した。後処理失敗時に **3,000 台 simulation を再実行せず**、保存済み raw trace から派生表を復旧できるようにした。

##### 31.22.3 FCFS側Apple-to-Apple診断

TVT-MP 17 台の経路・時刻を **同一 Vehicle の FCFS 実現**と直接比較するため、FCFS 側に **route timing** と **node arrival timing** の 2 本を追加した。どちらも **formal FCFS Reference 完全一致**を確認したうえで対象 17 台だけを切り出す。

**1. route timing**

**script:** `research_scripts/diagnose_fcfs_6x6_grid_3000_vehicle_buyer_only_worsened_17_route_timing.py`

**出力:** `research_outputs/diagnostic/fcfs_6x6_grid_3000_vehicle_buyer_only_worsened_17_route_timing_seed_0_demand_seed_42`

| 項目 | 値 |
|------|-----|
| full completion | true |
| traffic clearance | true |
| formal FCFS Reference | 完全一致 |
| target Link timeline rows | 172 |
| `exec_simulation_seconds` | 24.453667167108506 |
| `script_total_seconds` | 78.40309520880692 |

**目的:** 17 台の実走行 Link 列、各 Link 進入時刻、次 Link 進入または trip end までの時間、Link 自由流時間、自由流超過時間、route summary。

**2. node arrival timing**

**script:** `research_scripts/diagnose_fcfs_6x6_grid_3000_vehicle_buyer_only_worsened_17_node_arrival_timing.py`

**出力:** `research_outputs/diagnostic/fcfs_6x6_grid_3000_vehicle_buyer_only_worsened_17_node_arrival_timing_seed_0_demand_seed_42`

| 項目 | 値 |
|------|-----|
| full completion | true |
| traffic clearance | true |
| formal FCFS Reference | 完全一致 |
| target Link timeline rows | 172 |
| target Node timeline rows | 155 |
| `exec_simulation_seconds` | 19.676356208976358 |
| `script_total_seconds` | 61.74956245790236 |

**目的:** Link 進入時刻、Link 終端内部交差点への到着時刻、次 Link 進入による交差点通過時刻、Link 進入から交差点到着までの自由流超過、交差点到着後の待ち。**合計が既存 route timing の自由流超過と一致すること**を確認する。

**arrival 記録の一意 key:** `(vehicle_name, node_name, visit_id)`。

**Link との対応:** `(inlink_name, node_name)` ごとの記録順消費。Vehicle 全体の cursor では対応付けない。

**記録順:** original `record_order_control_node_arrival` を **先に呼び**、同一 Visit の再登録は **重複保存しない**。

##### 31.22.4 出発時点の差の否定

TVT-MP の 17 台は、最初の Link へ入るまで **15 台が 1 秒**、`veh_524` と `veh_2172` が **2 秒**であった。FCFS 側も **Vehicle 単位で同じ**であった。

全 17 台で、**scheduled departure から最初の Link 進入までの TVT-MP−FCFS 差は 0 秒**である。よって 17 台の FCFS 比悪化は、**出発地点の generation queue 待ちでは説明できない**。

##### 31.22.5 route比較の主要結果

17 台の個別旅行時間差 **TVT-MP−FCFS**（秒）は次である。正の値は TVT-MP の方が長い。

| Vehicle | TVT-MP−FCFS（秒） |
|---------|------------------:|
| `veh_1781` | +449 |
| `veh_2172` | +375 |
| `veh_1402` | +340 |
| `veh_1618` | +292 |
| `veh_1812` | +291 |
| `veh_2838` | +276 |
| `veh_2975` | +249 |
| `veh_1947` | +131 |
| `veh_1502` | +127 |
| `veh_1896` | +123 |
| `veh_2647` | +121 |
| `veh_989` | +109 |
| `veh_2525` | +60 |
| `veh_1705` | +29 |
| `veh_1649` | +19 |
| `veh_524` | +19 |
| `veh_124` | +2 |
| **合計** | **+3012** |

**重要:** 17 台の出発から到着までの正式な総旅行時間差は **3012 秒**である。**3352 秒ではない。** **3363 秒**は別範囲の自由流超過時間差である。**3507 秒**は別範囲の自由流時間差を加えた値である。これらを **3012 秒と混同しない。**

**経路差:**

- `veh_124` のみ両方式で **全 Link 列が同一**。
- 残る **16 台は経路が異なる**。
- **13 台**は共通 prefix を走っている間、TVT-MP の方が FCFS より早かったが、**経路分岐後に差を失って最終的に悪化**した。
- 経路分岐前から TVT-MP が遅かったのは `veh_1402`、`veh_2647`、`veh_1705`。
- `veh_1705` は分岐後に **121 秒取り戻した**が、分岐前の **150 秒遅れ**を相殺できず最終 **29 秒悪化**。
- `veh_124` は全経路同一で最終 **2 秒悪化**。

##### 31.22.6 共通Link対方式固有Linkの重複なし分解

**最重要結果。** 同じ Vehicle が両方式で実際に通った **同一 Link 通行 98 件**と、方式ごとに異なる Link 部分を **重複なし**に分解する。正本の恒等式は次である。

```text
3012 = -413 + 3425
3425 = 144 + 3281
```

**同じ Vehicle が両方式で実際に通った同一 Link 通行 98 件（共通Link）:**

| 内訳 | TVT-MP−FCFS（秒） |
|------|------------------:|
| Link 進入から交差点到着まで | −284 |
| 交差点到着後の待ち | −129 |
| **合計** | **−413** |

すなわち共通 Link 部分の TVT-MP−FCFS は **−413 秒**（TVT-MP の方が短い）。

**方式固有Link部分:**

| 内訳 | TVT-MP−FCFS（秒） |
|------|------------------:|
| TVT-MP 側だけの Link と FCFS 側だけの Link の自由流時間差 | +144 |
| 自由流超過時間差 | +3281 |
| **合計** | **+3425** |

**完全分解:** **−413 + 3425 = 3012 秒**。

**結論:** 17 台は、**同一 Vehicle・同一 Link** で比較すると全体として TVT-MP の方が速かった。最終悪化は、主として **方式ごとに異なる経路部分（方式固有Link）** で生じた。**「同じ Link で TVT-MP の処理が全般に遅かった」とは結論づけられない。**

**Vehicle 別の共通 Link 合計（TVT-MP−FCFS、秒）:**

| Vehicle | 共通 Link 合計（秒） |
|---------|---------------------:|
| `veh_1402` | +285 |
| `veh_1812` | +143 |
| `veh_1705` | +134 |
| `veh_2647` | +37 |
| `veh_124` | +2 |
| `veh_1649` | −21 |
| `veh_1947` | −21 |
| `veh_2975` | −46 |
| `veh_2838` | −61 |
| `veh_1896` | −67 |
| `veh_2525` | −74 |
| `veh_524` | −81 |
| `veh_1502` | −93 |
| `veh_2172` | −102 |
| `veh_1781` | −112 |
| `veh_989` | −152 |
| `veh_1618` | −184 |

**`veh_1618` の再訪処理:** `h_2_3_2` は TVT-MP で **2 回**、FCFS で **1 回**通過した。共通比較には **1 回目同士のみ**を含め、余分な TVT-MP 再訪 1 回は **方式固有部分**へ含めた。

##### 31.22.7 往復・再訪

具体例（単一 seed の実現結果）:

- `veh_2172`: `v_0_1_3` と `v_1_0_3` の **往復**を複数回含む。
- `veh_1618`: `h_2_2_3` の後に `h_2_3_2` を通る後戻りを含み、`h_2_3_2` を TVT-MP で **2 回**通る（**再訪**）。
- `veh_2647`: `h_5_3_2` の後に `h_5_2_3` を通る後戻り。
- `veh_989`: `h_2_3_2` の後に `h_2_2_3` を通る後戻り。

**断定しない:** 往復・再訪が TVT-MP の order exchange 自体によるものとは言わない。UXsim の `route_pref` 履歴性、**確率的経路選択**（確率的出口選択）、交通状態変化、**方式間の乱数消費順の差（seed交絡）** が関係し得る。単一 seed の実現結果である。

##### 31.22.8 Link上時間と交差点到着後待ち

比較範囲を混同しない。

**経路分岐後の方式別経路全体を比較した旧集計（veh_124 以外は異なる Link・交差点を含む）:**

| 内訳 | TVT-MP−FCFS（秒） |
|------|------------------:|
| 自由流超過差 | +3363 |
| Link 進入から交差点到着まで | +3597 |
| 交差点到着後の待ち | −234 |
| 合計 | +3363 |

この集計は **同一 Link の直接比較ではない。** **3363 秒**を **総旅行時間差 3012 秒**と混同しない。正本は **3012 = −413 + 3425** である。

**同一 Vehicle・同一 Link の 98 件比較:**

| 内訳 | TVT-MP−FCFS（秒） |
|------|------------------:|
| Link 進入から交差点到着まで | −284 |
| 交差点到着後待ち | −129 |
| 合計 | −413 |

したがって、**「TVT-MP では同じ Link 上で余計に時間がかかった」とは言えない。** 方式固有経路部分で事後的に大きな時間が生じたことは確認済みである。その経路が **分岐判断時点で合理的に見えたか**は **未確認**である。

##### 31.22.9 上位交差点と前方車両分析の限界

旧集計で追加自由流超過時間が大きかった Link 終端交差点:

| 交差点 | 旧集計 TVT-MP−FCFS（秒） |
|--------|------------------------:|
| `g_2_3` | +865 |
| `g_4_1` | +795 |
| `g_4_2` | +504 |
| `g_1_3` | +464 |
| `g_1_4` | +331 |

これは方式ごとに異なる経路を含むので、**同一交差点の制御性能を直接比較した値ではない。** TVT-MP 側でその交差点を通ったが FCFS 側では通っていない Vehicle を含む。**上位交差点自体が TVT-MP で悪いと断定しない。**

**既存 raw trace:**

- `snapshots.json` **459** 件
- `wait_events.json` **459** 件
- 記録 Vehicle **25** 台
- `vehicles_ahead` が非空の記録 **0** 件
- 上位 5 交差点の snapshot **94** 件
- primary reason は `clearance_not_satisfied`、`other_or_unclassified`、`downstream_entry_space_insufficient` を含む

**未確認の理由（今回の場合）:** **既存保存出力に前方車両名・全前方車両の停止履歴がない。** 少数の前方車両が長時間止めたのか、多数車両が継続的に混雑したのかは **判定不能**である。「入手済み原文に記載なし」という一般句ではなく、**保存出力の不足**が理由である。

**判断:** この前方車両別寄与を調べるための **追加 TVT-MP 実行は行わない**と利用者が判断した。

##### 31.22.10 seed・確率的経路選択と正式判定方法

既存メモの seed 設計課題を参照する。`hard_deterministic_mode=False` では `route_pref` 重みに基づく **確率的経路選択**（確率的出口選択）がある。

FCFS と TVT-MP で交通状態、Node 到着イベント、乱数消費順が変わると、同じ traffic seed でも **同一 Vehicle に同一経路選択乱数が割り当てられる保証はない（seed交絡）**。`route_pref` の履歴性により、分岐時点の最良 Link 以外にも正の選択確率が残り得る。

既存出力には、各分岐時点の候補 outlink 別 `route_pref`、各候補の混雑評価、使用乱数値がない。よって、16 台が FCFS と異なる経路を選んだ理由が、次のどれかを **既存出力だけで分離できない。**

1. 当時 TVT-MP で相対的に良いと評価されたため
2. `route_pref` 履歴のため
3. 確率選択の実現値のため
4. 方式間乱数消費順のずれのため

**正式判定方針:**

- 単一 seed の 17 台をもって **VOT 効果不成立**と結論しない。
- VOT が高いほど buyer になる効果が大きく、最終時間短縮が大きいかという集団的関係は、**seed 設計改善後の複数 seed 実行を総合して判断する。**
- seed 設計改善は、方式間個別比較の不要な乱数列交絡を減らす。
- 複数 seed 実行は、特定の確率実現への依存を平均化する。
- **両者は代替関係ではなく併用する。**

##### 31.22.11 clearance=0とclearance=1の正確な意味

**clearance=0 は、時間差が文字どおり 0 であることを意味しない。** 「clearance なし」「安全時間なし」と単純化しない。正確には **追加 clearance 0、直前通過の次timestepから通過可能**である。

**order-control では 1 timestep 当たり最大 1 台**を通過させる。

- **clearance=0:** 異方向切替時も、直前通過の **次timestep** から次車が通過可能。
- **clearance=1:** 異方向切替時、直前通過の次の timestep は通過不可で、**次の次の timestep** から通過可能。
- 同一 inlink 方向の連続通過は、この異方向 clearance では止めない。

**方式固有の利点（signalized比較）:**

- **FCFS・TVT-MP** は到着に応じた逐次処理による **タイミング上の利点**を持つ。
- **signalized UXsim** は青方向の対向双方向を同時処理でき、1 timestep に最大 2 台が進入し得るという **容量上の利点**を持つ。これは対向双方向が同時に進入し得るという **モデル上の容量上の利点**であり、**常に毎 timestep 2 台通るという意味ではない。**
- 研究比較は、この異なる利点を持つ方式間の比較である。

**UXsim の抽象度:**

- UXsim はメタ・マクロシミュレータであり、交差点内の詳細軌道を逐一再現しない。
- 先行車が交差点を完全退出してから次車が進入する必要はなく、衝突軌道でなければ複数車両が交差点内に同時存在し得るという **将来自動運転前提**を置く。
- 方向別の必要時間差をミクロに 0 秒または 3 秒として扱う代わりに、代表的・平均的サービス間隔として捉える考え方を検討している。
- 直感例として、非衝突関係 **0、0**、衝突し得る関係 **3** timestep なら、等重み平均は **1** timestep。
- これはミクロな安全性証明ではなく、UXsim の抽象度に対応するマクロな仮定である。
- **3 timestep** は約 10 m 四方の交差点で衝突点をずらすための代表値という考え方であり、**確定済み物理定数とは扱わない。**
- 需要方向別重みを用いた厳密な加重平均は **未実施**。

##### 31.22.12 FCFS clearance=0候補条件

**新規 script:** `research_scripts/run_fcfs_6x6_grid_3000_vehicle_awt_awwt_od_clearance_0_trial.py`

**出力 directory:** `research_outputs/trial/fcfs_6x6_grid_3000_vehicle_awt_awwt_od_clearance_0_trial_departure_999_seed_0_demand_seed_42_vot_seed_1_cohort_seed_3`

**実装方針:** production は変更せず、基礎 FCFS **clearance=1** script を明示的に複製し、`FCFS_CLEARANCE_TIMESTEPS = 0` だけを交通条件として変更した **独立 trial** である。

| 項目 | 値 |
|------|-----|
| vehicles | 3000 |
| participating | 2400 |
| nonparticipating | 600 |
| full completion | true |
| traffic clearance | true |
| final `World.T` | 5000 |
| AWT | 21.738666666666667 秒 |
| AWWT | 21.428271940078936（**秒ではない**） |
| Route-Conditional AWT | 20.682666666666666 秒 |
| Route-Conditional AWWT | 20.49196621389738（**秒ではない**） |
| average detour time | 1.056 秒 |
| weighted average detour | 0.9363057261815481（**秒ではない**） |
| average OD minimum free-flow trip time | 105.576 秒 |
| average actual-route free-flow trip time | 106.632 秒 |
| unique physical route count | 12 |
| unique OD reference count | 320 |
| `exec_simulation_seconds` | 2.3289343749638647 |
| `script_total_seconds` | 62.582330292090774 |
| formal output success | true |
| AWT identity | passed |
| AWWT identity | passed |
| OD unique / replay / reuse | 320 / 320 / 2680 |
| actual-route unique / replay / reuse | 12 / 12 / 2988 |

**Vehicle-level waiting distribution:**

| 項目 | 値 |
|------|-----|
| count | 3000 |
| mean | 21.738667 秒 |
| median | 9 秒 |
| p75 | 25 秒 |
| p90 | 66 秒 |
| p95 | 100 秒 |
| p99 | 124 秒 |
| maximum | 202 秒 |
| zero wait | 79 台 |
| waiting ≤ 10 秒 | 1623 台 |
| waiting ≤ 30 秒 | 2365 台 |
| waiting > 60 秒 | 331 台 |
| waiting > 120 秒 | 37 台 |

Vehicle-level 平均が AWT を再現した。AWT の大幅低下は CSV 集計ミスではない。**clearance=1** の FCFS AWT **599.0436666666667 秒**から非常に大きく低下した。低下の理由として非線形な混雑解消の可能性は示せるが、**断定しない。**

**位置づけは未確定:** **clearance=0** と **clearance=1** のどちらを主条件または感度分析とするかは **未確定**である。**主条件未確定**、**感度分析未確定**。

**TVT-MP の発動機会:** FCFS clearance=0 で TVT-MP の発動機会がなくなったと断定しない。60 秒超待ち **331 台**、120 秒超 **37 台**が存在する。局所待ちは残る。ただし **TVT-MP clearance=0** で実際に何件の取引が成立し、VOT に応じた再配分が可能かは **未実行・未確認**（**TVT-MP clearance=0未実行**）。この結果は TVT-MP clearance=0 の長時間実行価値を示すが、その実行可否は **signal 候補条件確認後**に判断する。

##### 31.22.13 signalized UXsim全赤あり候補条件の既存結果

**既存 script:** `research_scripts/run_signalized_uxsim_6x6_grid_3000_vehicle_awt_awwt_od_reference_validation.py`

**既存出力:** `research_outputs/trial/signalized_uxsim_6x6_grid_3000_vehicle_awt_awwt_od_reference_validation_departure_999_seed_0_demand_seed_42_vot_seed_1_cohort_seed_3_signal_59_0_59_0`

| 項目 | 値 |
|------|-----|
| signal setting | `[59, 0, 59, 0]` |
| API cycle | 118 |
| effective phase durations | `[60, 1, 60, 1]` |
| effective cycle length | 122 |
| full completion | true |
| traffic clearance | true |
| final `World.T` | 2117 |
| evaluation end timestep | 2116 |
| AWT | 391.899 秒 |
| AWWT | 396.73046930775473（**秒ではない**） |
| Route-Conditional AWT | 377.283 秒 |
| Route-Conditional AWWT | 381.5590786870213（**秒ではない**） |
| average detour | 14.616 秒 |
| offset values | 0、29.5、59、88.5 |
| group | 0 east-west、2 north-south |

全赤 phase は API 値 **0** でも実効 **1 timestep** ずつ存在する。

**既存 §31.21** は **当時の正本として維持**する。最新の候補条件比較は **本 §31.22** を参照する。

##### 31.22.14 signalized UXsim全赤なし候補条件

**新規 script:** `research_scripts/run_signalized_uxsim_6x6_grid_3000_vehicle_awt_awwt_od_no_all_red_trial.py`

**出力:** `research_outputs/trial/signalized_uxsim_6x6_grid_3000_vehicle_awt_awwt_od_no_all_red_trial_departure_999_seed_0_demand_seed_42_vot_seed_1_cohort_seed_3_signal_59_59`

**信号:**

| 項目 | 値 |
|------|-----|
| `SIGNAL_SETTING` | `(59, 59)` |
| 相数 | 2 相 |
| phase 0 | east-west、group **0** |
| phase 1 | north-south、group **1** |
| effective phase durations | 60、60 |
| API cycle | 118 |
| effective cycle | 120 |
| `all_red_phase_count` | 0 |
| `has_all_red_interval` | false |
| opposing directions may enter simultaneously | true |
| maximum simultaneous entries under signal | 2 |
| offset interval | 29.5 |
| offset values | 0、29.5、59、88.5 |
| order control | 不使用 |

**signal timing validation:**

- static contract validation passed
- two-phase no-all-red timing validation passed
- phase **0 と 1 のみ**
- effective **60、60**
- offset **0.0:** initial phase **0**、`signal_t` **0.0**
- offset **29.5:** initial phase **1**、`signal_t` **29.5**
- offset **59.0:** initial phase **1**、`signal_t` **0.0**
- offset **88.5:** initial phase **0**、`signal_t` **29.5**

**6×6 offset 交差点数（offset 式は変更していない）:**

| offset | 交差点数 |
|-------:|--------:|
| 0.0 | 9 |
| 29.5 | 10 |
| 59.0 | 9 |
| 88.5 | 8 |
| **合計** | **36** |

既存全赤ありメモ（**§31.21.5**）で offset が各 9 交差点ずつと読める箇所がある場合、その記述は **当時の記録として維持**し、**6×6 実分布は 9 / 10 / 9 / 8** であると本項および **§31.21.5 追記**を参照する。**実装本体の offset 割当てを 9 件ずつへ均等化していない。**

**全赤なし結果:**

| 項目 | 値 |
|------|-----|
| vehicles | 3000 |
| full completion | true |
| traffic clearance | true |
| final `World.T` | 2262 |
| evaluation end timestep | 2261 |
| AWT | 435.9433333333333 秒 |
| AWWT | 433.70148368735846（**秒ではない**） |
| Route-Conditional AWT | 410.22333333333336 秒 |
| Route-Conditional AWWT | 406.1463840853087（**秒ではない**） |
| average detour | 25.72 秒 |
| weighted average detour | 27.555099602048944（**秒ではない**） |
| participating AWT | 437.40875 秒 |
| participating AWWT | 440.6331813076503（**秒ではない**） |
| nonparticipating AWT | 430.08166666666665 秒 |
| nonparticipating AWWT | 405.9746932061888（**秒ではない**） |
| unique physical route count | 34 |
| unique OD reference count | 320 |
| `exec_simulation_seconds` | 4.862294499995187 |
| network-wide evaluation seconds | 43.1933462920133 |
| `script_total_seconds` | 62.38961166702211 |

##### 31.22.15 全赤あり対全赤なしの候補条件比較

| 指標 | 全赤あり `[59, 0, 59, 0]` | 全赤なし `[59, 59]` | 差（全赤なし−全赤あり） |
|------|-------------------------:|-------------------:|------------------------:|
| AWT（秒） | 391.899 | 435.9433333333333 | **+44.04433333333327** |
| AWWT（秒ではない） | 396.73046930775473 | 433.70148368735846 | **+36.97101437960373** |

**割合:** AWT **約 +11.24%**、AWWT **約 +9.32%**。

**解釈（断定しない）:**

- 全赤は 60 秒青ごとに実効 **1 秒のみ**であり、全赤除去の直接的容量効果だけから大幅改善を期待する条件ではなかった。
- 実測では **全赤なし 2 相候補の方が悪化**した。
- 微小な timing 差が、車群形成、下流青への到達、spillback、**route choice** 等を通じて非線形に増幅された可能性がある。**未確認であり断定しない。**
- 全赤あり 4 相と全赤なし 2 相では、phase 構造、group 番号、effective cycle、同じ offset 値が表す初期 phase が変わる。
- よって「全赤を除くと 11% 悪化する」という一般結論にしない。
- 「異なる signal timing 候補条件の **単一 seed 実測結果**」として扱う。

##### 31.22.16 次のsignal切り分けtrial

利用者が次の 2 条件を有用と判断した。

1. **全赤あり** `[59, 0, 59, 0]`、全 36 交差点 **offset 0**
2. **全赤なし** `[59, 59]`、全 36 交差点 **offset 0**

**目的:** 段階的 offset **0 / 29.5 / 59 / 88.5** との相互作用を外した条件で、2 候補の差を見る。全赤除去効果と 2 相化効果を完全分離できるとは記述しない。**offset 相互作用を減らした限定的比較**である。両 trial は約 1 分程度で完了する見込みだが、実測前に固定値として扱わない。

**現時点では未作成・未実行**である。

##### 31.22.17 条件の研究上の位置づけは未確定

| 条件 | 状態 |
|------|------|
| FCFS clearance=1 | 実行済み |
| FCFS clearance=0 | 実行済み |
| TVT-MP clearance=1 | 実行済み |
| TVT-MP clearance=0 | **未作成・未実行** |
| signalized UXsim 全赤あり | 実行済み |
| signalized UXsim 全赤なし | 実行済み |

**重要:**

- どれが **主条件**か **未確定**。
- どれが **感度分析**か **未確定**。
- **clearance=0 が主条件、clearance=1 が感度分析**とは書かない。
- **全赤なしが主条件、全赤ありが感度分析**とも書かない。
- **offset 0** の追加 2 trial と、必要なら **TVT-MP clearance=0** 結果を見て判断する。
- clearance=1 で TVT-MP が signalized より劣ったから clearance=0 へ都合よく変更した、という扱いにならないよう、物理的意味・UXsim の抽象度・方式固有の利点を明示する（**§31.22.11**）。
- 同時に、結果を見て条件を選ぶ可能性があるため、**候補条件をすべて明示**し、**既存結果を削除しない。**

##### 31.22.18 現在の次作業と再開地点

**順序:**

1. 本 **§31.22** と進捗 **§21.9.18** のメモ更新
2. signalized 全赤あり `[59, 0, 59, 0]`・全交差点 **offset 0** trial の設計・実行
3. signalized 全赤なし `[59, 59]`・全交差点 **offset 0** trial の設計・実行
4. 4 つの signal 候補条件を比較（全赤あり・段階 offset、全赤なし・段階 offset、全赤あり・offset 0、全赤なし・offset 0）
5. 結果を見て **TVT-MP clearance=0** の 9 時間超 full-completion 実行へ進むか判断
6. seed 設計改善
7. **VOT と効果の正式判定**は、seed 設計改善後の複数 seed 比較で行う

**重要:**

- **TVT-MP clearance=0** は、現時点で **未作成・未実行**。
- 9 時間超の長時間実行へ直ちに進むとは確定していない。
- 前方車両別寄与の追加 TVT-MP 診断は行わない。
- 新規 5 script は **未追跡・未 commit**。メモ 2 ファイルは **追跡済みファイルに未 commit の変更あり**。
- 既存 output directory は Git 対象外かどうかを勝手に判断せず、**Git 操作は利用者が行う。**

**最新再開地点:** 本 **§31.22**。**進捗:** **§21.9.18**。**直接作業:** 全赤あり **offset 0** と全赤なし **offset 0** の 2 trial 設計。

---

## 32. TVT-MP clearance=0正式実行、VOT選別・buyer局所効果・nonparticipating外部効果分析、および30反復seed設計原典監査への移行（2026-11-14）

**執筆日:** 2026-11-14

**進捗参照:** `ORDER_EXCHANGE_PROGRESS_4.md` **§21.9.19**

**既存の歴史参照（削除・書換えしない）:**

- **§31.20:** TVT-MP **clearance=1** AWT・AWWT正式結果
- **§31.21:** signalized UXsim正式結果
- **§31.22:** clearance・signal候補再評価開始時点の歴史的記録。当時は signalized offset 0 の 2 trial 未作成・未実行、**TVT-MP clearance=0未作成・未実行**、長期実行へ進むか未決定、直接作業は signalized offset 0 trial 設計。これらは **当時の記録**である。**現在の未実行を意味しない。** 最新状態は **本 §32** を優先する。
- **§26:** deterministic tiebreaker、乱数源分離、common random numbers、legacy mode 等の既存 **未採用** 設計。本節は §26 を覆さない。30 反復の研究目的、最初の経路分岐監査、keyed randomization 採否基準は本節へ記録する。
- 進捗 **§21.9.18:** TVT-MP clearance=0 実行前の歴史的再開地点

**単位注記（本節全体）:**

- **AWT**、**Route-Conditional AWT**、**Average Detour Time** は **秒**
- **AWWT**、**Route-Conditional AWWT**、**VOT-weighted Average Detour Time** は **秒ではない**
- **AWWT を秒と記載しない**

**検索語:** TVT-MP clearance=0、clearance=1、追加clearance、3,000台、full completion、traffic clearance、transaction 2421、Visit 5457、AWT 21.676、AWWT 20.427812923323355、VOT五分位、Spearman、Pearson、buyerのみ、sellerのみ、buyer・seller双方、取引未経験、Q5、Top 5%、Top 1%、最上位1%、buyer局所効果、FCFS比旅行全体効果、同一ルート、異経路、局所baseline、counterfactual、nonparticipating 600台、trade scope 112台、nonparticipating Visit 129件、局所外部効果、30反復、日々の交通変動、OD seed、departure seed、VOT seed、participation seed、traffic seed、route choice、seed交絡、乱数消費順、最初の経路分岐、common random numbers、keyed randomization、Vehicle plan SHA256、paired difference、原典監査、未採用、未実装、可逆性。

### 32.1 本節と旧節の関係

**本 §32 が最新正本である。**

**§31.22** および進捗 **§21.9.18** は、TVT-MP clearance=0 正式実行前の **歴史的記録**として維持する。当時の次を削除しない。

- signalized offset 0 の 2 trial は未作成・未実行
- TVT-MP clearance=0 は未作成・未実行
- TVT-MP clearance=0 長期実行へ進むか未決定
- 直接作業は signalized offset 0 trial 設計

**最新状態:**

- TVT-MP clearance=0 正式 trial は **実行済み・独立確認済み**
- participating / Top 1% / buyer Visit / nonparticipating 分析は **完了**
- 最新の直接作業は **seed・経路選択乱数の読取り専用原典監査**
- 旧節の「未実行」は **現在の未実行ではない**

**断定しないこと（本節全体）:**

- clearance=0 が主条件
- clearance=1 が感度分析
- Top 1% は一般に悪化する
- buyer 取引が失敗した
- TVT-MP 概念が破綻した
- production 欠陥がある
- seed 交絡が実際に原因である
- keyed randomization が必須
- current traffic seed が不正
- route 差が全て乱数差である
- route 差が全て交通状態差である
- nonparticipating 車は制度的に犠牲になった
- 30 反復であらゆる交通状態へ一般化できる

**維持する限定:**

- 単一 seed の実測
- 設定した network、需要規模、生成規則、VOT 分布、参加率の範囲
- 局所 baseline と FCFS 実走行は別 counterfactual
- 複数 seed と seed 設計改善は併用する
- 原典監査後に実装判断する

### 32.2 TVT-MP clearance=0正式trial

**script:** `research_scripts/run_tvt_mp_6x6_grid_3000_vehicle_awt_awwt_od_clearance_0_trial.py`

**output directory:** `research_outputs/trial/tvt_mp_6x6_grid_3000_vehicle_awt_awwt_od_clearance_0_trial_departure_999_seed_0_demand_seed_42_vot_seed_1_nonparticipation_seed_3`

#### 32.2.1 主要条件

| 項目 | 値 |
|------|-----|
| Vehicle | 3,000 台 |
| participating | 2,400 台 |
| nonparticipating | 600 台 |
| departure | T=0..999 |
| traffic seed | 0 |
| demand seed | 42 |
| VOT seed | 1 |
| nonparticipation seed | 3 |
| TVT-MP clearance | 0 |
| candidate Visit上限 | 10 |
| baseline horizon | 30 |
| decision window | 6 |
| internal TSIZE | 5031 |
| full completion | 要求・達成 |
| traffic clearance | 要求・達成 |
| order-control | 1 timestep 最大 1 台 |

**clearance の意味（§31.22.11 と同一。時間差が文字どおり 0 ではない）:**

- **clearance=0:** 異方向切替後の **次 timestep** から通過可能
- **clearance=1:** 異方向切替後の **次 timestep を空け**、その次から通過可能
- 同一 inlink 方向の連続通過は、この異方向 clearance では止めない

#### 32.2.2 事前検証

- `py_compile` passed
- static contract validation passed
- small-scale clearance=0 validation passed
- small-scale probe は異方向 2 台が downstream へ timestep **2** と **3** に進入
- 同一 timestep 通過なし
- **bare `visit_id` の World 全体一意性検査は誤りだった**
- `visit_id` は異なる Vehicle 間で同値になり得る
- small-scale validation は ledger 構造・型・正の `visit_id`・利用可能なら `(vehicle_name, visit_id)` の **bucket 内複合 key** を確認する
- production の Visit ID 生成や full-run audit は **変更していない**

#### 32.2.3 長時間実行前の独立確認

clearance=1 基礎 script との差分を確認し、長時間 run の call order を AST で確認した。

**call order:**

1. `_refuse_existing_output_directory`
2. `run_until_full_completion`
3. `verify_full_completion`
4. `verify_network_wide_waiting_time_result`
5. `finalize_tvt_mp_full_run_audit`
6. 再度 `_refuse_existing_output_directory`
7. `mkdir`
8. `write_manifest_json`

- clearance=1 Reference 比較関数は `_run_trial` から呼ばれない
- output 上書き防止を維持
- production 取引・順位・候補計算ロジックを **変更していない**

#### 32.2.4 正式結果

| 項目 | 値 |
|------|-----|
| full trip completion | true |
| traffic clearance | true |
| final `World.T` | 1167 |
| evaluation end timestep | 1166 |
| final actual passage timestep | 1092 |
| transaction count | 2421 |
| Visit count | 5457 |
| transaction audit rows | 2421 |
| visit audit rows | 5457 |
| buyer audit rows | 2600 |
| seller audit rows | 2728 |
| nonparticipating audit rows | 129 |
| actual arrival saved rows | 5457 |
| FIFO violation total | 0 |
| same-inlink max party | 2 |
| same-inlink max buyer | 1 |
| same-inlink max seller | 2 |
| same-inlink max nonparticipating | 1 |
| audit CSV validation | passed |
| `exec_simulation_seconds` | 10206.084451 |
| script total seconds | 10255.949481 |
| output directory bytes | 9150569 |

**transaction 2421 件** は今回の正式出力の取り違え防止用である。**production の一般契約ではない。**

**clearance=1 Reference equality comparison は実施していない。**

#### 32.2.5 待ち時間結果

| 指標 | 値 | 単位 |
|------|-----|------|
| AWT | 21.676 | 秒 |
| AWWT | 20.427812923323355 | **秒ではない** |
| Route-Conditional AWT | 20.812 | 秒 |
| Route-Conditional AWWT | 19.63439179086984 | **秒ではない** |
| Average Detour Time | 0.864 | 秒 |
| VOT-weighted Average Detour Time | 0.7934211324535114 | **秒ではない** |
| participating AWT | 21.855416666666667 | 秒 |
| participating AWWT | 19.849627026151364 | **秒ではない** |
| nonparticipating AWT | 20.958333333333332 | 秒 |
| nonparticipating AWWT | 22.74055651201141 | **秒ではない** |
| average OD minimum free-flow trip time | 105.576 | 秒 |
| average actual-route free-flow trip time | 106.44 | 秒 |
| unique physical route count | 10 | — |
| unique OD reference count | 320 | — |
| actual-route replay / reuse | 10 / 2990 | — |
| OD replay / reuse | 320 / 2680 | — |

**恒等:**

```text
21.676 = 20.812 + 0.864
20.427812923323355 = 19.63439179086984 + 0.7934211324535114
total OD waiting 65028 / 3000 = 21.676
total Route-Conditional waiting 62436 / 3000 = 20.812
total detour 2592 / 3000 = 0.864
```

#### 32.2.6 独立出力確認

- 必須 13 file 存在
- CSV 行数が manifest 件数と一致
- clearance=0
- full completion true
- traffic clearance true
- FIFO violation 0
- `transactions_by_node` 合計が 2421
- manifest と summary の主要値一致
- clearance=1 比較未実施を確認

### 32.3 clearance=0の研究上の位置づけ

**確定:**

- clearance=0・3,000 台は、VOT 選別、buyer/seller role、局所取引実現を見通しよく確認できる **低混雑の機構確認条件**として有用
- FCFS clearance=0 の AWT は **21.738666666666667 s**
- TVT-MP clearance=0 の AWT は **21.676 s**
- 参加車平均 FCFS 比 waiting saving は **0.1133333333 s**
- Q5 平均 saving は **1.947916667 s**
- この効果量は総旅行時間および主要性能評価としては **小さい**
- clearance=0・3,000 台を **当然の中心シナリオとはしない**

**現在の判断:**

- **clearance=1・3,000 台を中心シナリオの第一候補とする考えが再び有力**
- clearance=0 を性能評価の中心候補にするなら、Vehicle 投入数等を増やし、十分な混雑を生じさせる **別シナリオが必要**
- clearance=0 高需要条件は **まだ設計・実行していない**
- 主条件と感度分析の最終確定は **未完了**
- 結果を見て都合よく条件を選んだと解釈されないよう、候補条件、物理的意味、UXsim の抽象度、既存結果を全て記録する

**clearance=1 の既存結果（比較用。正本は §31.20）:**

| 指標 | FCFS clearance=1 | TVT-MP clearance=1 |
|------|-----------------:|-------------------:|
| AWT | 599.0436666666667 s | 458.56966666666665 s |
| AWWT（秒ではない） | 571.69001350099 | 440.37078581524503 |

- AWT 改善率: 約 **23.45%**
- AWWT 改善率: 約 **22.97%**
- **AWWT 改善率が AWT 改善率を上回らなかった**
- clearance=1 では超混雑、経路差、往復、再訪等により VOT と最終便益の関係が明瞭でなかった（§31.22 の 17 台分析は歴史記録として維持）

**clearance=0 が主条件、clearance=1 が感度分析、とは書かない。逆も書かない。**

### 32.4 participating Vehicle 2,400台のVOTと最終短縮

**FCFS比 `waiting_saving` の定義:**

```text
waiting_saving
= FCFS od_based_waiting_time_s
  - TVT-MP od_based_waiting_time_s
```

正なら TVT-MP で改善、0 なら同一、負なら悪化。

Vehicle ごとに次の恒等も確認した（tolerance `1e-9`）。

```text
waiting_saving
= route_conditional_waiting_saving
  - detour_difference

travel_time_saving
= waiting_saving
```

#### 32.4.1 clearance=1（比較用）

| 項目 | 値 |
|------|-----|
| participating | 2400 |
| mean FCFS waiting | 605.25 s |
| mean TVT waiting | 461.0229167 s |
| mean saving | 144.2270833 s |
| median saving | 88.5 s |
| improved / equal / worsened | 1793 / 20 / 587 |
| improved rate | 74.708333% |
| VOT vs saving Spearman rho | 0.030141370 |
| Spearman p | 0.139894059 |
| Pearson r | -0.012591011 |
| Pearson p | 0.537542044 |

VOT 五分位平均 saving:

| 五分位 | mean saving (s) |
|--------|----------------:|
| Q1 | 141.614583 |
| Q2 | 137.683333 |
| Q3 | 147.554167 |
| Q4 | 132.827083 |
| Q5 | 161.456250 |

完全単調ではない。**clearance=1 では VOT と最終短縮の明瞭な順位相関を確認できなかった。**

#### 32.4.2 clearance=0

| 項目 | 値 |
|------|-----|
| participating | 2400 |
| mean FCFS waiting | 21.96875 s |
| mean TVT waiting | 21.85541667 s |
| mean saving | 0.1133333333 s |
| median saving | 0 |
| improved / equal / worsened | 1029 / 277 / 1094 |
| improved rate | 42.875% |
| Spearman rho | 0.202602054 |
| Spearman p | 1.19087058e-23 |
| Pearson r | 0.032320243 |
| Pearson p | 0.113432688 |

- Spearman は **弱いが明瞭な正の順位関係**
- Pearson は有意な線形関係を示さない
- **p 値が小さいことと効果量が強いことを混同しない**
- N=2400 が大きいため、弱い相関でも p 値が非常に小さくなり得る

**VOT 五分位:**

| 五分位 | mean saving (s) | median | improved |
|--------|----------------:|-------:|----------|
| Q1 | -1.256250 | -1 | 146/480 = 30.416667% |
| Q2 | -1.404167 | -1 | 164/480 = 34.166667% |
| Q3 | 0.364583 | 0 | 208/480 = 43.333333% |
| Q4 | 0.914583 | 0 | 236/480 = 49.166667% |
| Q5 | 1.947917 | 1 | 275/480 = 57.291667% |

- 改善率は Q1 から Q5 へ **単調増加**
- 平均 saving は Q1 から Q2 でわずかに低下するため **完全単調ではない**
- Q2 から Q5 は増加
- Q5−Q1 mean saving 差: **3.204167 s**

**解釈:**

- clearance=0 では VOT 順位が高いほど最終短縮順位も高くなる傾向が clearance=1 より明瞭
- ただし **最終旅行全体の短縮は buyer 局所効果と同一ではない**
- 単一 seed のため一般化しない

### 32.5 参加車の排他的取引経験分類

**analysis script:** `research_scripts/analyze_tvt_mp_clearance_0_vot_trade_role_and_q5.py`

参加 Vehicle 2400 台を次へ **排他的** に分類した。

| 分類 | 定義 | 件数 |
|------|------|-----:|
| buyerのみ | `buyer_count > 0` かつ `seller_count == 0` | 712 |
| sellerのみ | `buyer_count == 0` かつ `seller_count > 0` | 739 |
| buyer・seller双方 | `buyer_count > 0` かつ `seller_count > 0` | 716 |
| 取引未経験 | `buyer_count == 0` かつ `seller_count == 0` | 233 |
| 合計 | | 2400 |

**VOT と role 選別:**

| 項目 | Q1 | Q5 |
|------|----:|----:|
| buyer経験率 | 79/480 = 16.46% | 417/480 = 86.88% |
| seller経験率 | 425/480 = 88.54% | 85/480 = 17.71% |
| 取引未経験率 | 39/480 = 8.12% | 53/480 = 11.04% |

| 相関 | rho | p |
|------|----:|--:|
| VOT vs `buyer_count` | 0.5461134458 | 1.133661e-186 |
| VOT vs `seller_count` | -0.5883832968 | 1.460434e-223 |

**機械判定:**

- buyer 経験率は Q1 から Q5 へ単調非減少
- seller 経験率は Q1 から Q5 へ単調非増加
- 平均 `buyer_count` は単調非減少
- 平均 `seller_count` は単調非増加
- 改善率は単調非減少
- 取引未経験率は **完全単調ではない**
- 平均 `waiting_saving` は Q1 から Q2 で隣接違反

**研究上の解釈:**

- 高 VOT 車を buyer へ、低 VOT 車を seller へ選別する機構は **明瞭に作動**
- **role 選別の成功と FCFS 比旅行全体の改善保証は別問題**
- 単一 seed であり、相関係数・割合を一般化しない

### 32.6 Q5および最上位層

Q5 は participating 2400 台を `(true_vot_per_second, vehicle_name)` 昇順で並べた末尾 480 台。Q5-Top 5% は Q5 の末尾 120 台。Q5-Top 1% は Q5 の末尾 24 台であり、**Top 5% の部分集合**である。排他分割ではない。

#### 32.6.1 Q5全体 480台

| 項目 | 値 |
|------|-----|
| VOT範囲 | 1.104687601 .. 39.77987347 |
| buyer経験 | 417 = 86.88% |
| seller経験 | 85 = 17.71% |
| buyerのみ | 342 = 71.25% |
| sellerのみ | 10 = 2.08% |
| buyer・seller双方 | 75 = 15.62% |
| 取引未経験 | 53 = 11.04% |
| `buyer_count`合計 | 923 |
| `buyer_count`平均 | 1.922916667 |
| `seller_count`合計 | 93 |
| `seller_count`平均 | 0.19375 |
| mean saving | 1.947916667 s |
| median saving | 1 s |
| improved / equal / worsened | 275 / 54 / 151 |
| improved rate | 57.29% |

#### 32.6.2 Q5-Top 5% 120台

| 項目 | 値 |
|------|-----|
| buyer経験 | 113/120 = 94.17% |
| seller経験 | 6/120 = 5.00% |
| buyerのみ | 107/120 = 89.17% |
| sellerのみ | 0 |
| buyer・seller双方 | 6 |
| 取引未経験 | 7 |
| mean `buyer_count` | 2.141666667 |
| mean `seller_count` | 0.05 |
| mean saving | 1.758333333 s |
| median saving | 2 s |
| improved / equal / worsened | 77 / 7 / 36 |
| improved rate | 64.17% |

#### 32.6.3 Q5-Top 1% 24台

| 項目 | 値 |
|------|-----|
| VOT範囲 | 11.13007859 .. 39.77987347 |
| mean VOT | 20.39900495 |
| median VOT | 16.44086155 |
| buyer経験 | 24/24 = 100% |
| seller経験 | 0 |
| buyerのみ | 24/24 = 100% |
| 取引未経験 | 0 |
| `buyer_count`合計 | 53 |
| mean `buyer_count` | 2.208333333 |
| median `buyer_count` | 2 |
| mean saving | **-1.375 s** |
| median saving | -0.5 s |
| improved / equal / worsened | 11 / 1 / 12 |
| improved rate | 45.83% |

**重要な解釈:**

- 最上位 1% を buyer へ選別する機構は **非常に明瞭**
- それでも最終 FCFS 比で **平均悪化**
- **「Top 1% が一般に悪化する」とは結論しない**
- 24 台という小標本かつ単一 seed の事例
- 「高 VOT・buyer のみでも最終旅行全体の FCFS 比短縮は保証されない事例がある」とする

### 32.7 最上位1%のroute比較

**analysis script:** `research_scripts/analyze_tvt_mp_clearance_0_top_1_percent_fcfs_tvt_route_comparison.py`

- 対象 24 台は全車 buyer のみ、`seller_count` 合計 0
- exact same route: **15 台**
- different route: **9 台**

| 区分 | 台数 | improved / equal / worsened | mean saving (s) | 合計 saving (s) |
|------|-----:|-----------------------------|----------------:|----------------:|
| 同一ルート | 15 | 7 / 1 / 7 | 0.06666666667 | 約 +1 |
| 異経路 | 9 | 4 / 0 / 5 | -3.777777778 | 約 -34 |
| 全24台 | 24 | 11 / 1 / 12 | -1.375 | -33 |

- mean Route-Conditional waiting saving: **-1.375 s**
- mean detour difference: **0**
- `buyer_count` vs `waiting_saving`: rho=**-0.1139121299**、p=**0.5961170**

**解釈:**

- Top 1% 全体の平均悪化は数値上、主として異経路 9 台に集中
- ただし同一ルートでも **7 台悪化**しているため、経路差だけでは全てを説明できない
- 既存正式出力には FCFS と TVT を Node 単位で直接対応させる通過時刻がない
- 再実行による Node 別診断は現時点では行わないと判断
- 保存済み Visit audit による buyer 局所効果確認へ進んだ

### 32.8 同一ルート悪化7台のbuyer Visit

**analysis script:** `research_scripts/analyze_tvt_mp_clearance_0_top_1_percent_same_route_worsened_buyer_visits.py`

**対象条件（Vehicle 名は手書き固定ではなく、保存済み出力から自動抽出）:**

- VOT Top 1%
- `buyer_count > 0`
- `seller_count == 0`
- FCFS と TVT の `route_audit_identity` 完全一致
- `waiting_saving < 0`

対象が 7 台でなければ分析は停止する。本保存出力では次の 7 台であった。

- `veh_1503`
- `veh_627`
- `veh_1402`
- `veh_484`
- `veh_1020`
- `veh_1274`
- `veh_1229`

**buyer Visit 総数:** 14

**14 Visit すべて:**

- `predicted_time_saving > 0`
- `actual_time_saving > 0`
- `candidate_minus_actual = 0`
- class A `predicted_and_actual_improvement`
- `satisfaction_status` satisfied
- assigned rank と actual passage rank 一致
- formal next と actual next 一致
- predicted next と actual next 一致
- same-inlink FIFO preserved
- predicted improvement だが actual improvement なし: **0**
- actual worsening Visit: **0**
- unavailable: **0**

時間差の定義:

```text
predicted_time_saving = baseline_passage_timestep - candidate_passage_timestep
actual_time_saving    = baseline_passage_timestep - actual_passage_timestep
candidate_minus_actual = candidate_passage_timestep - actual_passage_timestep
```

正は baseline または candidate より早い。

| 集計 | 値 |
|------|-----|
| predicted_time_saving合計 | 18 timestep |
| actual_time_saving合計 | 18 timestep |
| mean | 1.285714286 |
| median | 1 |
| candidate_minus_actual合計 | 0 |
| 最終 waiting_saving合計 | -20 s |
| 最終 mean waiting_saving | -2.857142857 s |
| 最終 median | -4 s |

**Vehicle 別:**

| Vehicle | buyer局所短縮合計 | 最終 waiting_saving (s) |
|---------|------------------:|------------------------:|
| `veh_1503` | +2 | -5 |
| `veh_627` | +3 | -1 |
| `veh_1402` | +2 | -4 |
| `veh_484` | +2 | -1 |
| `veh_1020` | +3 | -4 |
| `veh_1274` | +5 | -4 |
| `veh_1229` | +1 | -1 |

**counterfactual の区別:**

- buyer Visit の baseline は各 TVT 意思決定時点の **局所 baseline**
- FCFS 実走行全体は **別 World**
- buyer Visit の `actual_time_saving` 合計と FCFS 比 final `waiting_saving` を **等しいと要求しない**
- buyer 局所短縮は 14 件全てで実現
- 同一ルートでも、TVT World 内の別地点・別時間帯の交通状態差によって局所利益以上の遅れが生じ得る
- 高 VOT・buyer であることは局所優先を与えるが、FCFS に対する旅行全体短縮を保証しない
- これは直ちに **production 欠陥**や **概念破綻**を意味しない
- FCFS と TVT は他車の取引によって車群、待ち行列、到着時刻が異なる **別 World**
- ただし複数 seed で現象の頻度と大きさを評価する必要がある

分類ラベル（script 内明示。本事例は全 7 台が局所実現かつ最終悪化）:

- `LOCAL_BUYER_EFFECT_REALIZED_BUT_TRIP_WORSENED`
- `LOCAL_BUYER_EFFECT_NOT_REALIZED`
- `MIXED_LOCAL_BUYER_EFFECT`
- `UNAVAILABLE`

### 32.9 nonparticipating Vehicle 600台

**analysis script:** `research_scripts/analyze_tvt_mp_clearance_0_nonparticipating_fcfs_vs_tvt.py`

#### 32.9.1 入力成立

- nonparticipating **600 台**
- `buyer_count=0`
- `seller_count=0`
- `transaction_count=nonparticipating_count`
- `buyer_evaluated_count=0`
- `seller_evaluated_count=0`
- TVT と FCFS で cohort、VOT、OD、departure、OD minimum 一致
- Vehicle 単位 waiting 分解恒等成立

#### 32.9.2 全体

| 項目 | 値 |
|------|-----|
| FCFS mean actual travel time | 124.7983333 s |
| TVT mean actual travel time | 124.9383333 s |
| mean travel_time_saving | -0.14 s |
| FCFS mean OD waiting | 20.81833333 s |
| TVT mean OD waiting | 20.95833333 s |
| mean waiting_saving | -0.14 s |
| median | 0 |
| minimum | -77 |
| maximum | 70 |
| improved / equal / worsened | 250 / 76 / 274 |
| improved rate | 41.6667% |
| equal rate | 12.6667% |
| worsened rate | 45.6667% |
| FCFS Route-Conditional mean | 19.53833333 s |
| TVT Route-Conditional mean | 20.07833333 s |
| mean Route-Conditional saving | -0.54 s |
| FCFS mean detour | 1.28 s |
| TVT mean detour | 0.88 s |
| mean detour difference | -0.4 s |
| detour increase / equal / decrease | 8 / 575 / 17 |
| exact same route | 373/600 = 62.1667% |
| different route | 227/600 = 37.8333% |

- mean travel time worsening は FCFS mean travel time の約 **0.112%**
- mean waiting worsening は FCFS mean waiting の約 **0.672%**

#### 32.9.3 participatingとの比較

| cohort | mean waiting_saving (s) |
|--------|------------------------:|
| participating | +0.1133333333 |
| nonparticipating | -0.14 |
| 差（nonparticipating − participating） | -0.2533333333 |

- 改善率と悪化率は両 cohort でほぼ同じ
- nonparticipating に **大きな平均損失は確認されない**
- ただし単一 seed なので一般化しない
- **nonparticipating 車は制度的に犠牲になった、とは書かない**

#### 32.9.4 VOT

- VOT vs `waiting_saving` Spearman rho=**-0.03107352246**、p=**0.4474106235**
- 有意な順位関係なし
- VOT 五分位結果は非単調
- nonparticipating は VOT による直接優遇の対象ではなく、この結果は設計と整合

#### 32.9.5 trade scope経験

`nonparticipating_count` は、その Vehicle が trade scope へ **nonparticipating party** として含まれた回数である。buyer・seller にはならない。

| 回数 | 台数 | mean saving (s) |
|------|-----:|----------------:|
| 0回 | 488 | +0.1413934426 |
| 1回 | 96 | -1.09375 |
| 2回 | 15 | -2.8 |
| 3回 | 1 | -6 |

- 経験者: **112 台**
- 延べ nonparticipating Visit: **129 件**
- 112 台と 129 件の差は重複 Visit による
- 内訳: 96 台×1回=96、15 台×2回=30、1 台×3回=3。合計 **112 台・129 件**
- `nonparticipating_count` vs `waiting_saving`: rho=**-0.0582748857**、p=**0.1539629219**
- 小標本区分があるため、経験回数増加で不利益増加と **断定しない**

#### 32.9.6 Visit audit局所外部効果

- `role=nonparticipating`: **129 行**
- actual observed: 129
- predicted observed: 129
- `candidate_minus_actual`: 全 129 件 **0**
- `baseline_minus_candidate`: 0 が 127、負が 2、正が 0、合計 **-2 timestep**
- `baseline_minus_actual` も同じ
- FIFO false: **0**
- 直接的局所外部効果はほとんど 0
- 最終 FCFS 比の Vehicle 効果をこの 2 timestep だけで説明しない
- 局所 baseline と FCFS 実走行は異なる counterfactual
- 既存出力だけでは FCFS と TVT の Node 別時刻比較はできない

#### 32.9.7 経路

| 区分 | 台数 | mean saving (s) |
|------|-----:|----------------:|
| same route | 373 | -0.6032171582 |
| different route | 227 | +0.6211453744 |

- 同一経路の detour difference は 0
- 異経路では mean Route-Conditional saving **-0.436123348 s**、mean detour difference **-1.057268722 s**
- TVT 側 detour 短縮が最終 saving を改善方向へ動かした
- nonparticipating 平均差の中心は **同一経路上の交通状態差**

### 32.10 30反復の研究目的

**確定:** 30 反復の目的は、同一の固定交通を 30 回繰り返すことではない。

各反復を、同じネットワーク・同じシナリオ定義の下で発生する **独立した一日の交通実現**として扱う。

**シナリオとして固定する候補:**

- network
- Vehicle 投入台数
- departure time window
- OD 生成規則
- VOT 分布
- nonparticipation 率
- clearance
- TVT-MP 設定
- candidate Visit 上限
- baseline horizon
- 比較方式

**反復ごとに変える外生実現:**

- OD
- departure time
- VOT assignment
- participating / nonparticipating assignment
- traffic・route-choice 関連乱数

**目標:**

- 日々異なる OD、出発時刻、VOT、参加構成、交通状態を含める
- 想定した生成分布とシナリオ範囲内で、平均的に期待できる効果と日間変動を評価する
- 「どんな交通状態でも」と一般化せず、「設定した分布・需要規模・ネットワーク範囲内」と限定する

**同一反復内:**

- FCFS と TVT-MP へ同じ Vehicle 名、OD、departure time、VOT、cohort を与える
- 比較方式だけを変える
- 同じ日の FCFS 対 TVT として対応差を計算する

**主分析候補:**

```text
ΔAWT[r]  = TVT AWT[r]  - FCFS AWT[r]
ΔAWWT[r] = TVT AWWT[r] - FCFS AWWT[r]
```

負なら TVT が小さい。30 個の **paired difference** について mean、variance、standard deviation、median、minimum、maximum、95% confidence interval、改善反復数を示す。

厳密な Vehicle-level paired interpretation や route-level paired interpretation は、経路選択乱数対応の **原典監査後**に確定する。

**30 反復は現在の seed 体制でも必要である。** seed 体制改善は 30 反復の代替ではなく、各反復の方式差をより純粋に解釈するための **追加統制**である。複数 seed と seed 設計改善は併用する。

### 32.11 seed系列分離の候補

現時点の設計候補。**未確定・未実装。** 既存 **§26** の deterministic tiebreaker、乱数源分離、common random numbers、legacy mode を参照し、重複を最小化する。本節は §26 の未採用状態を覆さない。

**系列候補:**

- `od_seed`
- `departure_seed`
- `vot_seed`
- `participation_seed`
- `traffic_seed`
- 必要な場合だけ tiebreaker 関連 seed

**seed 用途を分ける目的:**

- OD 生成の乱数消費数変更が VOT へ波及しない
- departure 生成変更が participation へ波及しない
- participation 変更が traffic route-choice 乱数へ波及しない
- 各外生要因を個別に再現・監査できる
- 同一反復の FCFS と TVT で外生条件を対応させる

**未確定:**

- 具体的な seed 生成方式
- NumPy `SeedSequence` 等の採否
- traffic seed の内部分離
- route-choice RNG の変更要否
- tiebreaker の決定論化
- legacy mode の具体化
- production 統合
- 30 反復 seed 台帳
- 30 反復実行 script・集計器

### 32.12 Vehicle plan SHA256

誤解が生じないよう明示する。

- SHA256 は **seed ではない**
- SHA256 と SHA257 という連番ではない
- SHA256 は入力 data から作る **指紋**
- 同じ Vehicle plan なら同じ SHA256 値
- OD や departure time 等が違えば異なる SHA256 文字列
- 例として異なる反復の双方が SHA256 方式を使うが、hash 値は異なる
- 反復間で Vehicle plan が異なるなら SHA256 が異なるのは **正常**
- 同一反復内の FCFS と TVT-MP では同じ Vehicle plan を必要とするため SHA256 **一致を要求する**
- 同様に VOT assignment、participation assignment 等も hash で監査できる
- hash は同一入力確認用であり、結果を生成する seed ではない

### 32.13 最初の経路分岐とseed交絡

今回の主要問題。**seed 交絡が実際に原因であるとはまだ断定しない。** current traffic seed が不正であるとも書かない。route 差が全て乱数差であるとも、全て交通状態差であるとも書かない。

**懸念:**

同じ traffic seed を FCFS と TVT-MP へ与えても、両方式で乱数呼出順・回数が変われば、同じ Vehicle の経路選択へ同じ乱数値が割り当てられる保証はない可能性がある。

TVT-MP では以下が差を生み得る。

- order exchange
- Node 到着時刻の変化
- Vehicle 処理順
- route choice 呼出機会
- World copy
- baseline 仮想 World
- Candidate 仮想 World
- tiebreaker 付与
- 別 Vehicle の乱数消費

**研究上の主要な考え:**

- 同一 Vehicle の FCFS 対 TVT 経路比較では、**最初の経路分岐の理由が重要**
- 最初の分岐時に同じ乱数入力、同じ候補 Link 順序、対応可能な選択機会であり、交通状態・route preference・候補コストが異なるため別 Link を選んだなら、方式による交通状態差として説明しやすい
- 最初の分岐時に使った乱数値自体が異なるなら、交通状態差と乱数列割当て差を分離できず、Vehicle 単位の説明力が弱い
- 最初に経路が分岐した後は、到達 Node、時刻、候補集合、交通状態が異なる別軌道になる
- したがって分岐後の全乱数を一対一対応させることは **必須としない**
- **最初の対応可能な経路分岐までの乱数対応を主要監査対象とする**

**最初の分岐監査に必要な情報候補（監査設計候補。実装済みと書かない）:**

- `replicate_id`
- method
- `vehicle_name`
- `route_choice_index`
- decision node
- decision timestep
- ordered candidate link names
- candidate route preferences または cost
- random draw
- selected link
- 分岐前 route history

### 32.14 keyed randomizationの位置づけ

- keyed randomization は **未採用**
- **未実装**
- production 変更は行っていない
- 現行 UXsim の原典監査前に採用を決めない
- **必須であるとは書かない**

**採否基準:**

- 現行 seed 方式で、最初の対応可能な経路分岐まで同一 Vehicle へ同じ乱数入力を保証できるなら、keyed randomization は **不要**
- 保証できない場合、Vehicle 名・route choice index・replicate ID 等に紐づけた keyed randomization を検討する
- keyed randomization を導入しても、候補集合・コストが異なれば別経路になるのは正常
- 経路を方式間で強制的に同一化しない
- 正当な交通状態差による経路分岐を消さない
- UXsim 本来の route choice 挙動を不必要に変更しない
- 導入は高難度であり、既存挙動、再現性、回帰、分布を検証する必要がある

**難易度:**

- 現時点では seed 改変全体を「普通に高い」と評価
- 用途別 seed 分離だけで目的を達成できれば「中くらい」へ下がり得る
- keyed randomization や route-choice 本体変更が必要なら「極めて高い寄り」へ上がり得る

**可逆性:**

- 読取り専用原典監査を先に行う
- 既存 production を直接破壊的に変更しない
- 新 branch または独立 trial で実装
- 既存 seed 方式を **legacy/default** 経路として残す
- 新方式は明示設定でのみ有効化する候補
- 既存 Reference・固定 seed 回帰を維持
- 問題時は新規変更を破棄し、既存正常 commit へ戻せる
- Git 操作は利用者のみが行う

§26 の legacy mode 候補（`legacy_sequential` / `dedicated_rng` / `deterministic_visit_key`）は本節の候補と併読する。本節は §26 の未採用状態を変更しない。

### 32.15 次の読取り専用原典監査

**次作業は実装ではない。読取り専用原典監査である。** production 変更をしない。

最低限確認する事項:

1. UXsim の route choice で乱数を使用する具体的箇所
2. `route_pref` 更新と outlink 選択の処理
3. `hard_deterministic_mode=False` 時の確率選択
4. candidate outlink の列挙順
5. 同一 Vehicle の route choice 機会を何で識別できるか
6. route choice index を安定的に定義できるか
7. `W.rng`、`order_control_rng`、Python `random`、NumPy RNG 等の使い分け
8. Vehicle 初回 tiebreaker と再訪 tiebreaker の乱数源
9. FCFS と TVT-MP で route-choice 乱数の呼出順・回数が変わり得る箇所
10. World copy 時の RNG state コピー方法
11. baseline 仮想 World・Candidate 仮想 World の RNG state
12. 仮想 World 内の乱数消費が実 World の RNG state へ波及するか
13. copy された RNG object が共有参照か独立コピーか
14. 仮想計算結果から実 World へ戻される乱数関連 state の有無
15. 最初の経路分岐まで既存方式で同一乱数入力を保証できるか
16. 保証できない場合、最小の監査追加だけで原因識別できるか
17. keyed randomization が本当に必要か
18. production 変更なしの独立診断で確認可能か
19. 既存 §26 設計と最新要件の整合
20. 実装する場合の回帰範囲・legacy mode・移行手順

**未確認理由:** 原典コードの該当箇所をまだ読取り監査していない。

現時点では次が未確認である。

- 原典コード未監査
- route choice の乱数呼出箇所・順序は未確認
- World copy の RNG 共有・独立性は未確認
- 最初の分岐まで同じ乱数値が保証されるか未確認
- keyed randomization の必要性は未確認
- production 改修要否は未確認

「資料未入手」ではない。**原典コードの該当箇所をまだ読取り監査していない。**

### 32.16 最新再開地点

**確定:**

- clearance=0 正式 trial 実行・独立確認完了
- participating VOT・role・Q5・Top 1% 分析完了
- Top 1% route 比較完了
- 同一ルート悪化 7 台の buyer Visit 局所実現確認完了
- nonparticipating 600 台分析完了
- 30 反復の研究目的確定
- 最初の分岐における seed 交絡問題を次の監査対象とすることを確定

**未確定:**

- clearance=1 または clearance=0 高需要のどちらを中心シナリオとするか
- clearance=0 高需要条件
- seed 系列の具体的実装
- route choice RNG 対応方法
- keyed randomization 採否
- production 変更要否
- 30 反復 seed 台帳
- 30 反復実行 script・集計器
- 正式な paired interpretation の範囲

**次の直接作業:**

- UXsim route choice、RNG、World copy、TVT baseline / Candidate 仮想 World に関する **読取り専用原典監査**
- production 変更をしない
- 原典監査結果を詳細設計メモへ追記してから、実装要否を判断する

**進捗:** `ORDER_EXCHANGE_PROGRESS_4.md` **§21.9.19**

**Git 操作は利用者が行う。**

### 32.17 FCFS対TVT-MP route-choice乱数対応の原典監査結果

**執筆日:** 2026-11-14

**進捗参照:** `ORDER_EXCHANGE_PROGRESS_4.md` **§21.9.20**

**既存記録との関係:** 本 §32.1〜§32.16 および進捗 **§21.9.19** は、原典監査前の記録として **削除・書換えしない**。当時の「原典コードの該当箇所をまだ読取り監査していない」は **当時の事実**である。監査結果の正本は **本 §32.17**、4方式共通方針は **§32.18**、監査後の再開地点は **§32.19**。

**関連既存 commit:** `88d99e5`
`document 3000-vehicle clearance-0 FCFS-TVT results, single-seed top-1% worsening with TVT, and seed audit plan`

**検索語:** NOT_GUARANTEED_BY_CURRENT_CODE、NO_DIRECT_VIRTUAL_TO_REAL_RNG_CONTAMINATION_FOUND、keyed randomization暫定分類2、W.rng、order_control_rng、Node.generate、route_next_link_choice、record_order_control_node_arrival、route_search_all、DUO noise、_transfer_normal_merge、World.copy、pickle.dumps、pickle.loads、最初の経路分岐、common random numbers、production変更なし診断。

#### 32.17.1 監査目的

同じ初期 traffic seed を使用した FCFS と TVT-MP で、同一 Vehicle の **最初の対応可能な経路分岐**時に、同じ route-choice random draw が使われることが現行コードで保証されるかを確認した。

区別したかった原因は次の2つである。

1. 同じ乱数入力の下で、交通状態、route preference、候補 Link の weight 等が異なったため、別 Link を選択した
2. 実 World の逐次乱数 stream の消費順・回数が方式間でずれ、同一 Vehicle が異なる random draw を受けたため、別 Link を選択した

最初の経路分岐後は、経路、到達 Node、到達時刻、候補集合、route-choice 回数、交通状態が異なる別軌道へ進む。したがって研究上の主要監査対象は **最初の対応可能な経路分岐まで**とする。分岐後の全乱数を方式間で一対一対応させることは必須としない。

**断定しないこと:** seed 交絡が過去の特定 Vehicle の経路差の実原因だったこと、全ての経路差が乱数差だったこと、全ての経路差が交通状態差だったこと、keyed randomization が必須であること、production 欠陥が確認されたこと。今回確定したのは、現行コードによる同一 draw の **一般保証がない**ことと、診断・共通基盤設計が必要なことである。

#### 32.17.2 Executive conclusion

**全体判定:** `NOT_GUARANTEED_BY_CURRENT_CODE`

意味:

- baseline／Candidate 仮想 World の乱数消費が、実 World の `W.rng` を直接進める経路は確認されなかった
- 仮想 World から実 World への明示的な RNG または RNG state の書戻しも確認されなかった
- ただし実 World では、複数の処理が同一の逐次 `W.rng` stream を消費する
- FCFS と TVT-MP で交通イベント順、待ち時間、到着順、通過順、経路選択回数が変わると、同一 Vehicle が受け取る `W.rng` 上の乱数値も変わり得る
- 同じ初期 `random_seed` だけでは、同一 Vehicle の最初の対応可能な経路分岐時に同じ random draw が使われることは保証されない

**仮想 World 判定:** `NO_DIRECT_VIRTUAL_TO_REAL_RNG_CONTAMINATION_FOUND`

この表現は「検索・原典確認範囲で直接汚染経路が確認されなかった」という意味で用いる。あらゆる将来コードや未読外部処理を含む絶対証明ではない。

**keyed randomization の現時点の分類:** **暫定分類2**

- 現行方式では同じ乱数入力が保証されない
- production ファイルを変更しない診断により原因識別できる **設計可能性**はある
- ただし診断方法自体が **未設計・未実装・未検証**である
- 診断の安全性・結果不変性・必要情報取得を検証後に分類を確定する
- したがって keyed randomization が必須とは現時点で判断しない
- **未採用・未実装**の状態を維持する
- 経路を方式間で強制同一化しない

#### 32.17.3 実Worldの経路選択

**A. origin outlink choice**

| 項目 | 値 |
|------|-----|
| file | `uxsim/uxsim.py` |
| class | `Node` |
| method | `generate` |
| 主要行 | 356〜424、特に 384〜424 |

事実:

- `hard_deterministic_mode=False` では `W.rng.choice` を使用する
- outlink 受入れ可否を判定する **前** に `choice` を行う
- 選択した outlink が受入れ不能でも、`choice` による乱数消費は既に発生している
- 受入れ不能ならその Node からの流入処理を `break` する
- 次 timestep に再試行されるため、出発待ちが方式間で異なれば乱数消費回数も変わり得る
- 1 Node・1 timestep では outlink lane 合計を上限として loop する

**B. in-trip next-link choice**

| 項目 | 値 |
|------|-----|
| file | `uxsim/uxsim.py` |
| class | `Vehicle` |
| methods | `update`、`route_next_link_choice` |
| 主要行 | `update` 3174〜3220、`route_next_link_choice` 3738〜3764 |

事実:

- Vehicle が Link 終端に達し、destination でない場合、`route_next_link_choice` を呼ぶ
- `hard_deterministic_mode=False` では `W.rng.choice` を使用する
- Vehicle が Link 終端から通過できず、次 timestep でも終端に残れば、次 timestep にも `route_next_link_choice` を再度呼び得る
- `Node._finish_node_transfer` で `incoming_vehicles` が各 timestep に clear される
- 待機中の再登録に伴い、次 Link が毎 timestep 再抽選され得る
- したがって経路選択回数は、通過待ち timestep 数に依存し得る

**C. ordered candidate outlinks**

事実:

- 既定では `Node.outlinks.values()` の登録順
- `links_prefer` との交差がある場合は Link 名昇順へ sort
- `links_avoid` との交差がある場合も除外後に Link 名昇順へ sort
- `specified_route` の場合は固定 route を用い、通常の確率選択を行わない

解釈:

- 静的 network と同一 prefer/avoid 条件なら候補 Link 順は方式間で一致しやすい
- 今回の主要問題は候補順だけでなく、choice 直前の `W.rng` state と preference vector も方式間で異なり得ることである

**D. route-choice ordinal**

事実:

- 現行 production には `route_choice_index` という既存 field はない
- `order_control_visit_id` は Node Visit 用であり、route-choice 回数ではない
- `log_t_link` は Link 進入履歴を記録するが、Link 終端待機中の毎 timestep 再抽選は記録しない
- 最初の分岐診断には診断側で route-choice ordinal を数える必要がある

#### 32.17.4 同一W.rngを消費する処理

**World 初期化**

| 項目 | 値 |
|------|-----|
| file | `uxsim/uxsim.py` |
| class | `World` |
| method | `__init__` |
| 主要行 | 4152〜4158 |

事実:

- `W.rng = np.random.default_rng(seed=random_seed)`
- `W.order_control_rng` は同じ `random_seed` を基に `SeedSequence.spawn` で生成される別 Generator
- `W.random_seed` へ初期 seed を保存する

**実 World で同じ `W.rng` を消費する主要処理:**

1. origin outlink choice
2. in-trip next-link choice
3. `RouteChoice.route_search_all` の DUO noise（`uxsim/uxsim.py` 3995〜4024、特に 4014）
4. 通常 merge の outlink shuffle（`Node._transfer_normal_merge` 2328）
5. 通常 merge の Vehicle choice（同 2348）
6. Vehicle initial color（3109）
7. order-control 初回 arrival tiebreaker
8. 一部の自動 name 変更（auto_rename、3140）
9. demand helper

**方式比較への影響:**

- Vehicle color は通常 simulation 開始前であり、同じ Vehicle 生成条件なら対応しやすい
- demand helper は Vehicle plan 生成時の処理であり、同一 plan を方式間で共有すれば simulation 途中の交絡とは区別できる
- origin choice、in-trip choice、DUO noise、通常 merge、初回 arrival tiebreaker は simulation 途中の stream 位置をずらし得る
- **signalized UXsim** では通常 merge を使用し得る
- FCFS、BATCH、TVT-MP の order-control eligible Node では `Node.transfer` の方式分岐により通常 merge とは別処理へ進む
- したがって 4 方式間では、方式固有の通過処理だけでなく、通常 merge を使うか否か自体も `W.rng` 消費差を生み得る

#### 32.17.5 order-control arrival tiebreaker

| 項目 | 値 |
|------|-----|
| file | `uxsim/uxsim.py` |
| class | `Vehicle` |
| method | `record_order_control_node_arrival` |
| 主要行 | 3570〜3640、特に 3614〜3627 |

事実:

- 同一 Visit 内の再登録では `arrival_time` 設定済みなら return し、追加乱数を消費しない
- Vehicle がその Node へ初めて到着する Visit では `W.rng.random` を使用する
- 再訪 Visit では `W.order_control_rng.random` を使用する
- `route_next_link_choice` の直後に `record_order_control_node_arrival` が呼ばれる
- 初回到着では route choice と arrival tiebreaker が同じ `W.rng` stream を連続して消費し得る
- `W.order_control_rng` の分離は再訪 tiebreaker だけに効く
- 初回 tiebreaker と route choice の交絡は現行コードで残る

研究上の意味:

- 最初の経路分岐以前でも、他車の初回 Node 到着順が方式間で変われば、その後の route-choice draw の stream 位置がずれ得る
- 同じ traffic seed だけでは **strict common random numbers** にならない

#### 32.17.6 World copyと仮想World

**A. `World.copy`**

| 項目 | 値 |
|------|-----|
| file | `uxsim/uxsim.py` |
| method | `World.copy` |
| 主要行 | 5654〜5663 |

事実: dill による `pickle.dumps`／`pickle.loads` で World を複製する。

**B. baseline fork**

file: `uxsim/order_control_baseline_driver.py`

主要機能: `serialize_baseline_real_world_snapshot`、`build_baseline_fork_from_serialized_world`、`_prepare_baseline_fork`、`_complete_baseline_fork_after_registration`

主要行候補: 242〜320、412 前後、470〜528、552 以降

事実:

- `real_W` を `pickle.dumps` して bytes 化
- `pickle.loads` で `fork_W` を作成
- `fork_W is real_W` を拒否
- Vehicle、Node、Link registry 共有も拒否
- `fork_W.exec_simulation` だけを baseline horizon 分進める
- `real_W` の `T`、`TIME`、collector、observer の不変確認を行う
- 現行の `real_W` unchanged validation は RNG state 自体を明示比較していない

**C. Candidate local World**

files:

- `uxsim/order_control_tvt_mp_candidate_local_state.py`
- `uxsim/order_control_tvt_mp_local_virtual_calculation_set.py`
- `uxsim/order_control_tvt_mp_candidate_local_vehicle_advance.py`

事実:

- baseline fork result が保持する serialized real World snapshot bytes を使用する
- 各 Candidate は `pickle.loads` により独立した local World を作る
- Candidate 間で World object を共有しない
- Candidate rollback は `local_world.rng` と `local_world.order_control_rng` の state を保存・復元する
- rollback は local World 内だけを対象とする
- 仮想 World の RNG state を `real_W` へ書き戻す処理は確認されなかった

**D. 独立 Terminal probe（補助確認）**

- dill で複製した NumPy Generator は別 object
- 複製直後は同じ state
- copy 側で draw しても real 側 state は変わらない
- 同じ snapshot から作った複数 copy は同じ初期 state を持つが、互いに独立して進む

**仮想 World 判定:** `NO_DIRECT_VIRTUAL_TO_REAL_RNG_CONTAMINATION_FOUND`

限定:

- 現行原典と確認済み driver 経路において、直接共有・書戻しが確認されなかったという判定
- baseline unchanged validation に RNG state 比較がないこと自体は改善候補になり得るが、現行 pickle 構造から直ちに直接汚染があるとは言えない

#### 32.17.7 TVT-MP driverの実World RNG直接消費

| 項目 | 値 |
|------|-----|
| file | `uxsim/order_control_tvt_mp_driver.py` |
| method | `run_tvt_mp_driver` |
| 主要行 | 76〜180 |

確認対象の段階: baseline fork、arrived confirmation、leading nonparticipating confirmation、right-of-entry selection、candidate generation、FIFO inspection、local virtual calculation、economics、candidate selection、payment、final rank、atomic apply。

確認結果:

- 読取りおよび検索範囲では `real_W.rng` または `real_W.order_control_rng` を直接 draw する処理は見つからなかった
- 仮想 World 内部の RNG state 操作は local World を対象とする
- Candidate 最終同率選択は `real_W.rng` を使わず、seed 材料から局所 Generator を作る
- 実 World RNG への明示的な書戻し代入は検索結果 0 件

ただし、全将来コードや外部 `user_function` まで含む絶対否定とはせず、今回確認した production 経路での結論とする。

#### 32.17.8 Candidate最終同率選択

file: `uxsim/order_control_tvt_mp_candidate_selection.py`

主要箇所: `select_tvt_mp_candidates`、`_build_seed_material_integers`、`_build_local_selection_rng`、`_select_index_with_local_rng`

主要行候補: 76〜106、844〜955

事実:

- `real_W.rng` と `real_W.order_control_rng` を使用しない
- `World.random_seed`、`World.T`、Node 名、sorted candidate identity 等を seed 材料へ含める
- NumPy `SeedSequence` と `default_rng` で一時的な局所 Generator を作る
- 同率候補選択は global sequential `W.rng` stream へ影響しない
- これは route choice 全体の keyed randomization ではなく、Candidate 同率選択だけの局所設計である

#### 32.17.9 最初の経路分岐までの保証判定

| 項目 | 判定 |
|------|------|
| 同一 Vehicle 名 | 同一 plan・同一生成順なら `GUARANTEED`。auto rename 等の例外あり |
| 分岐前 route history | `CONDITIONALLY_GUARANTEED` |
| 同じ route-choice 回数 | `NOT_GUARANTEED` |
| 同じ decision Node | 分岐前 route history 一致時のみ `CONDITIONALLY_GUARANTEED` |
| 同じ ordered candidate Link list | 静的 network・同一 prefer/avoid なら `CONDITIONALLY_GUARANTEED` |
| 同じ route preference vector | `NOT_GUARANTEED` |
| choice 直前の同じ `W.rng` state | `NOT_GUARANTEED` |
| 同じ random draw | `NOT_GUARANTEED` |
| 同じ selected Link | `NOT_GUARANTEED` |

**全体判定:** `NOT_GUARANTEED_BY_CURRENT_CODE`

補足:

- 両方式の実 World 履歴が bit 単位で同一の区間では、同じ初期 seed から始まった `W.rng` state も一致し得る
- しかしこれは現行コードによる一般保証ではなく、履歴同一性という条件付き結果
- 最初の順位変更、待ち時間差、到着順差、merge 差、初回 tiebreaker 発生順差等の後は保証できない
- 最初の route 分岐時には、異なる preference と異なる draw の両方が原因候補になり得る
- どちらが起きたかは現行正式出力だけでは分離できない

#### 32.17.10 production変更なしの最小診断

**目的:** 最初の対応可能な経路分岐が、(1) 同じ `W.rng` state／同じ draw の下で preference 等が異なった結果か、(2) `W.rng` stream 位置が既に異なっていた結果か、を識別する。

production ファイルを変更しない診断には **設計可能性**がある。ただし具体的方法は **未確定・未実装・未検証**である。単純な method 前後 wrapper だけで十分とは **確認されていない**。診断なし／ありの正式結果完全一致を小規模 trial で確認するまで、原因識別可能性を確定しない。診断 script はまだ **未作成・未実装**。3,000 台再実行へ直ちに進まない。

**2026-11-14 最新参照:** 本節は診断実装前の歴史的記録である。透過 proxy と diagnostic wrapper は後に **§32.20** で実装し、第一層・第二層で診断なし／ありの完全一致が成立した。production seed/RNG 改修はなお未着手。最新結果は **§32.20**。

記録候補: method、`vehicle_name`、route-choice ordinal、origin choice または in-trip choice、decision Node、decision timestep、ordered candidate Link names、preference vector、normalized probability、RNG state fingerprint immediately before draw、selected Link、RNG state fingerprint immediately after draw、分岐前 route history、arrival tiebreaker event、method 名。

**重要な禁止:**

- 記録用に追加の random draw を発生させない
- `random()` を別途呼んで値を確認しない
- production method の choice は実際に 1 回だけ実行する
- simulation 結果を変えない

**A. `Node.generate`**

- 1 回の `Node.generate` 呼出し中に、outlink lane 数や generation queue の状態に応じて複数回の `W.rng.choice` が呼ばれ得る
- `Node.generate` 全体の前後 RNG state だけでは、個々の origin choice 直前・直後の state を分離できない
- 受入れ失敗時に選択された outlink は、method 終了後の通常状態から直接取得できない場合がある
- したがって、`Node.generate` の外側を単純に wrapper 化するだけで完全な event 記録が可能とは **未確認**
- method 全体の前後 state だけでは不足する可能性が高い
- 個々の choice を追加 draw なしで捕捉する方法を設計する必要がある

**B. `Vehicle.route_next_link_choice`**

- 1 回の呼出しで通常 1 回の route choice を行うため、`Node.generate` より単純である
- ただし method 外側の wrapper から、production method 内部で実際に用いられた ordered outlinks、preference vector、normalized probability を直接取得できるとは限らない
- 診断側で同じ式を再計算する場合、それが実際の choice 瞬間と完全に同じ入力だったことを保証する必要がある
- したがって `Node.generate` と `Vehicle.route_next_link_choice` では必要な診断方法が異なり得る

**C. `W.rng.choice` の直接監査**

- NumPy `Generator.choice` を直接 monkey-patch できるかは **未確認**
- 代替として、`W.rng` を透過 proxy object で一時的に包む案があり得る
- ただし proxy が NumPy Generator 互換性、pickle、World copy、object 参照、実行順、結果を変えないことは **未検証**
- 呼出元を route choice、merge、DUO 等へ分類する diagnostic context も必要になる可能性がある

**D. 診断結果不変性**

- RNG state を読むだけなら通常は乱数を消費しない
- しかし wrapper、proxy、method 差替え、追加ログが simulation の処理順、object 参照、pickle、性能、出力を変えないことは **未検証**
- RNG fingerprint 読取りだけで simulation 結果が変わらないことを検証する
- 小規模 trial により、診断なしと診断ありで正式結果が完全一致することを確認する必要がある

設計上の **未確定候補**（いずれも現時点では採用していない）:

- 透過 RNG proxy
- 診断 context
- 診断側 method 差替え
- またはこれらの組合せ
- `W.rng.choice` だけを無差別に捕捉するより、route-choice event の context を method 単位で与える方が呼出元識別には有力
- ただし method wrapper だけで個々の draw 情報を完全取得できるとは **未確認**
- 最初の分岐だけ出力し、その後の大量ログを抑制できる候補
- FCFS と TVT-MP を同じ診断枠で別実行し、event key で対応させる候補。event key の具体的定義は **未確定**

既存正式出力には RNG state、preference vector、route-choice ordinal がないため、診断には再実行が必要。いきなり 3,000 台の長時間正式 run を行わず、まず小規模 trial で診断なし／ありの正式結果完全一致を確認する候補とする。

#### 32.17.11 keyed randomizationの位置づけ更新

**暫定分類2:** 現行方式では最初の分岐まで同一乱数入力は保証されない。production ファイルを変更しない診断により原因識別できる設計可能性はある。ただし診断方法自体が **未設計・未実装・未検証**であり、診断なし／ありの結果完全一致も未確認である。したがって keyed randomization が必須とは現時点で判断しない。最小診断が結果不変で成立することを確認した後に、分類2を確定する。診断が安全に成立しない、または必要情報を取得できない場合は、分類3または別設計へ再評価する。

**2026-11-14 最新参照:** 本節記録時には診断は未実装だった。**§32.20** で第一層・第二層の結果不変性が成立し、「診断が安全に成立するか」という保留条件は小規模反証の範囲で満たされた。3,000台の最初の分岐監査は未実施である。keyed randomization の必要性は未判定であり、**暫定分類2**、未採用・未実装を維持する。最新結果は **§32.20**。

維持事項:

- 未採用
- 未実装
- 経路を方式間で強制同一化しない
- 正当な交通状態差による経路分岐を消さない
- 診断なしに keyed randomization へ進まない

再評価条件（以上の場合に限り、分類3または別設計へ再評価する余地がある）:

- 診断で最初の経路分岐の多くが choice 直前 `W.rng` state 不一致に起因すると確認された場合
- 用途別 RNG 分離後も、route-choice 自身の呼出回数差が最初の対応可能な分岐以前に stream 対応を失わせる場合
- 4 方式共通の paired comparison に必要な説明力を、診断だけでは確保できない場合
- production 変更なし診断が結果不変で成立しない場合
- 個々の route-choice draw を追加消費なしで捕捉できない場合
- method wrapper、RNG proxy、診断 context 等のいずれでも必要な event 対応を安全に構築できない場合

#### 32.17.12 §26との整合

§26 の既存記録は削除・書換えない。

- §26 と今回の監査結果に直接矛盾はない
- §26 は主として arrival tiebreaker、deterministic tiebreaker、dedicated RNG、legacy mode を中心に設計している
- §26 自身も、tiebreaker だけの分離では strict common random numbers にならないと記録している
- 今回の監査により、route choice、DUO noise、merge、初回 arrival tiebreaker が同一 `W.rng` を共有する影響が具体化した
- §26 の方式・用途別乱数 stream 分離案は、4 方式共通 seed/RNG 基盤の有力な叩き台として利用できる
- `legacy_sequential`／`dedicated_rng`／`deterministic_visit_key` は主に arrival tiebreaker mode 候補であり、route-choice RNG mode と混同しない
- 今回の不足は「最初の対応可能な経路分岐までの draw 対応」を明示契約としていなかったこと
- 古い記述を削除せず、最新の参照先を **§32.17〜§32.19** とする

### 32.18 signalized UXsim・FCFS・BATCH・TVT-MP共通seed/RNG基盤の設計方針

**執筆日:** 2026-11-14

seed 改善を FCFS 対 TVT-MP だけの応急処置として設計しない。signalized UXsim、FCFS、BATCH、TVT-MP の 4 方式を方式設定だけで切り替えられる共通実験基盤として設計する。方式別 script へ独立した seed ロジックを重複実装しない。World 共通の seed/RNG 基盤を作り、各方式が必要な RNG を参照する構造を基本候補とする。**未確定・未実装。**

#### 32.18.1 4方式切替構造

| 項目 | 値 |
|------|-----|
| file | `uxsim/uxsim.py` |
| class | `Node` |
| method | `transfer` |
| 主要行 | 2390〜2418 |

既存構造:

- `order_control_type == "fcfs"` → `transfer_fcfs_clearance()`
- `order_control_type == "batch"` → `transfer_batch()`
- `order_control_type == "time_value"` → `transfer_tvt_mp_passage_attempts()`
- それ以外 → `_transfer_normal_merge()`

signalized UXsim は、order-control 方式分岐ではなく通常 merge と signal 設定を使用する。

方式切替は既存 `Node.transfer` 構造を維持する。seed 改善のために `Node.transfer` の方式分岐を壊さない。

#### 32.18.2 共通scenario／外生条件層

反復ごとに独立化する候補:

- `od_seed`
- `departure_seed`
- `vot_seed`
- `participation_seed`

必要に応じて: scenario master seed、`replicate_id`

同一反復内では、4 方式へ次を共通に与える。Vehicle 名、Vehicle 生成順、OD、departure time、VOT assignment、participating/nonparticipating assignment、network、需要規模、その他の外生条件。

監査: Vehicle plan SHA256、VOT assignment SHA256、participation assignment SHA256、network signature、seed manifest。SHA256 は seed ではなく入力指紋である（§32.12）。

#### 32.18.3 simulation内部の用途別RNG層

候補:

- `route_choice_rng`
- `duo_noise_rng`
- `merge_rng`
- `arrival_tiebreaker_rng`
- 必要な方式固有 `method_rng`

目的:

- 初回 arrival tiebreaker の発生回数差が route choice stream をずらさない
- merge 処理の乱数消費が route choice stream をずらさない
- DUO noise が他用途の stream 位置に依存しない
- 方式固有処理の乱数を共通 stream へ混入させない
- 各乱数用途を個別に再現・監査できる

**重要な限定:**

- 用途別 RNG 分離だけでは、同じ `route_choice_rng` を逐次消費する限り、方式間で route-choice 呼出回数が異なれば stream はずれ得る
- したがって用途別分離は有力だが、strict common random numbers を自動的に完成させるものではない
- keyed randomization の必要性は現時点では **暫定分類2** であり、診断方法の成立確認後に再評価する
- route choice を方式間で強制同一化しない

#### 32.18.4 BATCH大幅改修との順序

利用者は BATCH 処理の大幅な手直しを予定している。今回の判断: **4 方式共通 seed/RNG 基盤は、BATCH 大幅改修より先に設計・実装してよい。**

BATCH 改修前に進めてよい共通部分:

- scenario seed 分離
- Vehicle plan 生成・hash 監査
- `route_choice_rng`
- `duo_noise_rng`
- `merge_rng`
- `arrival_tiebreaker_rng`
- `method_rng` の共通受皿候補
- legacy mode
- seed・RNG 設定の manifest 保存
- 方式切替で同一 scenario を共有する runner 基盤

BATCH 改修後に完成させる部分:

- BATCH 固有の同順位処理
- batch 対象選択に乱数が必要か
- batch 再形成に関する乱数
- Level 2／Level 1 fallback 固有の乱数
- BATCH 固有 keyed randomization
- BATCH の正式回帰期待値
- 30 反復の正式 BATCH 結果

理由: BATCH の大幅改修で処理順、候補集合、呼出回数が変わり得る。現在 BATCH 固有乱数契約を完成させると手戻りになる可能性がある。4 方式共通基盤だけを先に整備すれば、BATCH 改修後に接続できる。BATCH には共通基盤との接続口を用意するが、現時点で固有 contract を固定しない。

#### 32.18.5 30反復との関係

- 30 反復は依然として必要
- 30 反復は日々異なる OD、departure time、VOT、participation、交通状態を表す
- seed/RNG 改善は 30 反復の代替ではない
- seed/RNG 改善は、同一反復内の 4 方式差をより明確に解釈するための統制
- **現行 seed 体制のまま 30 反復本番へ直ちに進まない**
- 4 方式共通 seed/RNG 基盤の設計・小規模検証後に 30 反復へ進む
- BATCH 正式評価は BATCH 大幅改修後
- 「現行 seed のまま 30 反復を実行してはいけない」という一般論にはしない。今回の判断は、**本番 30 反復を現行 seed のまま直ちに開始しない**ことである

paired interpretation:

- scenario 外生条件は同一反復内で対応させる
- strict な Vehicle-level route-choice paired interpretation は、RNG 基盤と診断結果を踏まえて範囲を確定する
- method-level の AWT・AWWT 対応差と、Vehicle-level route 差の説明可能性を区別する

#### 32.18.6 難易度と可逆性

難易度:

- 4 方式共通の用途別 RNG 基盤は「普通に高い」
- scenario seed 分離だけなら中程度に近い可能性がある
- World 共通 RNG 分離、legacy 互換、manifest、回帰を含めると普通に高い
- route-choice keyed randomization まで必要なら極めて高い寄り
- BATCH 固有部分は大幅改修後に再判定

可逆性:

- legacy mode を維持する
- 既存 `W.rng` sequential 挙動を再現可能にする
- 新方式は明示設定でのみ有効化する候補
- 独立 branch または段階的 commit で進める
- 既存 Reference・固定 seed 回帰を維持する
- 問題時は既存正常 commit へ戻せる
- Git 操作は利用者が行う

### 32.19 原典監査後の確定事項・未確定事項・次作業

**執筆日:** 2026-11-14

**既存 §32.16** は原典監査前の再開地点として維持する。最新再開地点は **本 §32.19**。進捗は **§21.9.20**。

**2026-11-14 最新参照:** 本節は診断実装前の再開地点である。以下の未確定一覧と旧「次の直接作業」は、当時の歴史的記録として削除しない。診断方式、結果不変性、pickle 互換性は **§32.20** で第一層・第二層まで反証済みである。用途別 RNG、`SeedSequence`、legacy mode、keyed randomization、4方式共通 runner 等は引き続き未実装である。最新再開地点は **§32.20**、進捗は **§21.9.21**。

**確定:**

- 原典監査完了
- 仮想 World から実 World への直接 RNG 汚染は確認されなかった（`NO_DIRECT_VIRTUAL_TO_REAL_RNG_CONTAMINATION_FOUND`）
- 現行コードでは最初の分岐時の同一 random draw は保証されない
- 全体判定は `NOT_GUARANTEED_BY_CURRENT_CODE`
- keyed randomization は現時点で **暫定分類2**
- 未採用・未実装
- production 変更なし診断の安全性・結果不変性・必要情報取得を確認後に分類を確定する
- 4 方式共通 seed/RNG 基盤として設計する
- seed 改善は BATCH 大幅改修前に共通部分を先行してよい
- BATCH 固有部分は改修後に完成させる
- 現行 seed のまま 30 反復本番へ直ちに進まない
- clearance=1 または clearance=0 高需要の中心シナリオは **依然未確定**（§32.16 の未確定を覆さない）

**未確定:**

- production 変更なしの最小診断 script を作成するか
- 診断対象を小規模だけにするか、3,000 台対象 Vehicle まで行うか
- production 変更なし診断の具体方式
- `Node.generate` の複数 choice を個別に捕捉する方法
- `Vehicle.route_next_link_choice` 内の実入力取得方法
- RNG proxy の必要性・安全性
- diagnostic context の設計
- event key の定義
- 診断なし／ありの結果完全一致
- pickle／World copy との互換性
- 用途別 RNG の具体的 API
- RNG 名と seed 生成方式
- `SeedSequence` の採否
- legacy mode の具体的設定名
- route-choice keyed randomization 採否
- baseline `real_W` unchanged validation へ RNG fingerprint を追加するか
- 4 方式共通 runner の構造
- manifest field
- BATCH 固有の最終乱数契約
- 30 反復 seed 台帳

**歴史的記録:** 次の利用者判断は、診断実装前の分岐である。現在の次作業ではない。最新の次作業は **§32.20.12**。

**次の直接作業（利用者判断が必要な分岐）:**

1. production 変更なしの最小 route-choice RNG 診断を先に設計するか
2. または 4 方式共通 seed/RNG 基盤の詳細設計を先に固めるか

今回のメモ更新では、診断 script 作成や seed/RNG 実装へ進まない。production、research script、tests、既存 output は未変更。

**Git 操作は利用者が行う。**

### 32.20 production変更なしroute-choice RNG診断の実装と第一層・第二層不変性反証

**執筆日:** 2026-11-14

**§32.17〜§32.19** は、原典監査の後、診断実装の前の歴史的記録である。最新の診断設計、反証結果、再開地点は本 **§32.20** である。進捗は `ORDER_EXCHANGE_PROGRESS_4.md` **§21.9.21** である。

**production seed/RNG 改修は未着手**である。**seed改善は未完成**である。本節は、seed改善が完成した記録ではない。route-choice RNG診断基盤は、production を変更しない新規 research script として実装済みである。第一層不変性検証と第二層 TVT-MP 不変性検証は成功した。keyed randomization は **暫定分類2**、未採用・未実装である。4方式共通 seed/RNG 基盤は未実装である。3,000台 FCFS／TVT-MP への実診断適用、最初の対応可能な経路分岐の event pairing、現行共有 RNG stream が実際の経路差へ与えた影響の判定は、いずれも未実施である。現時点の全体分類は **暫定分類2** を維持する。

#### 32.20.1 背景と目的

3,000台 clearance=0 の FCFS対TVT-MP 比較では、高 VOT 層、特に上位 1% でも FCFS より旅行時間が悪化する Vehicle が確認された。FCFS と TVT-MP は別 World である。交通状態差による経路分岐と遅延は起こり得る。

最初の経路分岐が、純粋な交通状態差ではなく、共有された可変長 RNG stream の消費位置差による場合、個別 Vehicle 比較と論文上の因果解釈が弱くなる。production の seed 改修へ進む前に、各 route-choice draw の候補、確率、選択結果、RNG state の前後を、追加 random draw なしで観測できる診断基盤を設計し、反証した。

この route-choice RNG診断は、seed改善そのものではない。現行挙動の原因を監査するための基盤である。

#### 32.20.2 production原典で確認したroute-choice draw

**`Node.generate`**

- generation queue から出発させるとき、outlink 候補と preference を作る。
- `hard_deterministic_mode=False` では、preference 合計が正なら `W.rng.choice(outlinks, p=normalized preference)` を呼ぶ。
- 合計が 0 なら `W.rng.choice(outlinks)` を呼び、`p` は省略される。
- outlink の受入れ可否を判定する前に choice を行う。
- 受入れに失敗しても、その draw は消費済みである。
- Vehicle は `generation_queue` に残り、`Node.generate` は break する。
- 1回の `Node.generate` は、outlink の lane 合計回数まで loop する。そのため複数 Vehicle の choice が発生し得る。

**`Vehicle.route_next_link_choice`**

- `Vehicle.update` で Link 終端へ到達したときに呼ばれる。
- 通常経路では、1呼出しにつき `W.rng.choice` は最大 1 回である。
- `specified_route`、`hard_deterministic_mode=True`、outlink なし等では、draw しない場合がある。
- current production での呼出元は `Vehicle.update` 内の 2 か所である。
- `route_next_link_choice` の直後に `record_order_control_node_arrival` が呼ばれる。
- arrival tiebreaker 用の random draw は、診断 proxy が外れた後に行われる。

#### 32.20.3 一時RNG proxyとdiagnostic wrapperの確定設計

`W.rng` は `np.random.Generator` である。`Generator.choice` は instance 属性として直接差し替えられない。`World.copy`、baseline snapshot、Candidate local World の生成は、pickle による World 複製である。proxy を `World.rng` へ常設すると、pickle へ混入する危険がある。採用した方式は、対象 method の実行中だけ `World.rng` を一時 proxy へ置き換える方式である。

proxy 契約:

- 元 Generator を明示的に保持する。
- `choice` だけを実装する。
- `__getattr__` による `random`、`uniform`、`shuffle` 等の自動転送はしない。
- 元 `Generator.choice` を、各 event につきちょうど 1 回だけ呼ぶ。
- choice の前後に `bit_generator.state` を `copy.deepcopy` で読み取る。
- state を canonical JSON へ変換し、SHA-256 fingerprint を作る。
- state 観測では `random`、`choice`、`uniform` 等を追加で呼ばない。
- proxy が pickle されようとした場合は `RuntimeError` とし、拒否回数を記録する。
- `finally` で `World.rng` を元 Generator object そのものへ戻す。
- method wrapper も、保存済みの元 method へ逆順で復元する。
- 正常終了と例外の双方で、context と Generator を復元する。
- 診断状態は World へ追加せず、外部 session object に保持する。
- real World は object identity で判別する。
- baseline World と Candidate local World では、元 production method を 1 回呼ぶ。その呼出しは実 World 用 event へ記録しない。

実装ファイルは `research_scripts/route_choice_rng_diagnostic.py` である。

#### 32.20.4 event schema、ordinal、decision location

実装済み field:

- `run_method`
- `world_kind`
- `event_kind`
- `vehicle_name`
- `route_choice_ordinal`
- `attempt_ordinal_at_location`
- `decision_timestep`
- `decision_node_name`
- `current_link_name`
- `ordered_candidate_link_names`
- `raw_preference_vector`
- `normalized_probability_vector`
- `probability_mode`
- `rng_state_fingerprint_before`
- `selected_link_name`
- `rng_state_fingerprint_after`
- `specified_route_used`
- `hard_deterministic_mode`
- `links_prefer_names`
- `links_avoid_names`
- `choice_called`
- `origin_admission`
- `route_history_before`
- `rng_state_canonical_json_before`
- `rng_state_canonical_json_after`
- `recomputed_normalized_probability_vector`
- `provided_probability_matches_recomputed`

ordinal:

- `route_choice_ordinal` は、Vehicle ごとの実 draw 通算順である。
- origin と in-trip を通す。
- origin 拒否後の再試行と、Link 終端の再抽選も、各 draw として増える。
- draw なし event では増えない。

decision location は、vehicle、event kind、decision Node、current Link、route history である。`attempt_ordinal_at_location` は、同じ decision location での再抽選回数である。

FCFS対TVT-MP の最終対応規則を、単純な `(vehicle_name, route_choice_ordinal)` だけに固定しない。decision location が同じ event を対応可能候補とし、その上で attempt、RNG state、候補、p、選択結果を比較する。最終比較規則はまだ未実装である。同一 `Node.generate` 呼出し内の複数 choice を示す generate call ID は未実装である。第一層の同一 timestep・同一 Node の複数 origin draw は、間接指標である。

#### 32.20.5 UXsim timestep内のDUO route preference更新

1 timestep 内の順は、Link.update、Node.generate、Node.transfer、carfollow、Vehicle.update、その後の route search と route preference 更新である。`departure_time=0` の Vehicle は、T=0 の `Vehicle.update` で wait となり `generation_queue` へ入る。初回 origin choice は T=1 の `Node.generate` である。

T=0 末尾では `route_search_all`、`homogeneous_DUO_update`、各 living Vehicle の `route_pref_update` が実行される。homogeneous DUO では、`addVehicle` 時に渡した明示 `route_pref` が `W.ROUTECHOICE.route_pref[dest.id]` で全置換される。明示 `route_pref` を 0 にしても、有限経路では T=1 の choice 時点で正の preference になり得る。

当初の第一層 trial で p 省略を期待した設計が失敗した原因は、この T=0 末尾の DUO 上書きを見落としていたことである。coverage minimum を単に緩めず、case ごとの担当現象を実挙動へ合わせて再設計した。

#### 32.20.6 第一層の小規模不変性反証

ファイル: `research_scripts/run_route_choice_rng_diagnostic_invariance_two_route.py`

最終 4 case:

**A. `two_route_multiple_origin_choice_case`**

- Vehicle 3台
- diagnostic event 7件
- origin draw 4件
- in-trip draw 3件
- pあり 7件
- p省略 0件
- 候補1件 3件
- 複数候補 4件
- origin rejected 1件
- retry location 1件
- same timestep／same Node origin pair group 1件
- 同一 `Node.generate` 呼出し内の複数 choice は、直接証明ではなく間接指標である

**B. `single_candidate_case`**

- Vehicle 1台
- diagnostic event 2件
- origin 1件
- in-trip 1件
- pあり 2件
- p省略 0件
- 候補1件 2件

**C. `blocked_origin_retry_case`**

- 唯一の outlink は `capacity_in=0`
- route search 上は無限旅行時間になる
- preference 合計は 0 になり、p は省略される
- origin 受入れは拒否される
- 同じ decision location で毎 timestep 再試行する
- Vehicle が完走しないことは、この case では正常である
- diagnostic event 29件
- origin draw 29件
- p省略 29件
- 候補1件 29件
- rejected 29件
- retry location 1件

**D. `in_trip_retry_case`**

- 下流 2 Link は `capacity_in=0.01`
- `capacity_in` が正なので、route search 上は有限である
- `DELTAN=1`、`DELTAT=1` であり、試験期間中は `capacity_in_remain` が 1 未満である
- pありの複数候補 choice を行うが、transfer はできない
- Link 終端で毎 timestep 再抽選する
- diagnostic event 31件
- origin draw 1件
- in-trip draw 30件
- pあり 31件
- p省略 0件
- 候補1件 1件
- 複数候補 30件
- retry location 1件

全 4 case で `formal_snapshot_match=True`、`final_rng_state_match=True`、`final_order_control_rng_state_match=True` であった。

第一層 summary:

- `all_cases_passed=True`
- `production_files_modified=False`
- `existing_outputs_modified=False`
- `keyed_randomization_used=False`
- `simulation_result_invariance_confirmed=True`

比較対象は、World.T、TIME、Vehicle 最終状態・位置・旅行時間・`log_t_link`、Link の `cum_arrival`、`cum_departure`、`traveltime_actual`、`vehicles_enter_log`、`capacity_in`、`capacity_in_remain`、実 World rng、`order_control_rng` である。実行時間等は除外した。比較は完全一致であり、tolerance と丸めはない。

#### 32.20.7 第一層で発見・修正した反証trial側の欠陥

次は production 欠陥ではなく、主として反証 trial と validation 設計の欠陥だった。修正後に第一層は全 case 成功した。

- static validation が `CASE_NAMES` の `ast.Name` を認識できなかった。
- `route_pref` helper が Link object ではなく Link ID を key にしていた。
- attempt ordinal validation が、attempt 番号を含む key で group 化していた。
- blocker Vehicle を手動配置する初期案は、通常の Link 進入時の台帳更新を完全再現しないため廃止した。
- 拒否と再試行は、正式な `capacity_in` 設定へ変更した。
- p省略が 0 件だった原因は、T=0 末尾の DUO `route_pref` 全置換を見落とした scenario 設計不良である。
- case ごとの担当 coverage を再整理した。
- retry location は、decision location 単位で数えるよう修正した。

#### 32.20.8 第二層12台TVT-MP不変性反証

ファイル: `research_scripts/run_route_choice_rng_diagnostic_invariance_12_vehicle_tvt_mp.py`

目的は、既存 12台 single cross intersection の TVT-MP 条件を再現し、baseline World と Candidate local World の pickle 経路を含め、診断なしと診断ありの正式結果を完全一致で比較することである。

条件:

- traffic seed 0
- VOT seed 1
- 12台
- departure timestep 5、9、13
- 各時刻の順は north、east、south、west
- OD-only
- 全車 participating
- Link 200 m
- 60 km/h
- 単車線
- evaluation end 299
- internal TSIZE 330
- baseline horizon 30
- Candidate 上限 10
- clearance 1
- `order_control_type` は `time_value`
- VOT 生成式と Vehicle 対応順は既存 trial と同一

実測:

- Vehicle 12台
- transaction 2件
- Visit 8件
- buyer 2件
- seller 6件
- diagnostic event 80件
- real origin draw 12件
- real in-trip draw 68件
- virtual `Node.generate` pass 4,950回
- virtual `Vehicle.route_next_link_choice` pass 1,512回
- proxy pickle rejection 0回

完全一致:

- `formal_research_bundle_match=True`
- `full_run_audit_match=True`
- `vehicle_state_match=True`
- `link_state_match=True`
- `final_rng_state_match=True`
- `final_order_control_rng_state_match=True`
- `method_restoration_passed=True`

第二層 summary:

- `layer_2_all_passed=True`
- `baseline_candidate_pickle_path_exercised=True`
- `proxy_pickle_contamination_not_observed=True`
- `production_files_modified=False`
- `existing_outputs_modified=False`
- `keyed_randomization_used=False`
- `layer_1_and_layer_2_invariance_confirmed=True`

比較対象は、研究 bundle の transactions、visits、vehicles、nodes、scenario、full-run audit の transaction rows と visit rows、Vehicle 最終状態、Link 最終状態、World 状態、actual passage registry の finalized timestep、transaction 数、Visit 数、decision timestep、VOT plan、実 World rng の canonical JSON と SHA-256、`order_control_rng` の canonical JSON と SHA-256 である。tolerance と丸めはない。NaN 同士だけを同一扱いとする。

audit 契約は、transaction 最低 1件、buyer Visit 最低 1件、seller Visit 最低 1件、nonparticipating 0件、audit と研究出力の行数一致、FIFO 確認、必須の経済値・順位・arrival／passage 確認である。実測の 2件、8件、2件、6件は、この最低契約を満たした観測値であり、事前に固定した期待件数ではない。

#### 32.20.9 baseline／Candidate pickle非混入の反証結果

実 timestep では、TVT driver が `Node.generate` より前に完了する。対象の 2 method 内に、pickle、`World.copy`、TVT driver、`exec_simulation` の呼出しはない。proxy は対象 method の実行中だけ `World.rng` へ載る。baseline／Candidate snapshot の時点では、元 Generator へ戻っている。proxy が pickle されると `RuntimeError` になる。

第二層では、baseline／Candidate 経路を実際に通した。virtual `Node.generate` は 4,950回、virtual `route_next_link_choice` は 1,512回、proxy pickle rejection は 0回であった。研究結果、audit、Vehicle、Link、両 RNG state は完全一致した。

これは、第一層と第二層の反証条件で混入が観測されず、完全一致が成立した、という記録である。全状況で proxy が絶対に pickle されない、という数学的証明ではない。

#### 32.20.10 確定事項、既知の限界、断定禁止

確定した範囲:

- production 変更なしの diagnostic wrapper と一時 RNG proxy は、第一層 4 case と第二層 12台 TVT-MP で、追加 draw なしに route choice を記録した。
- その範囲で、診断なしと診断ありの正式結果、実 World rng、`order_control_rng` は完全一致した。
- 第二層の反証条件では、proxy pickle rejection は 0回であった。

既知の限界:

- 同一 `Node.generate` 呼出し内の複数 choice を示す generate call ID は未実装である。第一層の同一 timestep・同一 Node 指標は間接指標である。
- `vehicles_enter_log` は、同一 Link・同一時刻の複数 Vehicle を完全保存できず、後の Vehicle で上書きされ得る。比較には Vehicle の `log_t_link` と `cum_arrival` 等も含めた。
- 診断の logging 処理で draw 後に例外が出た場合、simulation は停止する。
- diagnostic session は同時に 1 つだけである。
- 現行実装は小規模反証用である。3,000台での性能負荷とログ量は未評価である。
- FCFS、signalized UXsim、BATCH への同一診断適用は未確認である。
- FCFS対TVT-MP の event pairing と、最初の対応可能な経路分岐の抽出は未実装である。
- 現行共有 RNG stream が比較解釈へ与える実際の影響は未判定である。
- keyed randomization の必要性は未判定である。
- production seed 改修の必要範囲も未判定である。

断定しないこと:

- seed改善が完了したこと。
- common random numbers が実装済みであること。
- keyed randomization が不要と確定したこと。
- 現行共有 RNG stream が悪化原因であること。
- FCFS対TVT-MP の経路分岐が seed差であること。
- 3,000台へ安全に全面適用できること。
- proxy が全状況で絶対に pickle されないこと。
- 同一 `Node.generate` 内の複数 choice を直接証明したこと。
- 第一層・第二層の成功範囲を越えた一般化。

#### 32.20.11 現時点の設計判断

- production は変更しない。
- keyed randomization へ進まない。分類は **暫定分類2**、未採用・未実装のまま維持する。
- 4方式共通 seed/RNG production 基盤へ進まない。signalized UXsim、FCFS、BATCH、TVT-MP の共通基盤は未実装である。
- まず診断基盤を用い、FCFS対TVT-MP の最初の対応可能な経路分岐を監査する。
- 3,000台へ全面適用する前に、診断対象 Vehicle、停止条件、ログ上限、性能負荷を設計する。
- event 対応では、Vehicle 名だけでなく decision location と attempt を使う。
- 最初の対応可能な decision location で、RNG state fingerprint、候補 Link、raw preference、normalized probability、selected Link を比較する。
- state が既に異なる場合、それを単純に seed差と断定しない。
- 候補や確率が異なる場合は、交通状態と DUO route preference の差を含む。
- 候補と確率が同じでも RNG state が異なる場合は、共有 stream の消費位置差が疑われる。
- RNG state、候補、確率、選択結果が同じなら、その event の分岐は seed差ではない。
- 監査結果を見てから、legacy mode、用途別 RNG、common random numbers、keyed randomization の必要性を判断する。

#### 32.20.12 最新再開地点と次の作業

次の直接作業は、第一層・第二層で成立した診断 module を前提に、3,000台 clearance=0 の FCFS対TVT-MP 比較へ全面適用せず、既知の buyer-only 悪化 Vehicle 群または代表 Vehicle を対象とした限定 route-choice RNG診断を設計することである。

目的は、両方式で最初に対応可能な decision location を特定し、その場所で RNG state、候補、preference、p、選択 Link を比較することである。既存の 3,000台 formal output、Vehicle plan、seed、VOT、出発時刻は変更しない。production は変更しない。新規診断 script として作る。実装前に、対象 Vehicle、停止条件、ログ上限、性能見積りを確定する。この限定診断の設計、実装、実行は未着手である。

明記:

- production seed/RNG 改修は未着手である。
- seed改善は未完成である。
- keyed randomization は暫定分類2、未採用・未実装である。
- 4方式共通 seed/RNG 基盤は未実装である。
- 30反復の本番設計へはまだ進まない。

**進捗:** **§21.9.21**

**Git 操作は利用者が行う。commit／push はまだ行わない。**

#### 32.20.13 検索語

route-choice RNG診断、seed改善、RNG監査、最初の経路分岐、FCFSとTVT-MPの経路分岐、seed差、追加random draw、RNG proxy、diagnostic wrapper、Node.generate、Vehicle.route_next_link_choice、decision location、route_choice_ordinal、attempt_ordinal_at_location、raw preference、normalized probability、RNG state fingerprint、baseline World、Candidate local World、pickle混入、第一層、不変性反証、第二層、12台TVT-MP、formal snapshot、full-run audit、common random numbers、keyed randomization、暫定分類2、4方式共通seed、signalized UXsim、FCFS、BATCH、TVT-MP、未実装、未実行、未完了、次の作業

## 32.21 4方式比較のseed／RNG改変基本設計の確定（2026-11-18）

本節は、signalized UXsim、FCFS、BATCH、TVT-MP を比較するときの seed／RNG の基本設計を、後日の設計・実装再開で同じ論点を白紙から再検討しないための正本として記録する。結論だけでなく、採用理由、対象範囲、対象外、誤って復活させてはならない説明を残す。

本節は **実装前設計** である。production の seed／RNG 改修は未着手である。設計方針は確定したが、実装完了ではない。seed改善が完成したとは書かない。

進捗上の対応節は `ORDER_EXCHANGE_PROGRESS_4.md` **§21.9.22** である。

### 32.21.1 位置づけと旧記述との関係

- **§32.20** および進捗 **§21.9.21** は、production 変更なしの route-choice RNG 診断と二層不変性反証までを記録した **当時の正本** である。
- その時点では、keyed randomization は暫定分類2、未採用・未実装であり、限定 3,000台診断が次作業だった。この記述は当時の記録として維持する。削除も書換えもしない。
- その後、限定診断と原典確認を進め、route choice だけでなく arrival tiebreaker、signalized UXsim 固有 merge 乱数、World copy、Link／Node 訪問識別まで検討した。
- **最新の基本設計は本 §32.21 を優先する。** 過去節は当時の経緯を示す歴史的記録として残す。
- production 改修は未着手であり、本節は実装前設計である。seed改善は未完成である。
- 当面の直接作業は、現行 BATCH production コードのレビューである。seed／RNG 実装ではない。BATCH production コードの処理内容レビューは、2026-11-18 時点ではまだ開始していない。
- seed／RNG 実装は、BATCH レビュー完了後に専用の新規 branch を作成し、別チャットで開始する予定である。
- branch 作成を含む Git 操作は Cursor に行わせない。利用者が Terminal で実行する。
- branch 名、分岐元 commit、作成時期は、実装開始時に作業ツリーと最新 commit を確認して確定する。本節では branch 名も分岐元 commit も仮置きしない。
- 専用 branch で反証・比較検証が完了するまでは、production へ統合しない。
- 現行 production、既存 trial、既存 output を直接上書きして実装検証しない。

### 32.21.2 解決対象

- 現行の共有 `W.rng` は、route choice、初回 arrival tiebreaker、signalized UXsim の通常 merge、Vehicle 色、DUO noise その他に使用される。
- 方式間で乱数呼出し順や回数が変わると、同じ seed でも対応する Vehicle・Visit へ同じ乱数値が割り当てられる保証がない。
- 比較上共通化すべき確率事象と、方式固有の確率事象を分離する。
- 経路や交通結果を強制的に同一化するのではない。対応可能な確率事象へ同じ乱数入力を与える。
- traffic state、route preference、候補集合、確率が異なれば、同じ乱数入力でも異なる結果になり得る。その差は方式差として保持する。
- route choice、arrival tiebreaker、signalized UXsim 固有 merge では、乱数の対応可能性と役割が異なる。同一方式で一括処理しない。

### 32.21.3 route choiceの基本契約

route choice は、signalized UXsim、FCFS、BATCH、TVT-MP の実 World、および TVT-MP baseline 全 World で共通利用する keyed randomization の対象とする。

- origin choice と in-trip choice は別 event 種別である。
- origin choice は、出発 Node から最初の Link を選ぶ処理である。Link 終端ではない。
- in-trip choice は、現在 Link の終端 Node で次の outlink を選ぶ処理である。
- origin は in-trip とは異なる event として扱う。
- 候補 outlink が 1 本の場合は乱数を生成せず、その 1 本を直接選ぶ。
- 候補 outlink が 1 本の場合は、確率的 route-choice attempt も進めない。
- 候補 outlink が 2 本以上の場合だけ、確率的 route-choice attempt を 1 つ進め、その attempt を含む keyed 乱数値を使用する。
- attempt は route-choice 関数の単純な呼出し回数ではない。複数候補間で確率的選択を実行した回数である。
- origin で選択した outlink へ物理的に進入できず、次 timestep に再試行する場合、候補が 2 本以上なら新しい origin attempt として再抽選する。
- Link 終端で通過待ちとなり `route_next_link_choice()` が再実行される場合、候補が 2 本以上なら新しい in-trip attempt として再抽選する。
- 候補 1 本の場合に attempt を進めない理由は、選択の余地がなく、乱数入力も不要であり、attempt の意味を「確率的選択回数」に限定するためである。
- `specified_route` は確率的 route choice の対象外である。
- `hard_deterministic_mode=True` も確率的 route choice の対象外である。
- TVT-MP Candidate 局所計算で、binding 順位または既存の決定規則により進路が固定される処理へ、通常 route-choice 乱数を導入しない。
- 実 World と baseline を別の乱数名前空間にしない。
- baseline 開始 timestep を key へ含めない。
- 対応する Vehicle・場所・訪問・attempt には、実 World と baseline で同じ乱数値を与える。
- 実 World と baseline で同じ乱数値を使っても、route preference、候補集合、正規化確率等が異なれば異なる Link が選ばれ得る。その差は抑制しない。

Vehicle 識別には、方式間で同じ Vehicle へ同じ値となる正式な Vehicle 名、または検証済みの永続 ID を使う。Python の `id(object)` は使わない。object identity は World copy の前後で変わり、方式間の対応キーにならない。

概念上の key 構成は次のとおりである。正式な serialization と hash 方式は未確定である（§32.21.10）。

origin:

- 専用 seed
- Vehicle の不変識別子
- event 種別 `origin`
- origin Node の不変識別子
- origin 確率的 attempt 番号

in-trip:

- 専用 seed
- Vehicle の不変識別子
- event 種別 `in_trip`
- 現在 Link の不変識別子
- その Vehicle による当該 Link への訪問番号
- 現在 Link 訪問中の確率的 attempt 番号

### 32.21.4 Link訪問番号と追加する最小状態

ここでいう「最小状態」とは、新しい乱数 key を作るために Vehicle へ追加保存する必要最小限の情報である。

- `order_control_visit_id` は order-control 対象 Node への Visit だけを数える。全 Link の route choice 識別には使えない。
- `log_t_link` は全 Link 進入履歴の監査には使える。ただし Link 進入時ではなく後続の `record_log()` で更新されるため、乱数 key の正本にはしない。
- Vehicle へ追加保存する必要最小限の状態は次の 3 項目である。
  1. Link 別進入回数
  2. 現在 Link 訪問中の確率的 route-choice attempt 数
  3. origin の確率的 route-choice attempt 数
- 現在 Link への進入回数を別属性として重複保存しない。
- 現在 Link 名は `vehicle.link` から取得する。その Link の訪問番号は Link 別進入回数から取得する。
- Link への物理的な進入に成功した時点で、その Link の進入回数を増やす。
- Link へ進入できなかった場合は、Link 別進入回数を増やさない。
- Link へ新しく進入した時点で、現在 Link 訪問中の確率的 attempt を 0 に戻す。
- origin attempt は、候補が 2 本以上の確率的 origin choice を実行した場合だけ増やす。
- in-trip attempt は、候補が 2 本以上の確率的 in-trip choice を実行した場合だけ増やす。
- `log_t_link` は、この Link 別進入回数が正しいことを検査する監査情報として利用できる。
- 全通常 Link 進入経路では、`vehicle.link = outlink` の直後に `begin_order_control_visit_on_link_entry()` が呼ばれていることを原典確認した。
- 一般的な Link 進入状態更新は、order-control 固有処理と責務を分けた専用処理として設計し、その後に既存 order-control Visit 初期化を行う方向とする。
- 正式な属性名・メソッド名は未確定である。
- baseline World を copy する場合は、copy 時点までの Link 別進入回数と attempt 状態を引き継ぐ必要がある。
- 具体的な pickle、snapshot、rollback への反映方法は未確定であり、実装設計時に決める。

### 32.21.5 arrival tiebreakerの基本契約

- arrival tiebreaker は、FCFS 順位、BATCH trigger 候補順位、TVT-MP baseline 到着順位、Candidate 局所計算内の補助的 FCFS 順位などで実際に使用される。
- 現行では、初回 Node 訪問は `W.rng`、再訪は `W.order_control_rng` から値を得る。他用途の乱数消費回数に影響される。
- arrival tiebreaker も順次消費型共有 RNG から分離し、対応する物理的 Node 訪問ごとに決まる keyed 乱数とする。
- signalized UXsim では `order_control_type="none"` なので、現行の order-control arrival tiebreaker は生成されない。無理に導入しない。
- 共通化対象は FCFS、BATCH、TVT-MP 実 World、TVT-MP baseline である。
- 到着に使用した inlink は arrival tiebreaker の key に含めない。
- arrival tiebreaker は、どの Link を通って Node へ到着したかではなく、同じ Vehicle によるその Node への訪問回数だけに依存させる。
- 同じ Vehicle による同じ Node への同じ回数目の訪問に、同じ tiebreaker を与える。
- 同じ Visit が同じ Node の `incoming_vehicles` へ再登録されても、tiebreaker を再生成しない。
- baseline 開始時に到着済みの Visit は、実 World からコピーされた既存値をそのまま使う。
- baseline 内で新規到着する Visit は key から値を得る。
- その後、実 World で同じ Vehicle が同じ Node へ同じ回数目に到着すれば、到着時刻が異なっても同じ tiebreaker になる。
- tiebreaker を方式間で共通化する目的は、同着順位へ他用途の乱数消費順の差が混入することを防ぐことである。到着時刻や順位結果そのものを強制的に一致させることではない。

概念上の key 構成:

- 専用 seed
- Vehicle の不変識別子
- Node の不変識別子
- その Vehicle による当該 Node への訪問番号

Vehicle 識別は §32.21.3 と同じく、正式な Vehicle 名または検証済みの永続 ID とする。`id(object)` は使わない。

### 32.21.6 Node訪問番号を重複保存しない設計

- Node 別訪問回数 counter を新設しない。
- Vehicle が保持する Link 別進入回数から Node 訪問番号を導く。
- ある Node への訪問番号は、その Node を終端とする全 inlink について、その Vehicle の Link 別進入回数を合計した値とする。
- 例として、Node X へ入る Link A、B、C への進入回数が 2、1、0 なら、Node X への現在の訪問番号は 3 である。
- route-choice key は現在 Link の Link 別進入回数を使う。
- arrival-tiebreaker key は対象 Node を終端とする全 Link の進入回数合計を使う。
- 必要なら、計算済み Node 訪問番号を `order_control_current_visit` の当該 Visit 属性として保存できる。別の永続的 Node 別 counter を正本にしない。
- Link 別 counter と Node 別 counter を二重正本にせず、不整合を防ぐ。
- Node 訪問番号を current visit へ保存するか、必要時にその場で計算するかは未確定の実装事項である。
- Node 別訪問回数を別途再導入する場合は、本節の重複回避方針を覆す明確な必要性と、二重正本にならない構造を先に示す必要がある。過去の「Node 別 counter を持たない」を、実装の都合だけで黙って戻さない。

### 32.21.7 signalized UXsim固有merge乱数

通常 merge 選択とは、複数 inlink から同じ outlink へ進み得る複数 Vehicle のうち、どの Vehicle を先に通すかを選ぶ signalized UXsim の標準処理である。

- 実 World の 4 方式のうち、通常 merge 選択を使用するのは signalized UXsim だけである。
- FCFS は FCFS 順位、BATCH は service queue、TVT-MP は確定順位を用いる。これらは通常 merge 抽選を使用しない。
- 現行 production の TVT-MP baseline は、`run_snapshot_fixed_baseline_fork_with_tvt_rank_ledger_registration()` を使用し、`apply_copied_tvt_confirmed_ranks=True` で baseline 開始前に確定済みの順位を適用する。
- `apply_copied_tvt_confirmed_ranks=False` を使う `run_snapshot_fixed_baseline_fork()` は、現在の production 呼出し元にはない。確認した呼出し元は tests だけだった。
- 過去確定順位を適用しない baseline が production に存在する、とは記載しない。
- production の TVT-MP baseline が通常 merge を使う、とは記載しない。
- TVT-MP には baseline 計算と局所 Candidate 計算がある。「最初の baseline 計算」「2 番目の baseline 計算」という構造はない。
- 「今回の順位形成前に行う最初の baseline 計算」という過去の誤説明は採用しない。
- signalized UXsim の通常 merge では、outlink 候補を車線数分並べ、`W.rng.shuffle()` で処理順を変え、各 outlink 処理時点で通過可能な Vehicle 集合を作り直し、`merge_priority` に応じて `W.rng.choice()` で 1 台を選ぶ。
- 先に Vehicle を移動させた結果が、同一 timestep 内の後続 outlink 処理の候補集合へ影響し得る。
- 単一車線の場合、同じ outlink は 1 timestep につき 1 回処理される。
- 異なる outlink は同一 timestep 内に順次処理され得る。
- 同じ単一車線 inlink で前後に並ぶ 2 台は、outlink が異なっても同一 timestep 内に両方通過できない。
- 理由は、後続車がその timestep の候補集合形成時点で inlink の物理先頭ではないためである。
- 後続車の通過は最短でも次 timestep となる。
- 研究ネットワークの信号条件では、青方向が対向 2 方向に限定される。これまで前提としていた「信号制御では 1 timestep 最大 2 台通過」の理解と整合する。
- merge 乱数には、route choice のように方式間で対応づけられる自然な「同じ merge 機会」がない。
- Node 名、timestep、outlink 名、処理番号を key にすることは、交通上の同一事象ではなく、ループ実装位置を key にするだけである。
- outlink の処理順を決める shuffle と、各 outlink で Vehicle を選ぶ choice が相互に影響し、先行処理後に候補集合も変わり得る。
- よって merge 乱数は方式間で共有しない。
- signalized UXsim 専用の順次消費型 RNG へ `W.rng` から分離する。
- この専用 merge RNG を、outlink 処理順の shuffle と merge 候補 Vehicle の choice の双方へ使用する。
- 同じ seed・同じ signalized 条件での再現性を維持しつつ、route choice や arrival tiebreaker の乱数消費へ波及させない。
- merge を keyed randomization へ変更しないことは、単なる未検討ではない。自然な対応単位が存在しないという原典確認に基づく確定方針である。後日、実装の簡便さだけを理由に merge を keyed 化しない。

### 32.21.8 BATCH Level 2 mimicとCandidate局所計算の扱い

本小節は、BATCH レビュー前の現在地を示す。BATCH レビュー後に追加要件が判明した場合は、本節の既存記録を削除せず、後続節または明示的な追記で最新状態を示す。

- BATCH Level 2 mimic は、実 Vehicle を丸ごと pickle copy するのではない。新規 mimic Vehicle へ位置・速度・現在 Visit 等を個別コピーする。
- 現行 Level 2 では、inlink 待機 Vehicle の `route_next_link` を snapshot 状態に固定し、通常の `Vehicle.update()` による route choice を行わせない。
- そのため、現行 Level 2 mimic は route-choice keyed 乱数を直接使用する対象ではない。
- 現時点では、新しい Link 別進入回数や attempt 状態を Level 2 mimic へ必須コピーするとは確定しない。
- BATCH レビュー時に、Level 2 内での Link 移動後状態、将来拡張、arrival tiebreaker との接続を改めて確認する。
- TVT-MP Candidate 局所計算は、既存の binding 進路・baseline 由来進路・決定的代替進路の契約を維持する。通常 route-choice keyed 乱数を追加しない。
- Candidate 局所計算内の snapshot／rollback へ新しい状態を含める必要性は、実装設計時に個別確認する。

### 32.21.9 方式別の最終乱数契約

| 用途 | 対象 | 乱数の形 | 含めないもの |
| --- | --- | --- | --- |
| route choice | signalized UXsim、FCFS、BATCH、TVT-MP 実 World、TVT-MP baseline | keyed randomization。origin と in-trip を区別。1 候補は直接選択、乱数なし、attempt 非消費。2 候補以上で attempt 消費 | Candidate 局所計算の決定的進路。`specified_route`。`hard_deterministic_mode=True` |
| arrival tiebreaker | FCFS、BATCH、TVT-MP 実 World、TVT-MP baseline | Vehicle・Node・Node 訪問番号による keyed randomization | inlink。signalized UXsim への導入 |
| signalized UXsim merge | signalized UXsim のみ | 専用順次消費型 RNG。outlink の shuffle と Vehicle の choice に使用 | 他方式との共有。keyed 対応 |
| TVT-MP Candidate 局所進路 | Candidate 局所計算 | 既存決定規則を維持 | 通常 route-choice keyed 乱数 |
| `specified_route`／`hard_deterministic_mode` | 該当 Vehicle／該当 World | 確率的 route choice を行わない | 確率的 route-choice keyed 乱数 |

補足:

- route choice の keyed 値は、実 World と baseline で同じ名前空間を使う。baseline 開始 timestep は key に入れない。
- arrival tiebreaker の Node 訪問番号は、§32.21.6 のとおり Link 別進入回数の合計から導く。Node 別 counter を正本にしない。
- merge を方式間で keyed 対応しない理由は §32.21.7 の原典確認である。未検討の保留ではない。

### 32.21.10 確定した研究契約と未確定の実装手段の境界

確定した研究契約は、単なる実装上の候補として再検討事項へ戻さない。変更が必要になった場合は、新しい根拠と明示的な設計変更記録を残す。過去節を黙って書き換えて最新契約を消さない。

確定した研究契約:

- route choice を keyed randomization にする。
- origin と in-trip を区別する。
- 1 候補では乱数も attempt も使わない。
- 2 候補以上だけ attempt を進める。
- Link 別進入回数を訪問識別の正本とする。
- Node 別訪問 counter を別の正本として持たない。
- arrival tiebreaker は Vehicle・Node・Node 訪問番号で keyed 化する。
- arrival tiebreaker の key に inlink を含めない。
- signalized UXsim の merge 乱数は他方式と共有しない。
- signalized UXsim の merge には専用順次消費型 RNG を使う。
- TVT-MP Candidate 局所計算へ通常 route-choice 乱数を導入しない。
- production baseline は過去確定順位を適用する。`apply_copied_tvt_confirmed_ranks=False` の production 呼出しは確認されていない。確認した呼出し元は tests のみである。
- seed／RNG 実装は専用 branch で行い、検証完了前に production へ統合しない。

未確定であり、今後選択できる実装手段:

- key から一様乱数値を生成する具体的アルゴリズム
- Python 組込み `hash()` を使用しない、安定した key serialization と hash 方式
- seed の正式名称、型、正規化、既定値、legacy compatibility
- Vehicle 属性・メソッドの正式名称
- Link 別進入回数の保存構造
- origin／in-trip attempt の具体的な更新コード位置
- arrival tiebreaker 用 Node 訪問番号を current visit へ保存するか、その場で計算するか
- pickle、snapshot、rollback、Candidate local state、BATCH Level 2 mimic への具体反映
- 診断・監査出力
- production 実装前の専用 trial と test
- 現行結果との非互換性の扱い
- DUO noise、Vehicle 色、Analyzer 描画乱数など、今回の主要 3 用途以外の RNG 分離範囲
- BATCH 固有処理のレビュー結果による追加要件

上記の未確定リストを理由に、確定した研究契約（1 候補で attempt を進めない、inlink を tiebreaker key に入れない、merge を方式間 keyed 化しない、Node 別 counter を第二の正本にしない、など）へ戻らない。

### 32.21.11 実装branchとGit運用

- seed／RNG 改修は現在の production branch へ直接実装しない。
- BATCH レビュー完了後、専用の新規 branch を作成して実装・検証する。
- branch 名と分岐元 commit は実装開始時に決める。本節の執筆時点では未定である。
- branch 作成、commit、push、merge 等の Git 操作は利用者が Terminal で行う。
- Cursor には Git 操作を行わせない。Cursor が実装 branch を作成する、とは書かない。
- 現行 production、既存 trial、既存 output を変更しない形で、まず専用 trial と test を用いて検証する。
- 専用 branch で、route choice、arrival tiebreaker、signalized 専用 merge RNG の反証・比較検証を行う。
- production 統合の可否は、既存回帰、方式間対応、監査出力、長期 trial への影響を確認した後に判断する。検証完了前に production へ統合しない。
- メモを含む commit 名には `document` を含める既存運用を維持する。
- 実装前仕様の文書化 commit では `complete` を使用しない。本節の文書化は実装完了ではない。

### 32.21.12 現在地、BATCHレビュー、別チャットへの移行条件

- route choice、arrival tiebreaker、signalized UXsim merge についての研究上の基本乱数契約は確定した。
- production 実装は未着手である。
- seed 改善は未完成である。
- BATCH production コードのレビューは未着手である。
- まず本節を正本化し、Terminal で独立確認してメモをコミットする。この Git 操作は利用者が行う。
- その後、当面は現在のチャットで現行 BATCH production コードを読み直す。今すぐ別チャットへ移る予定ではない。
- BATCH 処理を実際の処理順に沿った疑似コードへ落とし込み、利用者が設計を思い出せるよう、交通上の意味と Python 処理を丁寧に説明する。
- BATCH レビューでは、trigger 候補、t_trigger Level 2／1／0、candidate 抽出、inlink 順序、max batch size、service queue、clearance、通常物理制約、一時 skip、reformation、Level 2 mimic を扱う。
- BATCH レビュー後に、seed／RNG 基盤を BATCH へ接続する具体実装範囲を確定する。BATCH 接続範囲は、レビュー完了前には確定しない。
- BATCH レビューと BATCH 接続範囲の整理が完了した後、実装は専用 branch・別チャットで開始する予定である。
- BATCH レビューが長引き、チャット上限が近づく兆候が出た場合は、安全な節目で作業を停止する。
- その場合は、詳細設計メモと進捗メモへ、BATCH レビューの確認済み範囲、確定事項、未確認事項、次に読む関数・ファイル、再開手順を記録してから別チャットへ移行する。
- 未完了状態の Cursor 処理を残したまま別チャットへ移らない。
- 30 反復本番へはまだ進まない。
- Git 操作は利用者が行う。

### 32.21.13 別チャット・実装再開用の参照情報

- seed／RNG 設計の最新正本は本 **§32.21** である。
- 進捗上の最新対応節は `ORDER_EXCHANGE_PROGRESS_4.md` **§21.9.22** である。
- **§32.20** と **§21.9.21** は、診断実装・不変性反証までの歴史的記録である。当時の「keyed randomization 未採用」「限定 3,000台診断が次作業」は当時の状態であり、最新状態は本節を優先する。
- production seed／RNG 実装は未着手である。seed 改善は未完成である。
- route choice、arrival tiebreaker、signalized merge の基本契約は確定済みである。再度白紙から検討しない。
- BATCH 接続範囲だけは、現行 BATCH production コードのレビュー後に確定する。レビューは未着手である。
- 実装は専用 branch で行う。branch 作成を含む Git 操作は利用者が Terminal で行う。Cursor は branch を作らない。
- 実装開始前に、本 §32.21 と、BATCH レビュー後の最新追記を必ず読む。
- 現在の直接作業は BATCH レビューであり、実装ではない。

### 32.21.14 検索語

seed改善、乱数改変、4方式共通RNG、route choice、経路選択乱数、keyed randomization、common random numbers、origin attempt、in-trip attempt、Link別進入回数、Node別訪問回数、最小状態、arrival tiebreaker、同着順位、signalized UXsim、通常merge、merge乱数、merge priority、専用RNG、W.rng、order_control_rng、baseline確定順位、apply_copied_tvt_confirmed_ranks、Candidate局所計算、BATCH Level 2 mimic、1候補、複数候補、specified_route、hard_deterministic_mode、専用branch、別branch、production未変更、別チャット、実装再開、BATCHレビュー、疑似コード、未実装、実装前設計、未完了、次の作業

## 32.22 現行BATCH productionレビュー完了と全World仮想計算型BATCH大幅改修の基本設計確定（2026-11-21）

本節は、2026-11-21 に現行 BATCH production の読取りレビューが終わり、将来の BATCH 大幅改修の基本設計が確定した時点の全体接続正本である。BATCH 処理の最詳細な技術正本は `ORDER_EXCHANGE_PHASE4-6_BATCH_PROCESSING_DESIGN_NOTES.md` **§1H.28** である。seed／RNG の研究契約は本メモ **§32.21** のままである。進捗上の現在地は `ORDER_EXCHANGE_PROGRESS_4.md` **§21.9.23** である。

本節は実装前設計である。seed／RNG production 改修も、BATCH 全 World 仮想計算も、新しい BATCH 形成方式も未実装である。実装完了、改修完了、検証完了、production へ接続済み、とは書かない。30 反復本番へは進まない。

### 32.22.1 位置づけ

- 現行 BATCH production レビューは完了した。完了したのはコードの読取りと、それに基づく将来設計の確定である。production の書換えは行っていない。
- **§32.21.12** の「BATCH レビュー未着手」、**§32.21.8** の「BATCH レビュー前の現在地」、**§32.21.10** の「BATCH 固有処理のレビュー結果による追加要件」、**§32.21.13** の「レビューは未着手」は、2026-11-18 時点の歴史的記録である。削除も書換えもしない。
- 最新状態は本 **§32.22** を優先する。BATCH 大幅改修の手順・境界・採用しなかった解釈は **§1H.28** を優先する。
- 作業順は、完了した BATCH レビューの次に seed／RNG 改修と検証を行い、その後に BATCH 大幅改修である。BATCH 大幅改修を seed／RNG 改修より先に実装しない。
- **追記（2026-12-23）:** 形成契約の正本は引き続き **§1H.28**・本 **§32.22** である。seed／RNG 改修はその後実装済みである。今回の実装方針、到着前確定型の不採用、混合運用の保留は **§32.42**。進捗は `ORDER_EXCHANGE_PROGRESS_5.md` **§14**。

### 32.22.2 現行BATCHレビューの完了範囲

現行 production と BATCH 専用メモを、次の処理について突き合わせた。別 inlink 上の未到着 Vehicle を service unit へ含め、Level 2 mimic 内で前進させる現行処理は、既存メモと整合していた。偶発的な誤実装とは判断しない。

確認した範囲は、trigger 候補、trigger 順位、t_trigger Level 0／1／2、Level 2 mimic、Level 2 unresolved 時の Level 1 fallback、candidate 抽出、別 inlink 未到着 Vehicle、inlink 順序、snapshot estimated arrival、max_batch_size、service unit、service queue、residual 部分、未到着待ち、clearance、通常物理制約、0 台通過時の別 inlink 試行、zero-service reformation、1 台以上通過後の停止、current visit と batch assignment、arrival tiebreaker の同一 Visit 内不変、TVT-MP 順位適用 baseline における未確定 Visit の一時 FCFS 処理である。

現行形成は、その timestep の新規到着だけを見ない。その時点までに到着済みで、現在 Visit が未割当の Vehicle を通常の trigger 候補とする。前 timestep から残った未割当 Vehicle に特別な救済処理はない。翌 timestep も同じ trigger 順位へ戻る。`record_order_control_node_arrival()` は、current visit の `arrival_time` が設定済みなら return する。同じ Visit の arrival tiebreaker は再生成しない。

現行 `earliest_arrival_timestep` は Link 進入時に保存され、tau=1 を含むため交通上は最早通過可能 timestep に近い。新方式の形成範囲には使わない。属性や既存 test の削除は未決定であり、削除済みとは書かない。

現行 Level 2 は実装済みの Node 局所 mimic である。「初期 Level 2」「後期 Level 2」という別制度はない。API 既定値が Level 1 であることと、Level 2 が実装済みであることは別である。未到着 Vehicle の `route_next_link` は、未作成か、現在 Link を指したままかであり、対象 Node 通過後の outlink が通常決定済みであるとは一般化しない。

### 32.22.3 将来BATCH大幅改修の中心設計

将来方式は未実装である。中心は、実時刻 T の snapshot から実 World とは別の 1 つの全 World を進め、Node 間の交通相互作用を保ったまま、各 BATCH 対象 Node の 1 位 trigger の通過時間 t と、未割当 Vehicle の仮想到着順位を集めることである。Node 別の独立 World は作らない。

- T-1 までに確定した既存 BATCH assignment と service queue は維持する。
- T 以後、仮想 World 内で新しい BATCH を形成しない。形成用の計算の中で新しい BATCH を作ると循環するため禁止する。
- 既存 service queue は無条件の絶対停止ではない。未到着と clearance 未充足では待ち、未割当 FCFS へ進まない。通常物理制約でその timestep に 0 台なら、現行規則に従って別 inlink を試し得る。既存 BATCH から 1 台以上通過済みなら未割当 FCFS へ移らない。
- 未割当 Vehicle の一時順位は到着時刻、arrival tiebreaker、Vehicle ID である。この一時順位を正式 BATCH 順位や恒久順位台帳へ書かない。TVT-MP の関数をそのまま使うとは断定しない。
- 各 Node の trigger は到着済み・未割当の 1 位 1 台である。その 1 台から得た 1 つの t を、その Node の全形成処理に使う。
- 同時到着の 2 位以下に個別の t を設けない。t_a、t_b は導入しない。
- 同時到着 Vehicle は特別な形成規則を持たない。時刻 T の時点ですでに実到着時刻、保存済み arrival tiebreaker、Vehicle ID により順位が判明している。時刻 T では未到着の Vehicle の順位は、全 World 仮想計算による仮想到着時刻、対応する arrival tiebreaker、Vehicle ID で判明する。順位判明後は、両者に同じ BATCH 形成規則（同じ t による距離条件等）を適用する。
- 暫定 horizon は 30 timestep である。今回対象となる全 Node の trigger 通過 timestep が得られれば、共通の全 World 仮想計算を早期終了する。未解決 Node が1つでも残る間は、Node 間相互作用を維持した同じ共通全 World を最大 horizon 30 まで継続する。解決済み Node も同じ仮想 World 内では交通状態の一部として引き続き進行するが、取得済みの trigger 通過 timestep を再計算・上書きしない。
- horizon 内に通過 timestep が得られない Node は Level 1 へ fallback する。新方式は Level 0 fallback を使わない。
- trigger Vehicle は時刻 T に対象 Node へ到着済みである。UXsim では到着 T の最速通過は T+1 である。t は 1 以上であり、t=0 は正常値として受理しない。
- **clearance=0（新 Level 1）:** 直前通過 inlink と trigger inlink が同じか異なるかにかかわらず追加 clearance 待ちは生じない。trigger 通過時刻は常に T+1、t は常に 1、対象距離は 0 である。1 つの BATCH は Node 端へ到着済みの未割当 Vehicle 1 台だけで構成する。Node 端へ未到着の後続 Vehicle を距離条件でその BATCH へ追加しない。「対象距離 0」は Node 全体で 1 台しか対象にならない意味ではない。複数の到着済み・未割当 Vehicle がいても trigger 順位、BATCH 形成、service queue 登録、max_batch_size 等の現行規則は変えない。到着順位は現在 Visit の arrival_time、arrival_tiebreaker、Vehicle ID により BATCH 形成時に決める（順位自体は Vehicle または Visit に保存されない）。
- **clearance=1（新 Level 1）:** 通過履歴なし、または直前通過と同じ inlink なら T+1、t=1。異なる inlink への方向切替で clearance 待ちが必要なら `max(T+1, last_order_control_entry_timestep + order_control_clearance_timesteps + 1)`（直前通過が T なら T+2、t=2）。t は 1 または 2 のみ。t=1 なら対象距離 0（意味は clearance=0 と同じ）、t=2 なら対象距離は `DELTAT × u`。
- clearance=0・clearance=1 いずれも新 Level 1 の t は horizon 30 以内に収まる。Level 0 コードの削除は別判断であり、削除済みとは書かない。
- 形成範囲は、保存済み `earliest_arrival_timestep` ではなく、時刻 T の実 World 位置と次の対象距離である。

```
対象距離 = (t - 1) × DELTAT × 当該inlinkの自由流速度u
```

- 残り距離が対象距離以内の Vehicle を、inlink の物理順に連続して含める。これは自由流なら T+t-1 までに到着し、T+t に潜在的に通過し得る範囲である。仮想 World で T+t までに実際に到着した Vehicle だけを構成員にしない。
- 現行 max_batch_size は維持する。有効な max_batch_size は 1 以上である。1 台 BATCH の Vehicle 数は max_batch_size >= 1 のもとで常に上限以下である。max_batch_size > 1 なら 1 台 BATCH の Vehicle 数は上限を下回り得る。max_batch_size = 1 なら各 BATCH の Vehicle 数は上限に等しい。clearance=0 かつ新 Level 1 の t=1 では対象距離 0 のため 1 つの BATCH は到着済み・未割当 Vehicle 1 台で構成される（当該 1 台 BATCH も max_batch_size >= 1 の上限以下）。max_batch_size=1 の BATCH は、同一 clearance、候補順位、network、需要、seed その他の対応条件のもとで FCFS に相当する。BATCH 実装の重要な検証契約として、max_batch_size=1 と FCFS のシミュレーション結果が完全一致することを確認する（現行 BATCH で確認済みの N=1 対 FCFS 一致性を、将来の全 World 仮想計算型 BATCH 改修後も回帰検証する。形成、service queue、clearance、通常物理制約、実通過が N=1 条件で FCFS と整合することを確認する）。
- N に達した方向でその形成を終える。残った到着済み未割当 Vehicle は翌 timestep の通常 trigger 順位へ戻る。特別な繰越・救済は設けない。arrival tiebreaker は再生成しない。既に BATCH へ入った Vehicle を重複登録しない。
- 実 World の評価終了 timestep でも形成を検討し、内部仮想計算だけ horizon 30 分を実行可能にする。実 World を評価終了後へ進めず、終了後の実交通を観測値にしない。端点の inclusive／exclusive と内部終了式は、TVT-MP 原典と横並び確認するまで断定しない。
- 仮想計算は T 以後に新 BATCH を作らない参照条件である。実 World は T 以後に BATCH を作る。制御前提が違うので、仮想到着・仮想通過と実績の差は当然である。その差を予測誤差、精度、Level 2 の当たり外れとして評価しない。監査は、確定した形成手順をコードが再現したかの確認である。

### 32.22.4 seed／RNG設計との接続

**§32.21.8**、**§32.21.10**、**§32.21.12**、**§32.21.13** の「BATCH レビュー後に追加要件を確認する」「レビュー未着手」は当時の記録として残す。レビュー後に判明した最新の追加要件は次である。

- arrival tiebreaker の同一 Visit 内不変は、新方式でも必須である。keyed 化で値の決め方は変わっても、同じ Visit を毎 timestep 再抽選しない。
- 全 World 仮想計算では、seed／RNG 改修後の Node 訪問識別を使う。同じ Vehicle・同じ Node・同じ Node 訪問番号の keyed tiebreaker を、仮想計算でも使う。
- 仮想計算専用 tiebreaker を生成しない。
- 現行 Level 2 mimic は route-choice keyed 乱数を直接使わない、という **§32.21** の判断を維持する。現行 Level 2 は inlink 待機 Vehicle の `route_next_link` を snapshot に固定し、通常の `Vehicle.update()` による route choice を行わせない。
- 将来の全 World 仮想計算は、現行 Level 2 mimic とは別の新処理である。Level 2 の局所 mimic を全 World 方式へ読み替えない。
- seed／RNG production 実装の具体的 BATCH 接続範囲は、今回のレビューで次のとおり整理された。先に seed／RNG 改修を実装し、route choice の keyed randomization、Link 別進入回数、attempt 状態、copy 契約、arrival tiebreaker の keyed 化と同一 Visit 内不変を正式状態にする。BATCH 大幅改修はその正式状態を再利用する。本節では seed／RNG production 実装を行わない。

### 32.22.5 確定事項と未確定実装手段

確定した研究契約は、実装手段が未定であることを理由に白紙へ戻さない。

確定した研究契約:

- 全 World 仮想計算と Node 間相互作用
- T-1 までの既存 BATCH 維持と、T 以後の仮想 World 内新規 BATCH 形成禁止
- 既存 service queue の条件付き優先と、未割当 Vehicle の一時 FCFS
- Node ごとに 1 位 trigger 1 台、Node ごとに 1 つの t。同時到着 2 位以下の個別 t は導入しない
- horizon 30 と、全 trigger 解決後の早期終了
- 未解決 Node は Level 1 fallback。Level 0 fallback は使わない（clearance=0・clearance=1 いずれも新 Level 1 の t は horizon 30 以内）
- clearance=0 では新 Level 1 の t は常に 1（通過 T+1、対象距離 0。1 BATCH = 到着済み未割当 1 台、未到着後続を距離で追加しない）
- clearance=1 では新 Level 1 の t は 1 または 2
- 対象距離 = (t-1)×DELTAT×u。時刻 T の実 World 位置を使う
- 1 台 BATCH は max_batch_size >= 1 で常に上限以下。max_batch_size=1 では各 BATCH Vehicle 数は上限に等しい
- N=1 BATCH 対 FCFS 完全一致性を将来の全 World 仮想計算型 BATCH 改修後も回帰検証する
- `earliest_arrival_timestep` を新形成範囲に使わない
- 同時到着 Vehicle と仮想計算中に順位判明する Vehicle は、順位判明後に同じ BATCH 形成規則（判明タイミングのみ異なる）
- 現行 max_batch_size を維持し、残存 Vehicle は翌 timestep の通常再評価
- 同一 Visit の arrival tiebreaker は翌 timestep でも不変
- 仮想対実績を予測精度比較しない。監査は形成手順の再現確認
- seed／RNG 改修を先に実装し、BATCH 大幅改修はその後

未確定の実装手段:

- 全 World 仮想計算 runner と、TVT-MP runner の再利用範囲
- snapshot／copy、BATCH 形成停止、未割当 FCFS の関数構造
- 仮想到着 collector、監査型、CSV／JSON
- 早期終了判定の配置と、horizon 端点のコード表現
- earliest_arrival 関連コードを残すか
- Level 0 API・コード・test を残すか
- 本番時の監査保存量、trial 条件
- branch 名、分岐元 commit、実装開始時期
- key から乱数を作るアルゴリズム、属性名、pickle／snapshot への具体反映（これらは **§32.21.10** の未確定手段のままである）

### 32.22.6 現在地と次の作業

- BATCH production の読取りレビューと、将来大幅改修の基本設計確定までが終わっている。
- production 実装はどちらも未着手である。
- 次は 3 メモの差分を利用者が Terminal で確認し、メモだけを commit する。commit 名には document を含め、実装前文書化なので complete は使わない。push は別指示である。
- その後、seed／RNG 改修を専用 branch と別チャットで実装・検証する。branch 作成を含む Git 操作は利用者が行う。Cursor には行わせない。
- seed／RNG 検証の後に BATCH 大幅改修へ進む。
- 30 反復本番へはまだ進まない。

### 32.22.7 参照先

- BATCH 専用の最詳細正本: `ORDER_EXCHANGE_PHASE4-6_BATCH_PROCESSING_DESIGN_NOTES.md` **§1H.28**
- seed／RNG 正本: 本メモ **§32.21**
- 進捗: `ORDER_EXCHANGE_PROGRESS_4.md` **§21.9.23**
- 現行 production の事実: BATCH 専用メモ **§1C**〜**§1H.27** とコード。**§1H.28** は未実装の将来設計である。
- **§1H.27.46** と後半 **##2**〜**##23** の「Level 2 未実装」等は当時の記録である。現行 Level 2 は **§1H.27.42** 以降で実装済みである。

### 32.22.8 検索語

BATCH大幅修正、BATCH大幅改修、BATCH新設計、全World仮想計算、BATCH全World baseline、trigger通過時刻、horizon 30、早期終了、Level 1 fallback、Level 0不使用、earliest arrival廃止、最早通過可能時刻、現在位置、自由流距離、(t-1)×DELTAT×u、潜在的通過可能、仮想到着順位、同時到着、後着、arrival tiebreaker不変、max batch size、未割当繰越、service queue、residual batch、既存BATCH、T以後新規BATCH形成禁止、処理契約監査、予測対実績比較をしない、seed改変後、production未変更、未実装、実装前設計、次の作業

## 32.23 seed／RNG改修とBATCH大幅改修の実装順、branch分離、現行BATCH保全方針の確定（2026-11-22）

執筆日は2026-11-22である。**§32.21** のseed／RNG契約と **§32.22** のBATCH設計は維持する。削除も書換えもしない。**§32.22** の「seed／RNG改修を先に実装する」、およびそれ以前の「BATCHレビュー未着手」は当時の歴史的記録として残す。本節は「seed／RNG改修を先に実装する」を否定しない。追加したのは、その前に現行基準を固定し、seed／RNGとBATCHを別branchにし、各変更境界でN=1 BATCH対FCFSを反証可能にする具体化である。

詳細正本は次である。本節はアルゴリズム詳細と乱数技術契約を複製しない。

`ORDER_EXCHANGE_SEED_RNG_AND_BATCH_IMPLEMENTATION_BRANCH_STRATEGY.md`

BATCH詳細側の接続要約は `ORDER_EXCHANGE_PHASE4-6_BATCH_PROCESSING_DESIGN_NOTES.md` **§1H.29**、進捗は `ORDER_EXCHANGE_PROGRESS_4.md` **§21.9.24** である。

- 案Cを正式採用した。現行seed環境でN=1基準を確認したあと、seed／RNG改修専用branchで実装・検証し、その受入れ済みcommitからBATCH大幅改修専用branchを派生させる。
- **追記（2026-12-23）:** 上記の branch 派生手順と「branch作成は未実施」は 2026-11-22 時点の記録である。seed／RNG 改修はその後完了している。新 BATCH 実装開始直前に branch 分離を判断する最新方針は **§32.42**。現行 BATCH 保全、新旧選択実行、採否3分類は維持する。
- seed／RNG branchを現在のproduction branchへ直接実装しない。BATCH branchを旧seed基準から直接派生させない。両改修を同じbranchで連続して未分離実装しない。branch名と分岐元commitは各branch作成直前に確定する。branch作成は未実施である。
- 旧seed結果と新seed結果の数値一致は要求しない。要求するのは各段階内部の横並び一致である。現行seed環境、seed／RNG改修後の共通seed環境、全World仮想計算型BATCH改修後の共通seed環境のそれぞれで、FCFS = N=1 BATCH である。
- 新BATCHは未実装・未採用の評価候補である。現行BATCHは現在動作している採用済み比較対象として保全する。正確性または性能が不足すれば現行BATCHを継続採用できる。新BATCHを実装したこと自体を採用理由にしない。
- 評価段階では、同一commit内で同じnetwork、OD、Vehicle plan、seed、clearance、max_batch_size等を用いて新旧を選択実行できる構造を基本方針とする。checkoutの繰返しだけに依存しない。`order_control_type="batch"` を黙って新方式へ置換しない。
- 評価中に新旧を併存させることと、採用後もproduction公開APIとして永久に両方を維持することは別判断である。旧runtime経路の恒久併存は未確定である。Git履歴とbranchに旧実装を残すことと、同じproductionで旧実装を恒久的に選択可能にすることを混同しない。採用可能と判明する前に旧経路を削除しない。

2026-11-22に、現行seed環境で200、1,000、5,000台のFCFS対N=1 BATCH Level 2を再確認し、いずれも comparison_class exact_match、集計不一致0、Vehicle-level不一致0だった。5,000台は Level 2 call 46428、resolved 46390、unresolved 38、fallback 38 を含めて完全一致した。10,000台は今回再実行していない。過去の正式exact_match実績を維持する。branch分岐前確認は200、1,000、5,000台で完了とする。

診断の厳密比較fieldは、集計11項目（total_vehicles、completed_trips、unfinished_trips、completed_ratio、total_travel_time、average_travel_time、average_delay、delay_ratio、total_distance_traveled、last_completed_trip_time、analyzer_reference_average_speed）、Vehicle別7項目（state、departure_time、arrival_time、travel_time、destination_name、traveled_route_link_names、log_t_link_history）、Vehicle名集合、completion_orderである。比較はPythonの `!=` による厳密一致であり、toleranceや丸めを用いない。assignment prefix と visit_id／batch_assignment／service unit の「none observed」2行は固定printであり、実構造比較の根拠にしない。BATCH assignmentやservice unitをFCFSとの完全一致fieldとして追加しない。

`tests_order_control_baseline_collector_uxsim.py` の `test_batch_passage_stops_before_physical_transfer_on_inconsistency` は、visit_id mismatch例外を期待する古いtestと現行collector契約の不一致として未解決である。記録は `ORDER_EXCHANGE_PROGRESS_3.md` にある。今回のexact_matchで解決したとは扱わない。この問題だけで通常実行のN=1一致性を否定もしない。

採否は次の3分類で行う。正式採用は未確定である。

1. 正確性不合格: 採用しない。修正または中止する。
2. 正確性合格だが性能・研究上の利点が不十分: 現行BATCHを正式方式として維持し、新BATCHはbranchと研究記録に残す。BATCH改修branchをproductionへ統合しない選択肢を維持する。
3. 正確性合格かつ評価上採用可能: 新BATCHを正式実装候補とし、その時点でproduction切替方法を決める。旧runtime経路を残すか削除するかは別途判断する。

単一条件の平均旅行時間改善や、実装完了自体を研究上の優位性とみなさない。全World計算の負荷が大きく30反復本番に不適切なら、現行BATCH継続を選べるようにする。性能はN=1一致性の合否条件にしない。5,000台の実行時間短縮の全てをshort TMAXだけの効果とは断定しない。

production seed／RNG改修、全World仮想計算型BATCH production実装、branch作成、30反復本番は未着手である。現行branchは `feature/intersection-order-control`、記録作成前の最新commitは `4c6d9da`、local HEADとremoteは一致確認済みだった。作業ツリーの無関係な変更・未追跡ファイルには触れない。Git操作は利用者がTerminalで行う。Cursorには行わせない。

参照先:

- 詳細正本: `ORDER_EXCHANGE_SEED_RNG_AND_BATCH_IMPLEMENTATION_BRANCH_STRATEGY.md`
- seed／RNG契約: 本メモ **§32.21**
- BATCH将来設計: 本メモ **§32.22**
- BATCH詳細: `ORDER_EXCHANGE_PHASE4-6_BATCH_PROCESSING_DESIGN_NOTES.md` **§1H.28**、**§1H.29**
- 進捗: `ORDER_EXCHANGE_PROGRESS_4.md` **§21.9.23**、**§21.9.24**
- 診断: `diagnostics/order_control/grid_n1_level_2_vs_fcfs_check.py`
- baseline collector既知問題: `ORDER_EXCHANGE_PROGRESS_3.md`

**検索語:** seed改修順序、RNG改修順序、BATCH改修順序、案A、案B、案C、現行基準固定、N=1 BATCH、FCFS完全一致、exact_match、200台、1000台、5000台、10000台、fallback 38、Level 2、short TMAX、branch分離、seed branch、BATCH branch、分岐元commit、現行BATCH保全、旧BATCH維持、新BATCH試作、新旧横並び、同一commit比較、production未統合、不採用、性能不十分、正確性不合格、採否判断、全World仮想計算、baseline collector、visit_id mismatch、未解決test、production未実装、branch未作成、30反復未着手、次の作業

## 32.24 4方式共通seed／RNG基盤の具体実装前調査・反証・補正後設計の確定（2026-11-22）

執筆日は2026-11-22である。詳細正本は `ORDER_EXCHANGE_SEED_RNG_AND_BATCH_IMPLEMENTATION_BRANCH_STRATEGY.md` **§14** である。本節は **§32.21** の研究契約を覆さない。§32.21.10 で未確定だった具体実装手段を、原典調査、Cursor の読取り専用反証、利用者の Terminal 独立確認、および反証後の補正で具体化した接続節である。**§32.21** から **§32.23** の本文は削除も書換えもしない。

関係:

- **§32.21** は、4方式共通 seed／RNG 改修の研究契約の正本である。
- **§32.22** と BATCH 詳細 **§1H.28** は、将来の全 World 仮想計算型 BATCH の未実装設計である。現行 BATCH Level 2 ではない。
- **§32.23**、BATCH 詳細 **§1H.29**、進捗 **§21.9.24** は、branch 分離、現行 BATCH 保全、N=1 基準固定、案 C 採用の正本である。
- 進捗の対応節は `ORDER_EXCHANGE_PROGRESS_4.md` **§21.9.25** である。
- **§32.23** にある「branch 作成は未実施」「現行 branch は `feature/intersection-order-control`」は、その節を書いた時点の記録である。本節時点では seed／RNG 改修 branch `feature/common-seed-rng-foundation` が作成済みであり、分岐元 commit は `fde6865`、remote push は未実施である。

確認の区別:

- 原典調査は、`uxsim/uxsim.py` の World 初期化、origin 生成、BATCH 実通過、両 FCFS、共通物理移動、通常 merge、`Node.transfer`、Vehicle の更新と route choice、Visit 開始、到着記録、`World.copy`、baseline driver の dill 往復、Candidate local state の `real_world.copy()`、局所前進と rollback、binding 通過、unbound FCFS transfer、TVT physical transfer の通常 merge 呼び出し、Level 2 mimic、Candidate 選択の既存 seed material、および影響する既存 test 群を読んだ結果である。
- Cursor 反証の総合判定は「条件を追記すれば実装へ進める」だった。blocking 反例はなかった。high 相当の条件は4件だった。Cursor 報告を無条件には正本化していない。
- Terminal 独立確認のあと、Candidate 局所 binding 通過について1件補正した。Cursor は、target Node の新規到着がコピー前に進入済みの inlink 上で起きるため、binding 経路の Link 進入 helper は当座の訪問番号計算には必須ではない、と整理していた。採用した設計は、局所 World 内で outlink へ物理進入したなら、その局所 World の Link 進入回数を増やし、その訪問中の in-trip attempt を 0 に戻す。属性の意味を実 World、baseline 全 World、Candidate 局所 World で揃えるためである。§32.21 の研究契約の変更ではない。

総合判定:

- 研究契約は現行 production の処理順と矛盾しない。
- blocking 反例はない。
- 次の条件を入れれば実装へ進める。
- seed／RNG 改修を BATCH 大幅改修より先に行う案 C を維持する。順序を変える反例は見つからなかった。
- 新 BATCH は未実装・未採用である。現行 BATCH は保全する。
- production の seed／RNG 実装、test 変更、診断変更、simulation は未実施である。

確定した具体条件:

- `random_seed=None` では、`SeedSequence(None)` を用途ごとに別呼び出ししない。World 生成時に内部 entropy を1回だけ確定し、pickle 可能な正規化済み内部表現として保存する。保存形式は現時点で tuple と断定しない。有力候補は非負 Python 整数、またはその明示的な列であり、最初の実装単位の専用 test で確定する。公開の `W.random_seed` と、正規化済み内部 entropy は区別する。keyed helper は公開 seed を都度読み直さない。公開 API の一括厳格化は行わない。keyed 値と通常 merge 用 RNG の正本は、その保存済み entropy である。生成後に `W.random_seed` を書き換えても entropy は変えない。明示整数 seed の独立 World は同じ key で一致する。`None` の独立 World 同士は一致を要求しない。同一 World とその baseline／Candidate copy は一致を要求する。`W.rng` の state から entropy を導かない。dill／pickle の restore は `World.__init__` を再実行しない。
- 最終候補 0 件では乱数も attempt も使わず、現行の選択不能を成功へ変えない。1 件は直接選択で、乱数も attempt も使わない。2 件以上の確率的選択だけ attempt を消費する。preference 合計 0 かつ 2 件以上は一様選択であり、attempt は消費する。
- Node 訪問番号は、その Node を終端とする全 inlink の Link 別進入回数の合計である。合計が 0 のとき訪問番号 1 へ補正しない。到着記録時に 1 未満なら不整合として停止する。手動 fixture の欠落を production が埋めない。
- 通常 merge 用の順次消費 RNG は、`_transfer_normal_merge()` の非 hard deterministic 分岐で、shuffle と Vehicle choice の双方に使う。名称は「signalized 専用」ではない。信号の有無で追加分岐しない。FCFS、BATCH、TVT-MP 確定順位には導入しない。`hard_deterministic_mode=True` では消費しない。4方式比較の中で通常 merge を使うのが signalized UXsim である、という研究上の文と、この関数の全 caller を混同しない。
- Candidate binding の局所通過でも、局所 World 内の Link 進入状態を更新する。Candidate は対象 Node から outlink へ物理進入し、outlink 上を下流端まで処理する。下流端では boundary により退出、sink 相当として扱う。下流 Node へ通常の Vehicle として進入させず、新しい Node Visit と通常 route choice は発生させない。局所前進は同一 inlink 上の移動であり、そこで Link 回数は増やさない。変更は copy 内だけであり、実 World へ戻さない。
- 現行 BATCH Level 2 へ、Link 別進入回数と route-choice attempt は追加コピーしない。mimic 内物理通過へ共通 helper も接続しない。Level 2 mimic は正式な将来交通 World 状態を構築するものではなく、局所通過時刻推定に限定された例外である。このため新状態を追加コピーせず、mimic 内物理通過へ helper を接続しない。Candidate 局所 World および将来の全 World 型 BATCH には、この例外を適用しない。`begin_order_control_visit_on_link_entry` の内部へ helper を埋め込まない。Level 2 は通常 route choice と `record_order_control_node_arrival` を呼ばない。

実装原則: 根幹の Python は、短さや技巧より、初心者が処理順、key の構成、counter の更新位置を追える明示的な書き方を優先する。helper に seed 正規化、key 構築、hash、カテゴリ選択、counter 更新を過度に詰め込まない。確定した研究契約を、コードを短くする目的で省略しない。高度な技法が必要なときは、単純な方法では不十分な理由と、入出力、不変条件、再現性への影響を書く。

次の直接作業は、今回の Markdown 差分を利用者が Terminal で独立確認することである。その後の予定は、必要なら文書修正、対象 Markdown だけの stage と commit、commit 結果と最新 commit と残存変更の確認、push は別指示、push 後の status と最新 commit と local／remote 一致の確認、その後に内部 entropy と pure keyed helper の最小実装単位へ進むことである。利用者への指示は、その時点で次に実行する内容だけを提示する。Git 操作は利用者が Terminal で行う。Cursor には行わせない。作業ツリーの無関係な既存変更と未追跡ファイルには触れない。

**検索語:** seed RNG具体実装前調査、Cursor反証、Terminal独立確認、blockingなし、条件付き成立、random_seed None、内部entropy、単一entropy、stable hash、keyed randomization、pure function、domain separator、origin attempt、in-trip attempt、候補0件、候補1件、候補2件以上、Link別進入回数、Node訪問番号、合計0不整合、arrival tiebreaker、通常merge RNG、signalized専用ではない、_transfer_normal_merge、baseline全World、Candidate局所World、Candidate binding通過、outlink下流端、sink相当、下流Nodeへ通常進入しない、Candidate rollback、現行BATCH Level 2、mimic、追加コピー不要、N=1 BATCH、FCFS完全一致、fallback 38、旧seed結果非互換、production未実装、test未変更、次の作業、seed改修前に確認したこと、RNG実装前の問題、CandidateでLink回数を増やすか、BATCH Level 2に新状態をコピーするか、merge乱数をどこへ分けるか、random_seedがNoneのとき、route choice候補が0件のとき、arrival tiebreaker再訪、Node訪問番号が0、FCFSとN=1 BATCHが一致しなくなった、seed改修のテスト範囲、feature/common-seed-rng-foundation、fde6865

## 32.25 内部entropy保存とpure keyed helperの最小実装・反証・受入れ（2026-11-22）

執筆日は2026-11-22である。詳細正本は `ORDER_EXCHANGE_SEED_RNG_AND_BATCH_IMPLEMENTATION_BRANCH_STRATEGY.md` **§15** である。本節は **§32.21** の研究契約と **§32.24** の実装前設計を覆さない。**§32.21** から **§32.24** の本文は削除も書換えもしない。

関係:

- **§32.21** は、4方式共通 seed／RNG 改修の研究契約の正本である。
- **§32.24** は、実装前の具体設計確定である。
- **§32.25** は、最初の最小実装単位の実装結果である。
- 進捗の対応節は `ORDER_EXCHANGE_PROGRESS_4.md` **§21.9.26** である。**§21.9.25** は実装前調査完了の進捗として残す。
- **§14** は実装前調査と具体設計の正本である。**§15** は、その最初の単位を実装・反証・検証した結果の正本である。

最初の最小実装単位は、受入れ可能になった。受入れ範囲は、World 内部 entropy の保存と pure keyed helper だけである。4方式共通 seed／RNG 改修全体の完了ではない。route choice、arrival tiebreaker、通常 merge、Vehicle counter への production 接続は未実装である。現行 BATCH Level 2、Candidate、baseline の処理は変更していない。新 BATCH は未実装・未採用である。

実装した production は `uxsim/uxsim.py` と `uxsim/common_seed_rng_keyed_uniform.py` である。専用 test は `tests_common_seed_rng_keyed_uniform.py` である。

World 内部 entropy:

- `World.__init__()` は、既存の `W.rng`、`SeedSequence(random_seed)`、`spawn(1)[0]`、`W.order_control_rng`、`W.random_seed` のあとで、同じ `order_control_seed_sequence.entropy` を1回だけ正規化して保存する。
- 属性名は `W._common_seed_rng_internal_entropy` である。
- 新しい `SeedSequence(None)`、追加 spawn、Generator draw、`W.rng` の state からの導出はしない。
- 公開 `W.random_seed` は従来どおりの公開値である。keyed helper はこれを読み直さない。生成後に書き換えても内部 entropy は変わらない。
- 保存形式は、非空 tuple of non-negative Python int である。NumPy 2.3.5 では、明示整数 seed でも `None` でも `SeedSequence.entropy` は Python int であり、分割せず1要素 tuple にする。`None` の値は、World 生成時に1回だけ得た OS 由来の大きな整数である。
- NumPy 整数 scalar も Python int の1要素 tuple にする。bool、負整数、float、str、bytes、bytearray、dict、None、空 iterable、不正要素、非 iterable の不正型は `ValueError` で拒否する。非 iterable の生の `TypeError` は外へ漏らさない。

pure keyed helper:

- 最上位は `keyed_uniform_value(...)` である。入力は、正規化済み内部 entropy、非空 domain、非空 tuple の key parts である。
- key parts は非空 str と非負 Python int だけを正式に受ける。bool、負整数、空 str、未対応型、空 tuple は拒否する。
- 空 tuple を拒否するのは、origin、in-trip、arrival tiebreaker の key 構築漏れを隠さないためである。domain だけの派生にこの helper を使わない。将来の通常 merge 用 seed 派生は別 helper とする。
- pure function である。mutable global state、Generator、counter、cache はない。呼出し順と回数に依存しない。attempt を変えない。
- `W.rng` と `W.order_control_rng` を消費しない。

serialization version 1:

- 正本は `SERIALIZATION_VERSION = 1` である。`FORMAT_PREFIX` は `b"UXSIM_COMMON_SEED_RNG_V"` と、version の ASCII decimal から構築する。version 1 の prefix bytes は `b"UXSIM_COMMON_SEED_RNG_V1"` のままである。
- layout は、fixed prefix、entropy field `E`、domain field `D`、key-part count、順序付き key parts である。文字列 tag は `S`、非負整数 tag は `I`、非負の符号 marker は `0x00` である。長さと整数は big-endian である。
- `("ab", "c")` と `("a", "bc")`、`(1, 23)` と `(12, 3)`、`"1"` と `1`、domain の違い、key 順序の違いを区別する。Python 組込み `hash()`、`id()`、`repr()` だけへの依存は使わない。

SHA-256 と53-bit 一様値:

- `hashlib.sha256` の digest 32 bytes を使う。process-wide hash randomization にも外部 package にも依存しない。
- digest 先頭8 bytes を big-endian の64-bit 整数として読み、上位53 bits を残す。shift は11である。その整数を `2**53` で割る。結果は `0.0 <= value < 1.0` であり、`1.0` は返さない。modulo bias はない。NumPy Generator は作らない。
- 53 bits は Python float の有効整数精度に対応する。それ以上をそのまま float へ入れると丸めで契約が不明確になる。digest の残り24 bytes は一様値に使わない。

確認の区別:

- 初回実装のあと、利用者の Terminal 確認では、専用 test 19件、`py_compile`、`tests_order_control_rng.py`、`test_world_copy` の1 passed が成功した。6 warnings は既存の未登録 `pytest.mark.flaky` と NumPy の collection warning であり、今回の失敗ではない。`git diff --check` の出力はなかった。この成功だけでは受入れ完了としなかった。
- その後、Cursor Grok 4.7、effort high の読取り専用反証を行った。Cursor は編集、test、Git を行っていない。総合判定は「小修正後に受入れ可能」だった。blocking はなかった。現在の正しい入力で production 結果を誤らせる反例はなかった。
- high は、固定ベクトルがないことと、空 `key_parts=()` が一様値を返すことだった。medium は、正規化入口、version と prefix の二重正本、明示 seed の具体値未固定だった。`_append_uint64()` の追加重複検証は不要と判断した。caller は長さと非負 magnitude 長だけであり、`2**64` へ届く前にメモリ上不可能だからである。
- 反証後の限定修正で、空 key の拒否、NumPy 整数 scalar の1要素 tuple、str／bytes／bytearray／dict の反復前拒否、非 iterable の `TypeError` を `ValueError` へ変換、version から prefix を構築、専用 test を23件にした。seed 0、1、7 の内部 entropy はそれぞれ `(0,)`、`(1,)`、`(7,)` と固定した。

固定ベクトルの転記失敗は、production serializer の欠陥ではない。入力は entropy `(1,)`、domain `"d"`、key `("a", 1)` である。正しい serialization は162 hex characters、81 bytes である。正しい hex は `555853494d5f434f4d4d4f4e5f534545445f524e475f5631450000000000000001000000000000000101440000000000000001640000000000000002530000000000000001614900000000000000000101` である。正しい SHA-256 は `02b81eccf53766e351c8bc3b042a94a09aa4fcb972b99fcb205ab2793870e199` である。正しい53-bit 整数は `95674047571692` である。正しい uniform value は `0.0106219530473175` である。

経緯は次のとおりである。Cursor の最初の固定 hex は79 bytes だった。Terminal 専用 test は `AssertionError` になり、actual 81 bytes と fixed 79 bytes の差が分かった。Cursor へ限定修正を依頼したあと、Cursor は81 bytes へ直したと報告したが、実ファイルは80 bytes で、Terminal の `same` は False だった。Cursor の報告と実ファイルは2回一致しなかった。3回目は Cursor へ依頼せず、利用者が Terminal で production serializer の actual hex を直接読み、固定リテラルへ書いた。書込み後は actual と fixed がともに162 chars、81 bytes で、`same = True` だった。digest と53-bit 整数は、この81-byte 列から Terminal で独立算出し、既存の固定値と一致していたので変更していない。

教訓は、長い zero 列の固定 hex を Cursor の転記だけで確定しないこと、actual bytes を Terminal で直接取ること、文字数と bytes 数を確認すること、完了報告だけで終了しないこと、test 失敗時には固定ベクトル自体を先に比較することである。

最終検証は利用者が Terminal で行った。`py_compile` は対象3ファイルでエラーなしだった。専用 test 23件は `Common seed/RNG keyed uniform tests passed.` だった。`tests_order_control_rng.py` は `Order-control RNG tests passed.` だった。固定ベクトルは same True だった。`git diff --check` の出力はなかった。過去の `test_world_copy` は1 passed で、6 warnings は既存 warning である。

受入れ理由は、blocking がないこと、high と medium を限定修正したこと、固定ベクトルで serialization を監査できること、専用 test と既存 RNG 回帰と World copy が成功したこと、shared RNG を消費しないこと、route choice 等へ未接続であること、対象外 production を変えていないこと、初心者が追える関数分割を維持したことである。test 成功だけを受入れ理由にはしない。

未実装のまま残るもの:

- Vehicle の Link 別進入回数、origin attempt、in-trip attempt、共通 Link 進入 helper、通常 production の5進入経路、Candidate binding 通過への接続
- origin と in-trip の route choice keyed 化、候補0件／1件／2件以上の production 分岐
- arrival tiebreaker の keyed 化、Node 訪問番号
- 通常 merge 用 sequential RNG と `_transfer_normal_merge()` への接続
- baseline と Candidate での実使用
- N=1 BATCH 対 FCFS の統合回帰、4方式統合回帰、performance 確認

次の直接作業は、今回の Markdown 差分を利用者が Terminal で独立確認することである。その後の予定は、必要なら文書修正、production 2ファイルと専用 test 1ファイルと対象 Markdown 3ファイルだけを明示して stage、commit、commit 結果と最新 commit と残存変更の確認、push は別指示、push 後の status と最新 commit と local／remote 一致の確認、その後に Vehicle 状態と Link 進入 helper へ進むことである。利用者への指示は、その時点で次に実行する内容だけを提示する。Git 操作は利用者が Terminal で行う。Cursor には行わせない。

**検索語:** 内部entropy実装、pure keyed helper、common seed RNG、最小実装単位、World内部entropy、_common_seed_rng_internal_entropy、normalize_seed_sequence_entropy、keyed_uniform_value、serialization version 1、FORMAT_PREFIX、SHA-256、53-bit、2の53乗、mutable RNG非消費、W.rng非消費、order_control_rng非消費、空key拒否、NumPy整数scalar、bytes拒否、dict拒否、固定ベクトル、fixed vector、81 bytes、162 hex characters、02b81ecc、95674047571692、0.0106219530473175、固定hex転記失敗、79 bytes、80 bytes、Cursor報告不一致、Terminal直接修正、専用test 23件、既存RNG回帰、World copy、blockingなし、小修正後受入れ、route choice未接続、arrival tiebreaker未接続、normal merge未接続、Vehicle counter未実装、次の作業、seed RNGの最初の実装、固定値testが失敗した、serialization hexが足りない、Cursorの修正報告と実ファイルが違う、entropyをどこへ保存したか、shared RNGを消費しない乱数、route choice接続前の基盤、次の実装単位、feature/common-seed-rng-foundation、fde6865

## 32.26 Vehicle状態とLink物理進入helperの実装・反証・受入れ（2026-11-23）

執筆日は2026-11-23である。詳細正本は `ORDER_EXCHANGE_SEED_RNG_AND_BATCH_IMPLEMENTATION_BRANCH_STRATEGY.md` **§16** である。本節は **§32.21** の研究契約と **§32.24** の実装前設計を覆さない。**§32.21** から **§32.25** の本文は削除も書換えもしない。

関係:

- **§32.21** は、4方式共通 seed／RNG 改修の研究契約の正本である。
- **§32.24** は、実装前の具体設計確定である。
- **§32.25** は、内部 entropy と pure keyed helper の実装結果である。
- **§32.26** は、Vehicle 状態と Link 物理進入 helper の実装結果である。
- 進捗の対応節は `ORDER_EXCHANGE_PROGRESS_4.md` **§21.9.27** である。**§21.9.26** は前の実装単位の進捗として残す。
- **§14** は実装前設計の正本である。**§15** は内部 entropy と pure keyed helper の正本である。**§16** は本節の詳細正本である。

この単位は受入れ可能になった。受入れ範囲は、Vehicle の 3 状態、Link 物理進入 helper、正式進入経路への接続、Candidate と Level 2 の接続区別だけである。4方式共通 seed／RNG 改修全体の完了ではない。route choice の keyed 化、attempt 増分、arrival tiebreaker の keyed 化、通常 merge 用 RNG は未実装である。新 BATCH は未実装・未採用である。test 成功だけを受入れ理由にはしない。

production は `uxsim/uxsim.py` と `uxsim/order_control_tvt_mp_candidate_binding_transfer.py` である。専用 test は新規の `tests_vehicle_link_entry_state.py` である。初期状態、helper、origin、BATCH、両 FCFS、共通移動、loop、Candidate、Level 2、World copy、小規模行程を既存 test へ足すと責務がぼやけるため、新規ファイルにした。

Vehicle へ追加した 3 状態:

- `link_entry_count_by_link_name` は、`Vehicle.__init__()` の空 dict である。Vehicle ごとに別 object である。key は正式 Link 名である。value は、その Vehicle がその Link へ物理進入した累積回数である。初回は 1、同じ Link への再進入は 2 以上、進入失敗では増えない、行程終了では消さない。現在 Link だけの重複属性、Node 別 counter、`order_control_visit_id` の流用、`log_t_link` を正本にすること、Link object、object identity、新しい整数 Link ID は使わない。正式 Link 名は、World 内で一意であり、auto rename 後の正式名であり、real World と copy で同じ文字列であり、object identity に依存せず、将来の key serializer へ非空 str として渡せ、初心者が確認しやすい。
- `current_link_route_choice_attempt_count` の初期値は 0 である。現在 Link 訪問中の確率的 in-trip route choice の試行回数である。今回は増分しない。新しい Link への物理進入で 0 に戻す。同じ Link 上の待機と Candidate 局所前進では reset しない。
- `origin_route_choice_attempt_count` の初期値は 0 である。最初の Link へ入る前の確率的 origin route choice の試行回数である。今回は増分しない。Link 進入 helper は変更しない。最初の Link へ進入しても reset しない。今回検証したのは初期値と不変性だけである。

共通 helper は `Vehicle.record_successful_physical_link_entry()` である。現在の `vehicle.link.name` の回数を 1 増やし、current Link attempt を 0 に戻す。物理進入成功後、`vehicle.link` が進入後の Link を指し、同じ進入につき 1 回、Visit 開始の前に呼ぶ。`vehicle.link is None` は原因の分かる `ValueError` である。link、origin attempt、Visit、visit id、arrival tiebreaker、route choice、append、pop、capacity、Node 訪問番号、output、audit は変えない。2 回呼べば 2 回分として数える。検出用の追加状態は持たない。caller が 1 回だけ呼ぶ。

helper は `begin_order_control_visit_on_link_entry()` の内部へ入れていない。Level 2 mimic も Visit 開始を呼ぶ。Level 2 へ正式 Link 進入状態を自動接続しない。Link 進入状態と order-control Visit は別責務である。Candidate binding には接続し、Level 2 には接続しない。

通常 production の 5 経路。最終確認の call site は `uxsim.py` の 5 箇所であり、すべて Link 代入のあと、Visit 開始の前である。

- origin の `Node.generate()` は、進入条件成立後、`veh.link = outlink`、lane／leader、append、arrival log、`cum_arrival`、`link_arrival_time`、helper、Visit 開始、capacity 減算の順である。入口空間や流入容量不足の `break` では呼ばない。origin attempt は今回変えない。helper と Visit 開始は capacity 減算より前なので、Visit 開始の例外では counter 更新済み・capacity 未減算になり得る。この非 atomic な順序は helper 追加前からある。helper は既に成立した物理進入へ追随する。経路全体は atomic 化していない。
- BATCH 実通過の `_transfer_vehicle` は、物理条件のあと、容量減算と pop のあと、`veh.link = outlink` の直後に 1 回である。`_can_transfer` 不成立では呼ばない。Level 2 の `_transfer_vehicle_reference` とは別である。
- `transfer_fcfs_no_clearance()` は正式通過だけ、`veh.link = outlink` の直後、Visit 開始の直前である。容量、入口空間、物理先頭を満たさないときは呼ばない。
- `transfer_fcfs_clearance()` は judgment が `pass` のときだけ、同じ位置である。clearance 未充足と容量不足では呼ばない。baseline collector の既存順序は変えていない。
- `_transfer_one_vehicle_between_links()` は `vehicle.link = outlink` の直後、Visit 開始の直前である。通常 merge と TVT-MP 確定順位は、この共通関数を 1 回呼ぶ。caller 側には helper を足していない。二重計上しない。

Candidate binding は `order_control_tvt_mp_candidate_binding_transfer.py` の `_transfer_one_vehicle_like_uxsim()` である。call site は 1 箇所である。順序は `local_vehicle.link = outlink`、helper、Visit 開始である。local World は real World の copy であり、dict は別 object である。局所の outlink 進入を記録し、outlink 回数を増やし、current Link attempt を 0 に戻し、origin attempt は変えない。real Vehicle へ戻さない。通常 route choice は発生しない。outlink 上を下流端まで処理し、下流端は退出、sink 相当であり、下流 Node へ通常進入させず、新しい Node Visit と通常 route choice は発生させない。共有関数のため、Candidate unbound 局所 FCFS も同じ正式な局所進入として更新される。これは契約違反ではない。

非接続:

- Candidate 局所前進の正式関数 `advance_tvt_mp_candidate_local_vehicles_and_register_new_arrivals` は、同一 inlink 上の前進と到着登録である。Link 別進入回数、current Link attempt、origin attempt は変えない。call site は 0 箇所である。
- Level 2 は `_transfer_vehicle_reference`、mimic への新状態の追加コピー、Visit 開始の内部へ接続しない。mimic Vehicle は `Vehicle.__init__()` の初期値を持つ。回数は空 dict、attempts は 0、real の値は追加コピーしない。mimic 内通過後も空である。正式な将来交通 World ではない。局所通過時刻推定の限定例外であり、Candidate や将来の全 World 型 BATCH へ一般化しない。call site は 0 箇所である。
- `Vehicle.end_trip()`、`vehicle.link = None`、進入失敗、同一 Link 上の位置更新、到着登録だけ、route choice だけ、baseline snapshot、World copy、log、rollback と snapshot 復元も非接続である。復元は新しい進入ではなく、保存済み状態を戻す。

専用 test は 17 件である。名前と保証は **§16.9** と同一である。helper 直接 test は正式経路を証明しない。origin、BATCH、両 FCFS、共通移動、通常 merge、loop は正式経路を実行する。Candidate binding は copy 側だけを確認する。Candidate 局所前進は正式関数を呼ぶ。Level 2 は実動作と source-level の両方である。World copy は値の継承と dict 非共有である。単一路行程は小規模な既存交通結果の非変更である。source-level test だけを受入れ根拠にしない。

初回専用 test では `py_compile` は成功し、`test_level2_reference_transfer_does_not_record_link_entry` だけが失敗した。例外は `'_mimic_up_link1' is not Node in this World` である。`_create_mimic_vehicle()` は real inlink `link1` の origin を `_mimic_up_link1`、destination を `merge` とする。test は通常 merge network を mimic に流用し、`_mimic_up_link1` がなかった。production 欠陥ではなく fixture 不整合である。test へ `_build_level2_mimic_world_for_real_merge` を追加し、`merge`、`_mimic_up_{link_name}`、`_mimic_sink_{link_name}`、real Link から mimic Link への mapping を置いた。mimic `link1` は `_mimic_up_link1` から `merge`、mimic `out` は `merge` から `_mimic_sink_out` である。production は変えていない。修正後は `py_compile` 成功、専用 17 件成功、表示は `Vehicle link-entry state tests passed.` である。

既存回帰は利用者の Terminal 確認である。Candidate binding は `binding transfer scan tests passed (21 tests).` である。BATCH transfer は `Order-control batch transfer tests passed.` である。FCFS transfer は `FCFS order control transfer test passed.` である。Level 2 reference は `All 20 Level 2 reference tests passed.` である。表示された単一 call 0.20 ms は参考値であり、性能合否には使わない。存在しない `tests_order_control_batch.py` と `tests_order_control_fcfs.py` の `No such file or directory` は、案内したファイル名の誤りであり、実装 test の失敗ではない。

Cursor Grok 4.7、effort high の読取り専用反証は、編集、test、`py_compile`、simulation、Git を行っていない。総合判定は、このまま受入れ可能である。blocking はない。high はない。正式接続は通常 5 経路と Candidate 局所 transfer の 1 経路である。通常 merge と TVT-MP 確定順位は共通物理移動を 1 回、binding と unbound 局所 FCFS は共通局所 transfer を 1 回呼ぶ。二重計上はない。進入失敗、Candidate 局所前進、Level 2 は非接続である。baseline fork 後の正式進入も通常 5 経路である。helper は `link is None` の最小検査で足り、過剰な重複検証と二重呼出し検出状態は持たない。medium は、Candidate 局所前進 test の対象不一致と、AST が間接呼出しを見逃し得ることである。low は、Level 2 fixture が production builder の再実装であること、unbound 専用 test がないこと、単一路 test が RNG と旅行時間を固定しないこと、0.20 ms が参考値であることである。追加必須の既存回帰はない。N=1 は統合回帰、baseline route choice は将来接続時である。

Candidate 局所前進 test の対象誤りは、production 契約の不成立ではない。test 名は局所前進だが、呼んでいたのは Level 2 の `_advance_inlink_vehicles` だった。production 読取りでは helper も新 Link 代入もなかった。不一致は残さず、test だけを直した。`_advance_inlink_vehicles` の import と呼出しを削除し、`advance_tvt_mp_candidate_local_vehicles_and_register_new_arrivals` を、正式な初期化順の local state で、binding transfer が起きない条件のあと 1 回呼ぶ。local Vehicle は同じ `link1`、回数は `{"link1": 1}`、current attempt は 4、origin attempt は 2、real Vehicle も不変である。test 数は 17 のままである。Terminal で import と正式関数呼出しを独立確認した。Level 2 関数の参照は説明 comment だけである。`git diff --check` の出力はなく、専用 17 件の再実行は成功し、表示は `Vehicle link-entry state tests passed.` である。

最終確認は、`uxsim.py` の 5 箇所、Candidate binding transfer の 1 箇所、Level 2 の 0 箇所、Candidate 局所前進の 0 箇所、6 接続は Link 代入後かつ Visit 開始前、3 属性の初期化、`py_compile` 成功、専用 17 件、Candidate binding 21 件、BATCH transfer、FCFS transfer、Level 2 reference 20 件、反証の blocking／high なし、test 修正後の専用 17 件、`git diff --check` 出力なしである。広範な simulation、benchmark、N=1 回帰は実行していない。

受入れ理由は、経路網羅、5 経路と Candidate 局所 transfer、二重計上なし、失敗時非接続、helper の狭い責務、Level 2 非接続、局所前進非接続、copy の値継承と dict 非共有、専用 17 件、直接関係する既存回帰、blocking／high なし、test 対象誤りの修正と正式関数での再検証、route choice 等への未接続、可読性の維持である。正しさ、処理順、3属性の comment、helper 2点、6接続位置の統一、意味のある中間名、内包表記と過度な合成を避けること、例外の明示、test の準備・実行・期待の分離、実 World と Candidate と Level 2 の区別、Terminal 独立確認、test 成功だけで受入れないこと、を維持した。今後の Cursor 実装指示にもこの原則を含める。

未実装のまま残るもの:

- origin と in-trip の route choice keyed 化、origin attempt と in-trip attempt の増分、候補 0 件／1 件／2 件以上の production 分岐変更
- arrival tiebreaker の keyed 化、Node 訪問番号の実利用
- 通常 merge 用 sequential RNG と `_transfer_normal_merge()` の乱数変更
- baseline route choice と Candidate route choice での実使用
- N=1 BATCH 対 FCFS の完全一致、4方式統合回帰、performance 確認

**§14.17** の順序を再確認した。次の実装単位は origin と in-trip route choice の keyed 化である。arrival tiebreaker、通常 merge 用 RNG、統合回帰はその後である。

次の直接作業は、今回の Markdown 差分を利用者が Terminal で独立確認することである。その後の予定は、必要なら文書修正、production 2 ファイルと専用 test 1 ファイルと対象 Markdown 3 ファイルだけを明示して stage、commit、commit 結果と最新 commit と残存変更の確認、push は別指示、push 後の status と最新 commit と local／remote 一致の確認、その後に origin と in-trip route choice の keyed 化へ進むことである。利用者への指示は、その時点で次に実行する内容だけを提示する。Git 操作は利用者が Terminal で行う。Cursor には行わせない。

**検索語:** Vehicle状態、Link進入回数、link_entry_count_by_link_name、current_link_route_choice_attempt_count、origin_route_choice_attempt_count、record_successful_physical_link_entry、物理進入成功、Link名key、正式Link名、origin進入、BATCH実通過、FCFS clearanceなし、FCFS clearanceあり、_transfer_one_vehicle_between_links、Candidate binding、Candidate unbound FCFS、Candidate局所前進非接続、Level 2非接続、_transfer_vehicle_reference、begin_order_control_visit_on_link_entry、helperをVisit内部へ入れない、二重計上なし、進入失敗非接続、loop再進入、World copy、dict非共有、Level 2 fixture、_mimic_up_link1、_mimic_sink_out、Candidate局所前進test対象誤り、advance_tvt_mp_candidate_local_vehicles_and_register_new_arrivals、専用test 17件、Candidate binding 21件、BATCH transfer、FCFS transfer、Level 2 reference 20件、blockingなし、highなし、route choice未接続、attempt増分未実装、arrival tiebreaker未実装、normal merge RNG未実装、次の作業、feature/common-seed-rng-foundation、ef008ce、VehicleがLinkへ何回入ったか、同じLinkへ再進入した回数、新しいLinkへ入るとattemptが0になる、origin attemptをresetしない、CandidateでLink回数を増やすか、Level 2でLink回数を増やすか、Link進入helperの接続漏れ、Link進入回数が二重になった、Candidate局所前進でcounterが変わった、Level 2 mimicへcounterをコピーするか、test名と実際の関数が違った、_mimic_up_link1がない、Vehicle状態実装後の次作業

## 32.27 origin・in-trip route choice keyed化の実装・反証・受入れ（2026-11-23）

執筆日は2026-11-23である。詳細正本は `ORDER_EXCHANGE_SEED_RNG_AND_BATCH_IMPLEMENTATION_BRANCH_STRATEGY.md` **§17** である。本節は **§32.21** の研究契約と **§32.24** の実装前設計を覆さない。**§32.21** から **§32.26** の本文は削除も書換えもしない。

関係:

- **§32.21** は、4方式共通 seed／RNG 改修の研究契約の正本である。
- **§32.24** は、実装前の具体設計確定である。
- **§32.25** は、内部 entropy と pure keyed helper の実装結果である。
- **§32.26** は、Vehicle 状態と Link 進入 helper の実装結果である。
- **§32.27** は、origin・in-trip route choice keyed 化の実装結果である。
- 進捗の対応節は `ORDER_EXCHANGE_PROGRESS_4.md` **§21.9.28** である。**§21.9.27** は前の実装単位の進捗として残す。
- **§14** は実装前設計の正本である。**§15** は内部 entropy と pure keyed helper の正本である。**§16** は Vehicle 状態と Link 進入 helper の正本である。**§17** は本節の詳細正本である。

この単位だけを受入れ可能とした。4方式共通 seed／RNG 改修全体の完了ではない。arrival tiebreaker の keyed 化、Node 訪問番号の production 利用、通常 merge 用 RNG は未実装である。N=1 BATCH 対 FCFS 回帰と 4方式統合回帰は未実行である。新 BATCH は未実装・未採用である。test 成功だけを受入れ理由にはしない。Cursor の報告を無条件には正本化していない。Cursor は Git 操作を行っていない。

production は `uxsim/uxsim.py` と、新規の `uxsim/common_seed_rng_route_choice.py` である。専用 test は新規の `tests_common_seed_rng_route_choice.py` である。category 選択を別 module にしたのは、serialization と hash から route choice の候補契約を分け、origin と in-trip で共有し、`uxsim.py` へ確率境界を詰め込まず、public API へ出さず、World も Vehicle も変えない pure helper にするためである。専用 test を新規ファイルにしたのは、候補分岐、hard deterministic、specified route、copy、順序、helper 境界、loop 再進入を、keyed uniform test や Link 進入 test へ混ぜないためである。

domain は origin と in-trip で分ける。origin は `origin_route_choice`、in-trip は `in_trip_route_choice` である。両者は共有しない。arrival tiebreaker とも通常 merge とも共有しない。自由文字列の domain API にはしない。固定定数は内部 module に置く。domain 分離の test がある。

origin key は `(veh.name, origin_node.name, origin_route_choice_attempt_count)` である。Vehicle 正式名と origin Node 正式名を使う。object identity、Vehicle ID、Node 整数 ID は使わない。現在の attempt を uniform の前に key へ入れる。確率選択が正常に返ったあと、入口判定より前に attempt を 1 増やす。入口空間または流入容量が足りなくても attempt は戻さない。同じ `generate()` では容量不足の `break` のあと再抽選しない。次 timestep は次の attempt である。選択 Link は進入成功まで専用属性へ保存しない。origin Node 自体に outlink がない場合は `generate()` の外であり、queue に残る。候補 0 件の成功ではない。

in-trip key は `(vehicle.name, current_link.name, link_entry_count, current_link_route_choice_attempt_count)` である。current Link の正式名と、その Link への累積進入回数を使う。Link object、Link 整数 ID、`order_control_visit_id` は使わない。missing と 0 は 1 へ補正しない。int でない値と 1 未満は `ValueError` である。この検査は候補 2 件以上の確率分岐だけである。`route_next_link` へ保存したあとで attempt を 1 増やす。同じ Link 終端に残る次 timestep は次の attempt である。新しい Link への正式進入では、Link 進入 helper が in-trip attempt だけを 0 に戻す。進入回数は route choice では変えない。方式間で待ち timestep 数が違うと、通過時の attempt 番号は異なり得る。揃えるのは同じ attempt 番号の uniform である。待ち時間や使用 attempt 番号の強制一致は契約ではない。N=1 の完全一致は統合回帰で確認する。

候補契約は次である。Node に outlink があり、prefer または avoid のあと 0 件なら `ValueError` である。draw も attempt 増分もなく、既存の `route_next_link` は消さない。Node 自体に outlink がない in-trip dead-end は `route_next_link = None` であり、attempt は増えない。両者は別である。候補 1 件は唯一候補を直接選び、keyed uniform も SHA-256 も attempt 増分もない。候補 2 件以上だけが、現在 attempt を含む key の pure keyed uniform を使い、既存の候補順と preference 比を適用する。合計 0 は等確率である。attempt は選択成功後だけ増える。候補 0 件、1 件、hard deterministic、specified route では増やさない。

共通 helper は `select_route_choice_candidate()` である。候補順を維持し、Link object を copy せず、World も Vehicle も読まず、attempt も mutable RNG も変えない。候補 0 件は `ValueError` である。候補 1 件は weight と uniform を読まずに返す。候補 2 件以上は、float 化、本数一致、負値、NaN、正負の無限大、bool の拒否、exact な Python float の `[0, 1)` を行う。正の合計は `weight / total` の累積で、最初に `u < cumulative_probability` となる候補を選ぶ。丸めで最後まで閾値を超えないときだけ最後の候補である。この remainder の直接 test は追加していない。合計 0 は `int(u * candidate_count)` である。有限 weight の合計が `inf` になる極端値は、通常の route preference の範囲外であり、受入れを妨げる反例にはしない。

mutable RNG は、確率的 route choice で消費しない。`W.rng.choice()`、`W.order_control_rng`、Python `random`、built-in `hash()`、新しい NumPy Generator は使わない。route choice 以外の既存 RNG 用途は変えていない。意図した非互換は、確率的選択の具体 Link と、shared RNG の消費順である。旧 seed の個別 Link との一致は要求しない。維持するのは、候補集合、候補順序、preference 比、合計 0 の等確率、hard deterministic、specified route、dead-end、route progression、候補 1 件の決定論性である。

hard deterministic は最大 preference を維持し、同点は候補順の先頭である。draw も attempt 増分もない。preference 検査は新 helper へ移していない。specified route は、origin が `specified_route[0]`、in-trip が `len(log_t_link) - 1` の既存索引である。progression は変えていない。不一致は既存の `ValueError` である。draw も attempt 増分もなく、進入回数を key に使わない。空 list の既存 `IndexError` は今回の単位外であり、新たに導入した欠陥ではない。

copy は内部 entropy、attempt、Link 進入回数を引き継ぐ。同じ key、候補、重みなら同じ選択である。copy 側の attempt は original へ戻らない。baseline 全 World が通常の `generate()` と `Vehicle.update()` を使うとき、keyed route choice が働き、fork 時点の attempt を引き継ぐ。Candidate 局所前進、Candidate binding transfer、Level 2 は通常 route choice を呼ばない。Candidate の outlink 下流端から新しい route choice は発生させない。新しい helper 接続は追加していない。

候補順序は、prefer も avoid も無いときは outlink 登録順、prefer 後も avoid 後も Link 名昇順である。origin と in-trip で同じ規則である。key に候補集合と順序は入らない。同じ uniform を、その時点の候補分布へ適用する。

専用 test の初期件数は 18 件である。名前は、domain 分離、origin の 0 件・1 件・2 件・合計 0・進入失敗後の attempt 維持・負 preference、in-trip の dead-end・最終 0 件・1 件・2 件・missing または 0、loop、hard deterministic、specified route、World copy、呼出し順、単一路行程である。期待 Link は、明示 key を `keyed_uniform_value()` へ渡し、production helper を使わない test 側の累積規則で求める。uniform の小数は固定していない。

初回は `py_compile` が成功し、専用 test は最初の失敗で停止した。18 件全体はその時点では未確定である。失敗は `test_in_trip_zero_final_candidates_does_not_increment_attempt` である。例外は `AttributeError: 'Vehicle' object has no attribute 'route_next_link'` である。`route_next_link` は `Vehicle.__init__()` の常設属性ではなく、production は 0 件の `ValueError` の前にこの属性を変えない。test が例外前の既存値を置かず、例外後に `None` と比較した fixture 不備である。production 欠陥ではない。prefer／avoid 後 0 件、missing、zero の各例外 test で、同一 World の実在 Link を事前値にし、例外後も同じ object であること、attempt 0、進入回数不変、mutable RNG 不変を確認するよう直した。修正後は `py_compile` 成功、専用 18 件成功、表示は `Common seed/RNG route choice tests passed.` である。空白誤記と見えた `but that link has no` と `The count is` は、Terminal の `grep -F` で実ファイル上は正しく、修正不要だった。表示の詰まりを実ファイルの誤記と扱わない。

既存回帰は、18 件成功のあとである。`python tests/test_verification_route_choice.py` は、エラー、Traceback、標準失敗出力なしで終了した。成功メッセージを出さない形式である。`python tests_common_seed_rng_keyed_uniform.py` の表示は `Common seed/RNG keyed uniform tests passed.` である。`python tests_vehicle_link_entry_state.py` の表示は `Vehicle link-entry state tests passed.` である。

Cursor Grok 4.7、effort high の読取り専用反証は、編集、test、`py_compile`、simulation、Git を行っていない。総合判定は、このまま受入れ可能、である。blocking はない。high はない。origin と in-trip の key と domain、候補分岐、attempt 位置、進入失敗後も attempt を戻さないこと、missing と 0 を補正しないこと、hard deterministic、specified route、mutable RNG 非消費、copy と baseline、Candidate と Level 2 の非接続は、読取りで成立した。方式差で待ち timestep 数が違えば通過時の attempt はずれ得るが、**§14.9** の再選択契約であり、blocking ではない。medium は、登録順と名前順が同じ fixture、RNG 比較だけでは helper 非呼出しを証明できないこと、loop test の手動 counter、helper 境界が 18 件に無いこと、である。low には、taxi 専用 test が無いこと、in-trip 合計 0 が origin 側だけであること、zero count 後の RNG 再比較が無いこと、specified route が複数 Link ではないこと、`Vehicle.__init__()` の comment が前単位のままであること、weight 合計の overflow、性能未測定がある。反証は追加必須回帰なしとした。test 契約上重要な medium と古い comment は、受入れ前に補強した。

補強で production の route choice 処理は変えていない。変更は専用 test と、Vehicle 3 属性の説明 comment だけである。追加は 3 件である。`test_prefer_uses_link_name_order_not_registration_order` は、登録順 `z_link`、`a_link` と名前順 `a_link`、`z_link` を分け、prefer は両方、weight は 1.0 と 1.0 である。両順序の期待 Link が異なることを `Node.generate()` の前に assert し、結果は名前順、attempt は 1、両 RNG は不変である。avoid 後の sort は同じ production 構造の読取りであり、重複 test は追加していない。`test_route_choice_candidate_helper_rejects_invalid_weights_and_uniforms` は、候補 0 件、候補 1 件が weight と uniform を読まないこと、weight 数の過不足、負値、NaN、`inf`、`-inf`、`True`、`False`、uniform の `-0.1`、`1.0`、NaN、`True`、整数 `0` を確認する。`test_route_choice_candidate_helper_handles_boundaries` は、`u=0.0` が先頭、等 weight の `nextafter(0.5, 0.0)` が先頭、`u=0.5` が 2 番目、合計 0 の 3 候補で slot 0、1、2、候補順の維持を確認する。最後の候補 remainder の直接 test は無い。`test_loop_reentry_changes_the_in_trip_uniform` は同名のまま置換した。追加件数ではない。経路は `feeder`、`loop_in`、`hop`、`return_feeder`、再び `loop_in` である。`_transfer_one_vehicle_between_links()` と `route_next_link_choice()` を使う。初回は回数 1 と attempt 0、選択後は attempt 1、`hop` と `return_feeder` の進入で attempt 0、再進入で回数 2 と attempt 0、回数 1 と 2 の uniform は違い、2 回目の選択は回数 2 の key と一致し、`order_control_visit_id` は 0、origin attempt は 0、mutable RNG は不変である。この test 単独で、正式移動、再進入、counter、attempt reset、再選択を確認する。comment は、生涯累積、現在 Link の in-trip 回数、進入前の origin 回数、候補 2 件以上の成功時だけ増加、0 件・1 件・hard deterministic・specified route では増加しない、新 Link 進入で戻すのは current Link attempt だけ、origin attempt は戻さない、と現在実装に合わせた。属性名、初期値、配置は変えていない。

最終専用 test は 21 件である。初期 18 件に追加 3 件を足し、loop は同名置換である。最終確認は、`py_compile` 成功、21 件成功、表示 `Common seed/RNG route choice tests passed.`、`git diff --check` の出力なし、helper と route choice 処理は反証後に未変更、である。

受入れ理由は、key と domain、候補分岐、選択成功後だけの attempt、進入失敗後も戻さないこと、進入回数を補正しないこと、hard deterministic と specified route、mutable RNG 非消費、copy と baseline、Candidate と Level 2 の非接続、fixture 不備と production 欠陥の区別、18 件と既存回帰、blocking と high がないこと、21 件への補強、正式 loop の横断、test 成功だけにしないこと、候補分岐と attempt を追えること、である。受入れ範囲は origin と in-trip の keyed 化、category helper、attempt 増分、候補別分岐、mutable RNG 非消費である。

未実装のまま残るものは、arrival tiebreaker の keyed 化、Node 訪問番号の production 利用、通常 merge 用 sequential RNG と `_transfer_normal_merge()` の乱数変更、Candidate selection RNG、N=1 完全一致、4方式統合回帰、hash 性能、taxi 専用 test、specified route の複数 Link、baseline と Candidate の full simulation、performance benchmark である。最後の候補 remainder の直接 test も無い。新 BATCH は未実装・未採用である。

実装完了までの現在地は次である。完了は、内部 entropy と pure keyed uniform、Vehicle の Link 進入状態、origin・in-trip route choice の keyed 化、の 3 単位である。残りは、arrival tiebreaker の keyed 化と Node 訪問番号の production 利用、通常 merge 用 RNG の分離、N=1 と 4方式統合回帰、最終正本記録と全体受入れ、である。次の実装単位を完了すると、主要 production 接続の残りは通常 merge 用 RNG と統合回帰になる。

次の直接作業は、今回の Markdown 差分を利用者が Terminal で独立確認することである。その後の予定は、必要なら文書修正、production 2 ファイルと専用 test 1 ファイルと Markdown 3 ファイルだけを明示して stage、commit、commit 結果と最新 commit と残存変更の確認、push は別指示、push 後の status と最新 commit と local／remote 一致の確認、その後に arrival tiebreaker の keyed 化と Node 訪問番号の production 利用へ進むことである。利用者への指示は、その時点で次に実行する内容だけを提示する。Git 操作は利用者が Terminal で行う。Cursor には行わせない。

**検索語:** origin route choice keyed化、in-trip route choice keyed化、origin_route_choice、in_trip_route_choice、origin_route_choice_attempt_count、current_link_route_choice_attempt_count、link_entry_count_by_link_name、Vehicle正式名、origin Node正式名、current Link正式名、累積進入回数、explicit key、pure keyed uniform、common seed RNG、candidate 0件、candidate 1件、candidate 2件以上、dead-end、prefer、avoid、Link名順、登録順、route preference、合計0、等確率、hard deterministic、specified route、mutable RNG非消費、W.rng非消費、W.order_control_rng非消費、select_route_choice_candidate、World copy、baseline fork、Candidate非接続、Level 2非接続、初回fixture失敗、route_next_link未作成、AttributeError、sentinel Link、専用test 18件、反証、blockingなし、highなし、候補順序test、helper境界test、正式loop再進入、専用test 21件、Common seed/RNG route choice tests passed、tests/test_verification_route_choice.py、keyed uniform回帰、Vehicle Link進入状態回帰、arrival tiebreaker未実装、Node訪問番号未利用、normal merge RNG未実装、N=1未実行、4方式統合回帰未実行、feature/common-seed-rng-foundation、3a4c3ee、originでどの乱数を使うか、Link終端で毎timestep経路を再選択する、capacity不足でorigin attemptを戻すか、同じLinkでroute choiceを何回試したか、loop再進入で同じ乱数になるか、candidateが1本なら乱数を使うか、candidateが0本ならどうなるか、preference合計0ならどう選ぶか、preferとavoid後の順序、登録順とLink名順、hard deterministicでattemptが増えるか、specified routeでattemptが増えるか、W.rngを経路選択で消費するか、baseline copyで同じ経路選択になるか、Candidateで通常route choiceを行うか、Level 2でroute choiceを行うか、route_next_linkのfixtureが失敗した、test名と実際の対象、route choice実装後の次作業、実装完了までの残り区分

## 32.28 arrival tiebreaker keyed化とNode訪問番号のproduction利用の実装・反証・受入れ（2026-11-23）

執筆日は2026-11-23である。詳細正本は `ORDER_EXCHANGE_SEED_RNG_AND_BATCH_IMPLEMENTATION_BRANCH_STRATEGY.md` **§18** である。本節は **§32.21** の研究契約と **§32.24** の実装前設計を覆さない。**§32.21** から **§32.27** の本文は削除も書換えもしない。

関係:

- **§32.21** は、4方式共通 seed／RNG 改修の研究契約の正本である。
- **§32.24** は、実装前の具体設計確定である。
- **§32.25** は、内部 entropy と pure keyed helper の実装結果である。
- **§32.26** は、Vehicle 状態と Link 進入 helper の実装結果である。
- **§32.27** は、origin・in-trip route choice keyed 化の実装結果である。
- **§32.28** は、arrival tiebreaker keyed 化と Node 訪問番号の production 利用の実装結果である。
- 進捗の対応節は `ORDER_EXCHANGE_PROGRESS_4.md` **§21.9.29** である。**§21.9.28** は前の実装単位の進捗として残す。
- **§14** は実装前設計の正本である。**§15** は内部 entropy と pure keyed helper の正本である。**§16** は Vehicle 状態と Link 進入 helper の正本である。**§17** は route choice keyed 化の正本である。**§18** は本節の詳細正本である。

この単位だけを受入れ可能とした。4方式共通 seed／RNG 改修全体の完了ではない。通常 merge 用 RNG は未実装である。N=1 BATCH 対 FCFS 回帰と 4方式統合回帰は未実行である。新 BATCH は未実装・未採用である。test 成功だけを受入れ理由にはしない。Cursor の報告を無条件には正本化していない。Cursor は Git 操作を行っていない。

production は `uxsim/uxsim.py` と、新規の `uxsim/common_seed_rng_arrival_tiebreaker.py` である。`uxsim/order_control_tvt_mp_candidate_local_vehicle_advance.py` は、production 処理ではなく、古い説明コメント 4 行だけを更新した。専用 test は新規の `tests_common_seed_rng_arrival_tiebreaker.py` の 19 件である。既存の `tests_order_control_current_visit_arrival.py` は 13 件のまま、旧 mutable RNG 期待を keyed 契約へ更新した。

新規 module は、Node 訪問番号の算出と arrival key の構築だけを持つ。World、Vehicle、Visit は変えない。real World、baseline full World、World copy で共有する。public API へ出さない。route choice helper とも generic hash helper とも責務を分ける。専用 test を別ファイルにしたのは、Node 訪問番号、arrival key、初回と再訪、current Visit、legacy 初回台帳、mutable RNG 非消費、World copy、方式非依存、Candidate／Level 2 の接続契約を、keyed uniform、Link 進入、route choice の各 test へ混ぜないためである。

正式 recorder は `Vehicle.record_order_control_node_arrival(node)` である。主な caller は `Vehicle.update()` と、Candidate 局所前進の既存到着登録である。Link 終端で `incoming_vehicles` へ追加し、current Visit があり、arrival 未記録のときに呼ぶ。物理進入だけでは生成しない。Visit 開始 helper は `tiebreaker=None` の Visit を作るだけである。終端前には生成しない。eligible でない Node と `order_control_type="none"` は何もしない。current Visit なし、Node 不一致、arrival time と tiebreaker の片側だけは不整合である。両方記録済みなら、Node 訪問番号の算出前に return する。同じ Visit では再生成しない。

`record_order_control_node_first_arrival(node)` に production caller は確認されなかった。legacy 初回台帳だけを保存し、current Visit へは保存しない。keyed 化済みで mutable RNG は消費しない。今回は削除しない。将来の整理候補であり、受入れは妨げない。

domain は `arrival_tiebreaker` である。定数は `ARRIVAL_TIEBREAKER_DOMAIN` である。`origin_route_choice` とも `in_trip_route_choice` とも通常 merge とも共有しない。自由文字列の domain API にはしない。初回と再訪で同じ domain である。domain 分離の test がある。

Node 訪問番号は `node_visit_number_from_link_entries(vehicle, node)` である。対象 Node を終端とする `node.inlinks` の全 Link を正式名で走査し、`link_entry_count_by_link_name` の累積進入回数を合計する。missing は 0 である。現在 Link だけ、`order_control_visit_id`、arrival log、`log_t_link`、新しい Node counter は使わない。終端が違う Link は合計しない。parallel Link は正式名ごとに別々に足す。個別の 0 は許容する。負値、bool、float、str は `ValueError` である。helper は合計 0 をそのまま返し、1 へ補正しない。recorder が 1 未満を保存前に `ValueError` にする。そのとき uniform も保存もしない。

例は次である。対象 inlink が 1 つだけ 1 なら訪問番号は 1 である。別 inlink が 1 と 1 なら 2 である。同一 inlink が 2 で他が 0 なら 2 である。**§32.21.6** の 2、1、0 は 3 のままである。

arrival key は `(vehicle.name, node.name, node_visit_number)` である。Vehicle 正式名は auto rename 後、Node 名は正式名、訪問番号は production がその場で合計した値である。object identity、Vehicle ID、Node 整数 ID、timestep、arrival time、inlink 名、order-control type、World 名、clearance、batch size、transaction case、signal phase は入れない。同じ Vehicle、同じ Node、同じ訪問番号は同じ event である。再訪は訪問番号が違うので別 event である。別 Vehicle と別 Node も別 event である。baseline fork と real World の同じ物理訪問は同じ key である。rollback 後の同じ未記録 Visit も同じ key である。

初回は訪問番号 1 で、current Visit と legacy の `order_control_node_arrival_times`、`order_control_node_arrival_tiebreakers` へ同じ値を保存する。再訪は訪問番号 2 以上で、current Visit だけを更新し、legacy は上書きしない。両方とも同じ domain、同じ key 形、同じ helper であり、mutable RNG は使わない。同じ Visit では再生成しない。正式 production では、legacy の初回判定と Node 訪問番号は一致する。台帳の手動削除や、caller の無い legacy helper の単独利用ではずれ得る。recorder はその不変条件を重複検査しない。

保存順は、eligible と type、current Visit、Node 一致、部分状態、記録済みなら return、訪問番号、1 未満なら停止、key、pure keyed uniform、arrival time、current Visit、初回なら legacy、collector へ保存済み値、である。invalid count、訪問番号 0、keyed uniform の例外、Visit 不整合は保存前である。collector 例外だけは保存後である。そのあと再呼出しすると、Visit が記録済みのため return し、collector 記録だけが欠け得る。これは既存順序であり、今回の新しい欠陥ではない。Candidate 局所前進には snapshot 復元がある。

arrival 生成は `W.rng.random()`、`W.order_control_rng.random()`、Python `random`、built-in `hash()`、新しい NumPy Generator を使わない。使うのは保存済み内部 entropy、domain `arrival_tiebreaker`、明示 key、`keyed_uniform_value()` である。通常 merge の `W.rng`、route choice、Vehicle 色、Candidate selection RNG は変えていない。意図した非互換は、tiebreaker の具体 float、mutable RNG の後続 state、同着順位、そこから波及する交通結果である。旧 trial との tiebreaker 一致は要求しない。維持するのは、arrival 条件、arrival timestep、Visit identity、`[0, 1)`、時刻優先、tiebreaker を使う順位、保存先、batch assignment、confirmed rank、passage、trip end、order-control type である。

legacy 台帳は Node 名を key にした初回だけの互換台帳であり、current Visit の正本ではない。current Visit の arrival time と arrival tiebreaker が各訪問の正本である。到着前は両方 `None` である。FCFS rank と BATCH trigger rank は current Visit を読む。`Vehicle.__init__()` の説明は、初回 `W.rng`、再訪 `W.order_control_rng` から、現在の keyed 契約へ更新した。属性の初期値は変えていない。

baseline full World は、copy で内部 entropy、Link 進入回数、current Visit を引き継ぐ。same event なら same tiebreaker である。baseline 開始 timestep は key に入らない。fork 後に物理訪問回数が違えば別 key である。collector は保存済み値を受け取り、別の乱数は引かない。original と copy の台帳は独立である。到着済み Visit は再生成しない。

Candidate 局所前進 `advance_tvt_mp_candidate_local_vehicles_and_register_new_arrivals` は、対象 Node へ新たに到達した Vehicle について、既存の `vehicle.record_order_control_node_arrival(target_node)` を呼ぶ。copy 済みの進入回数を使い、局所前進では回数を増やさない。同じ Visit は再生成しない。binding transfer 後の outlink 退出は、新しい Node arrival として記録しない。Candidate binding は recorder を呼ばない。局所の arrival 値は real World へ戻さない。失敗時は snapshot を復元する。

Level 2 は正式な将来交通 World ではない。arrival recorder を呼ばない。Visit 開始 helper の内部にも生成を入れない。Node 訪問番号用の正式進入状態を新設しない。keyed 化を接続しない。この非接続を将来の全 World 型 BATCH へ一般化しない。

専用 19 件は **§18.13** の名前と保証と同じである。期待値は test 側の明示 key と `"arrival_tiebreaker"` から作り、固定小数は書かない。再訪 test は Visit ID を 9、Node 訪問番号を 2 にずらす。Candidate／Level 2 の接続確認の一部は source-level である。full 実動作 fixture と baseline collector の実動作は、この 19 件に含まない。

既存 13 件のうち、更新したのは次の 3 件である。`test_first_visit_records_matching_values` は、旧 `W_ref.rng.random()` をやめ、`(veh.name, "merge", 1)` と domain `arrival_tiebreaker` と保存済み entropy から期待値を作る。current Visit と legacy の一致と、両 mutable RNG の非消費を見る。`test_first_visit_tiebreaker_uses_existing_rng_stream` は、`test_first_visit_tiebreaker_uses_keyed_uniform_without_consuming_rng_streams` へ改名した。訪問番号 1、明示 key、keyed uniform、両 RNG 非消費である。`test_revisit_updates_current_visit_only` は、旧 `W_ref.order_control_rng.random()` をやめ、`link1` が 1、`link2` が 1、訪問番号 2、明示 key `(veh.name, "merge", 2)`、current Visit だけ更新、legacy 初回値の維持、両 RNG 非消費である。削除は無い。`TESTS` は 13 件すべてを呼ぶ。旧 mutable RNG 期待は残していない。

専用 19 件は初回から成功し、表示は `Common seed/RNG arrival tiebreaker tests passed.` である。既存 13 件の初回再実行は `test_revisit_tiebreaker_reproducible_for_same_seed` で停止した。観測された差は actual 約 0.350942、desired 約 0.241633 である。この小数は失敗の記録であり、固定期待値ではない。World 1 の Vehicle 名が `veh_repro_1`、World 2 が `veh_repro_2` だった。key に Vehicle 正式名が入るので、異なる名前なら異なる値になるのが正しい。production 欠陥ではない。同じ event の再現性を見る fixture が、同じ event key を作っていなかった。修正は、別 World の両 Vehicle 名を同じ `veh_repro` にしたことだけである。World 名と World object は別、random seed は同じ、Node 名と訪問番号も同じである。test 名、network、production は変えていない。Terminal では 2 台とも `veh_repro` であり、古い 2 名は残っていなかった。`git diff --check` の出力は無かった。修正後の表示は `Order-control current visit arrival tests passed.` である。異なる Vehicle 名で値が違う契約は、専用 test が確認する。

交差回帰は、上記 19 件と 13 件に加え、keyed uniform が `Common seed/RNG keyed uniform tests passed.`、Link 進入状態が `Vehicle link-entry state tests passed.`、route choice が `Common seed/RNG route choice tests passed.` である。`py_compile` は成功した。これらは利用者の Terminal 確認である。

Cursor Grok 4.7、effort high の読取り専用反証は、編集、test、`py_compile`、simulation、Git を行っていない。総合判定は、このまま受入れ可能、である。blocking は無い。high は無い。Node 訪問番号、domain と key、初回と再訪、再生成防止、保存順序、mutable RNG 非消費、baseline copy、Candidate 既存接続、Level 2 非接続、専用 19 件、更新済み 13 件は成立した。low は、古い「one candidate RNG」コメント、caller の無い legacy helper、collector 例外後に保存済み Visit だけが残る既存順序、legacy の有無と Node 訪問番号が別管理であること、である。受入れ前の production 修正と追加 test は不要とし、Terminal 追加回帰も必須無しとした。

その後、古いコメントだけを直した。対象は Candidate 局所前進の `_snapshot_local_advance_for_rollback()` 直前 4 行である。旧文の one candidate RNG を、current Visit、初回 legacy、one keyed arrival value、失敗時の snapshot 復元へ更新した。Candidate 固有 mutable RNG も `W.rng` も `W.order_control_rng` も、この生成では消費しない。これは説明の修正であり、動作変更ではない。snapshot 位置、rollback、recorder の呼出し位置は変えていない。Terminal では変更がコメント 4 行だけであり、`one candidate RNG` は消え、`git diff --check` の出力は無かった。コメントだけなので追加 test は不要である。

受入れ範囲は、Node 訪問番号 helper、arrival key helper、初回と再訪の keyed tiebreaker、current Visit 保存、legacy 初回台帳、mutable RNG 非消費、Candidate 既存 arrival 記録への適用、である。理由は、全 inlink 合計、0 を補正しないこと、invalid count の拒否、独立 domain、正式名と訪問番号の key、成立前は未生成、同じ Visit は再生成しない、台帳の役割、RNG 非消費、baseline の same event、Candidate 接続の維持、Level 2 非接続、19 件、fixture 修正後の 13 件、交差回帰、blocking と high が無いこと、コメント修正、test 成功だけにしないこと、である。

未実装のまま残るものは、通常 merge 用 RNG の分離、`_transfer_normal_merge()` の乱数変更、Candidate selection RNG、N=1 完全一致、4方式統合回帰、最終正本と全体受入れ、arrival hash の性能、Candidate と Level 2 の full 実動作回帰、今回単位での baseline collector 追加実行、legacy helper の削除検討、collector 例外後の再通知、である。新 BATCH は未実装・未採用である。

実装完了までの現在地は次である。完了は、内部 entropy と pure keyed uniform、Vehicle の Link 進入状態、origin・in-trip route choice、arrival tiebreaker と Node 訪問番号、の 4 単位である。残りは、通常 merge 用 RNG の分離、N=1 と 4方式統合回帰、最終正本記録と全体受入れ、である。主要 production 接続で残るのは、通常 merge 用 RNG だけである。

次の直接作業は、今回の Markdown 差分を利用者が Terminal で全文独立確認することである。その後の予定は、必要なら文書修正、production 3 ファイルと test 2 ファイルと Markdown 3 ファイルだけを明示して stage、commit、commit 結果と最新 commit と残存変更の確認、push は別指示、push 後の status と最新 commit と local／remote 一致の確認、その後に通常 merge 用 RNG の分離へ進むことである。production 3 ファイルは `uxsim/uxsim.py`、`uxsim/common_seed_rng_arrival_tiebreaker.py`、`uxsim/order_control_tvt_mp_candidate_local_vehicle_advance.py` である。test 2 ファイルは `tests_common_seed_rng_arrival_tiebreaker.py` と `tests_order_control_current_visit_arrival.py` である。利用者への指示は、その時点で次に実行する内容だけを提示する。Git 操作は利用者が Terminal で行う。Cursor には行わせない。

**検索語:** arrival tiebreaker keyed化、arrival_tiebreaker、ARRIVAL_TIEBREAKER_DOMAIN、Node訪問番号、node_visit_number_from_link_entries、arrival_tiebreaker_key_parts、Vehicle正式名、Node正式名、全inlink合計、累積進入回数、同一inlink再進入、別inlink再訪、parallel Link、missing 0、合計0、0を1へ補正しない、invalid count、bool拒否、float拒否、str拒否、pure keyed uniform、common seed RNG、current Visit、legacy first-arrival、初回台帳、再訪非上書き、同じVisit再生成なし、arrival成立前未生成、W.rng非消費、W.order_control_rng非消費、初回と再訪、明示key、World copy、baseline fork、baseline collector、Candidate局所前進、Candidate binding非接続、Level 2非接続、専用test 19件、既存test 13件、fixture不備、veh_repro_1、veh_repro_2、veh_repro、異なるVehicle名、same event key、blockingなし、highなし、one candidate RNG、keyed arrival value、Candidateコメント修正、Common seed/RNG arrival tiebreaker tests passed、Order-control current visit arrival tests passed、keyed uniform回帰、Vehicle Link進入状態回帰、route choice回帰、normal merge RNG未実装、N=1未実行、4方式統合回帰未実行、feature/common-seed-rng-foundation、58521aa、到着順の乱数、同着順位をどう決めるか、同じNodeへの何回目の訪問か、Node訪問回数の数え方、同じinlinkへ再進入した場合、別inlinkから同じNodeへ戻る場合、到着時にW.rngを消費するか、初回到着と再訪で別の乱数か、current Visitと初回台帳の違い、同じVisitでtiebreakerを作り直すか、Candidateでarrival tiebreakerを作るか、Level 2でarrival tiebreakerを作るか、baseline copyで同じtiebreakerになるか、Vehicle名が違うと別の値になるか、same seedなのに結果が違った、fixtureのVehicle名が違った、candidate RNGという古いコメント、arrival実装後の次作業、実装完了までの残り区分

## 32.29 通常merge用RNG分離の実装・反証・受入れ（2026-11-23）

執筆日は2026-11-23である。詳細正本は `ORDER_EXCHANGE_SEED_RNG_AND_BATCH_IMPLEMENTATION_BRANCH_STRATEGY.md` **§19** である。本節は **§32.21** の研究契約と **§32.24** の実装前設計を覆さない。**§32.21** から **§32.28** の本文は削除も書換えもしない。

関係:

- **§32.21** は、4方式共通 seed／RNG 改修の研究契約の正本である。
- **§32.24** は、実装前の具体設計確定である。
- **§32.25** は、内部 entropy と pure keyed helper の実装結果である。
- **§32.26** は、Vehicle 状態と Link 進入 helper の実装結果である。
- **§32.27** は、origin・in-trip route choice keyed 化の実装結果である。
- **§32.28** は、arrival tiebreaker keyed 化と Node 訪問番号の production 利用の実装結果である。
- **§32.29** は、通常 merge 用 RNG 分離の実装結果である。
- 進捗の対応節は `ORDER_EXCHANGE_PROGRESS_4.md` **§21.9.30** である。**§21.9.29** は前の実装単位の進捗として残す。
- **§14** は実装前設計の正本である。**§15** は内部 entropy と pure keyed helper の正本である。**§16** は Vehicle 状態と Link 物理進入追跡の正本である。**§17** は route choice keyed 化の正本である。**§18** は arrival tiebreaker と Node 訪問番号の正本である。**§19** は本節の詳細正本である。

今回の単位により、4方式共通 seed／RNG 改修の主要 production 接続は揃った。ただし、改修全体の受入れ完了ではない。N=1 BATCH 対 FCFS 回帰と 4方式統合回帰は未実行である。最終正本記録と全体受入れも未完了である。新 BATCH は未実装・未採用である。test 成功だけを受入れ理由にはしない。Cursor の報告を無条件には正本化していない。Cursor は Git 操作を行っていない。

production は `uxsim/uxsim.py` だけである。新規 module は作っていない。Generator 本体を World 属性として明示し、初期化は数行だけにし、状態を別 module へ隠さず、`World.copy()` の pickle で現在 state を継承するためである。専用 test は新規 `tests_common_seed_rng_normal_merge.py` の 18 件である。route choice、arrival、Link 進入、keyed uniform、current-visit arrival の既存 test は変更していない。

World 属性は `normal_merge_rng` である。型は NumPy `Generator` である。World 初期化時に 1 回だけ作る。基礎は保存済み `_common_seed_rng_internal_entropy` である。局所変数 `ordinary_merge_seed_sequence` は `np.random.SeedSequence(..., spawn_key=(1,))` であり、そこから `np.random.default_rng(...)` する。これは逐次 RNG であり、pure keyed uniform ではない。merge event key は作らない。timestep や Node 名では再 seed しない。merge ごとに Generator を作り直さない。

使わないものは、用途ごとの `SeedSequence(None)`、Python 組込み `hash()`、World 名、object identity、`W.rng` の現在 state、route choice の domain、arrival の domain である。`W.order_control_rng` の既存 `spawn(1)[0]` は変更していない。`W.rng` は spawn key なし、`W.order_control_rng` は既存 child 0、`normal_merge_rng` は `spawn_key=(1,)` である。現行 3 本は別 object であり、別の初期系列である。同じ明示 seed なら World 名が違っても normal merge の初期 state は同じである。異なる seed なら代表系列が異なる。**§14** は別 stream を要求したが、`spawn_key=(1,)` という番号自体は事前固定していなかった。現在の stream とは衝突しない。将来、同じ entropy と同じ spawn key を別用途で再利用してはならない。これは low であり、今回の受入れを妨げない。用語では局所変数が `ordinary_merge_seed_sequence`、属性が `normal_merge_rng` である。使用箇所は属性名で追跡できる。今回は変えていない。

初期化は entropy 保存の直後、`World.__init__` の 1 回だけである。`finalize_scenario()` でも `exec_simulation()` でも作り直さない。`World.copy()` の復元では `__init__` を再実行しない。公開 `random_seed` を後から書き換えても再 seed しない。baseline 開始 timestep は seed に入らない。

`_transfer_normal_merge()` の変更は乱数源だけである。変更前の `W.rng.shuffle(outlinks)` と `W.rng.choice(...)` が、`W.normal_merge_rng.shuffle(outlinks)` と `W.normal_merge_rng.choice(...)` になった。候補形成、outlink の重複除去、lane 数に応じた複製、shuffle の位置、downstream space、inflow capacity、Node flow、inlink 先頭、`route_next_link`、signal、inlink outflow、merge priority、合計 0 の均等重み、choice の位置、clearance、transfer、cleanup、return、continue、同一 timestep 内の反復は維持している。

非 hard deterministic の消費条件も維持している。outlink が 0 件でも 1 件でも 2 件以上でも、lane 複製のあと shuffle を 1 回呼ぶ。space、capacity、Node flow が不足なら、その outlink では choice しない。signal などで通過可能車両が 0 件なら choice しない。1 件でも choice する。2 件以上でも、その回の choice は 1 回である。priority 合計 0 は均等重みである。clearance は choice のあとである。未充足でも choice は消費済みであり、failure 時に state は巻き戻さない。複数 outlink や lane では、条件を満たす各回に choice する。消費回数は整理も削減もしていない。

hard deterministic では shuffle も choice も無い。`normal_merge_rng`、`W.rng`、`W.order_control_rng` は不変である。最大 merge priority を選ぶ。同点は既存の先に出た最大である。交通処理は維持している。

`World.copy()` は World 全体の pickle であり、normal merge RNG の現在 state を別 Generator object として引き継ぐ。copy 直後の次 draw は同じである。一方だけ進めても他方は進まない。copy 前に消費済みでも、その現在地から継承する。実 merge 後の copy も同じ state である。baseline fork は同じ copy 機構である。開始時に初期 seed へ戻さない。baseline 内の消費は real World へ戻らない。baseline 専用 merge RNG は新設しない。same state かつ same merge 順なら same result である。merge event の順が違えば逐次 state が分かれる。これは設計どおりであり、event key による呼出し順独立性ではない。baseline full simulation の交通結果は今回実行していない。機構は copy test と同じであり、実行結果は統合回帰時に確認する。

`Node.transfer()` では、FCFS は `transfer_fcfs_clearance()` で return し、BATCH は `transfer_batch()` で return し、time_value は TVT-MP 処理後に return する。それ以外が通常 merge である。`order_control_type="none"` の eligible Node も通常 merge である。signalized UXsim も通常 merge であり、信号の有無で乱数正本を分けない。FCFS、BATCH、確定順位 TVT は `normal_merge_rng` を使わない。

generic baseline fork は隠さない。collector があり `apply_copied_tvt_confirmed_ranks is False` のときだけ、TVT 側が `_transfer_normal_merge()` を引数なしで呼ぶ。**§14.12** どおり `normal_merge_rng` を使う。production の TVT baseline は `True` で確定順位側である。専用 test の time_value fixture はこの generic fork を通っていない。test 名は確認範囲より少し広い。これは low であり、機能上の穴ではない。

`allowed_vehicles` と clearance 付きの production caller は、今回確認した範囲には無い。使われた場合も同じ normal merge RNG であり、clearance は choice のあとである。helper 名と RNG 名を変える必要はない。N=1 の FCFS と BATCH はこの helper に入らない。

Candidate 局所前進と Candidate binding は通常 merge を呼ばない。局所 World には copy された `normal_merge_rng` があるが未使用であり、real World へ戻さない。Candidate selection RNG とは混同しない。Level 2 は別 World なので属性自体はある。hard deterministic であり、自前の reference transfer を使い、`Node.transfer()` と `_transfer_normal_merge()` は呼ばない。normal merge RNG は未使用である。Level 2 固有 seed は変えていない。この非接続を将来の全 World 型 BATCH へ一般化しない。

mutable RNG の境界は次である。`W.rng` は通常 merge に使わない。route search noise や Vehicle 色など、対象外の既存用途は残る。`W.order_control_rng` は通常 merge に使わず、作り方も変えていない。`W.normal_merge_rng` は通常 merge の shuffle と choice だけで、逐次であり keyed ではない。pure keyed uniform は route choice と arrival tiebreaker のままで、通常 merge には使わない。

専用 18 件の名前と保証は **§19.15** と同じである。期待 RNG は production helper で作らない。test 側が整数 seed と `spawn_key=(1,)` を明示する。固定 float は書かない。state と実 draw、実 `Node.transfer()` または `_transfer_normal_merge()`、移動した Vehicle、3 stream の区別、copy の object 非共有、逐次の順序依存、hard deterministic の実関数を確認する。18 件すべてを `TESTS` から実行する。low として、time_value test は generic fork を通らない。BATCH の専用実動作 test、2 車線で choice が 2 回の fixture、downstream space 専用 fixture、clearance 未充足の専用 fixture、hard deterministic 同点の専用 test は無い。一部 test は 3 stream 全部をその 1 件では見ないが、他 test で横断確認している。受入れ前の追加 test は不要である。

交差回帰は利用者の Terminal 確認である。`python -m py_compile uxsim/uxsim.py tests_common_seed_rng_normal_merge.py` は成功した。`python tests_common_seed_rng_normal_merge.py` は `Common seed/RNG normal merge tests passed.` である。keyed uniform は `Common seed/RNG keyed uniform tests passed.`、Link 進入状態は `Vehicle link-entry state tests passed.`、route choice は `Common seed/RNG route choice tests passed.`、arrival tiebreaker は `Common seed/RNG arrival tiebreaker tests passed.`、current-visit arrival は `Order-control current visit arrival tests passed.` である。`git diff --check` の出力は無かった。

Cursor Grok 4.7、effort high の読取り専用反証は、編集、test、`py_compile`、simulation、Git を行っていない。総合判定は、このまま受入れ可能、である。blocking は無い。high は無い。受入れ前の修正も追加回帰も無い。成立したのは、seed 派生、stream 分離、初期化位置、shuffle と choice だけの置換、消費条件の維持、hard deterministic、copy と baseline、方式別分岐、Candidate と Level 2 の非接続、mutable RNG 境界、専用 18 件の独立性、である。low は、time_value test 名の広さ、BATCH 実動作 test の欠如、2 車線と downstream space と clearance 未充足の専用 fixture の欠如、`spawn_key=(1,)` が事前固定でなかったこと、`ordinary_merge_seed_sequence` と `normal_merge_rng` の用語差、docstring が choice を候補 1 件以上のときだけと簡略化していること、である。これらは受入れを止めない。

意図した非互換は、通常 merge の shuffle 順、選ばれる具体 Vehicle または inlink、その後の `W.rng`、そこから波及する交通結果である。維持するのは、候補形成、shuffle 位置、merge priority、choice 確率、signal、inlink 先頭、`route_next_link`、capacity、downstream space、clearance、transfer、hard deterministic、trip end、order-control type である。旧 trial との具体的な通常 merge 結果の一致は要求しない。

今回の単位だけを受入れ可能とした。受入れ範囲は、`normal_merge_rng`、seed 派生、World copy、通常 merge の shuffle と choice、stream 分離、hard deterministic の非消費、である。理由は、別 stream、保存済み entropy からの確定的派生、逐次 RNG、shuffle と choice だけへの接続、交通処理順の維持、既存消費条件の維持、hard deterministic の維持、copy と baseline の現在 state 継承、FCFS、BATCH、Candidate、Level 2 への誤接続が無いこと、route choice と arrival からの分離、専用 18 件、交差回帰、blocking と high が無いこと、test 成功だけにしないこと、である。

主要 production 接続として完了したものは、内部 entropy と pure keyed uniform、Vehicle Link 進入状態、origin・in-trip route choice、arrival tiebreaker と Node 訪問番号、通常 merge 用 RNG 分離、の 5 単位である。予定した主要 production 接続は揃った。未完了は、N=1 BATCH 対 FCFS、4方式統合回帰、最終正本記録、全体受入れ、である。実装接続の完了と、研究上の全体受入れの完了は混同しない。

未実装または未実行のまま残るものは、N=1 の完全一致、4方式統合回帰、signalized UXsim を含む交通結果確認、baseline fork の実 merge 交通結果、Candidate selection RNG、新 BATCH、最終正本記録、全体受入れ、性能測定、である。

実装完了までの現在地は次である。完了は、内部 entropy と pure keyed uniform、Link 進入状態、route choice、arrival tiebreaker、normal merge RNG、の 5 単位である。残りは、N=1 BATCH 対 FCFS と 4方式統合回帰、最終正本記録と全体受入れ、である。

次の直接作業は、今回の Markdown 差分を利用者が Terminal で全文独立確認することである。その後の予定は、必要なら文書修正、`uxsim/uxsim.py` と `tests_common_seed_rng_normal_merge.py` と Markdown 3 ファイルだけを明示して stage、commit、commit 結果と最新 commit と残存変更の確認、push は別指示、push 後の status と最新 commit と local／remote 一致の確認、その後に N=1 BATCH 対 FCFS と 4方式統合回帰の具体的な実行計画へ進むことである。利用者への指示は、その時点で次に実行する内容だけを提示する。Git 操作は利用者が Terminal で行う。Cursor には行わせない。

**検索語:** normal merge RNG、normal_merge_rng、通常merge用RNG、通常合流乱数、逐次RNG、sequential RNG、spawn_key=(1,)、ordinary_merge_seed_sequence、保存済みentropy、stream分離、W.rng分離、W.order_control_rng分離、shuffle、choice、merge priority、合計0、均等重み、候補0件、候補1件、複数候補、hard deterministic、World copy、baseline fork、generic baseline fork、apply_copied_tvt_confirmed_ranks、allowed_vehicles、order-control clearance、clearance未充足、Candidate非接続、Level 2非接続、専用test 18件、Common seed/RNG normal merge tests passed、keyed uniform回帰、Vehicle Link進入状態回帰、route choice回帰、arrival tiebreaker回帰、current-visit arrival回帰、blockingなし、highなし、主要production接続完了、N=1未実行、4方式統合回帰未実行、feature/common-seed-rng-foundation、a730e08、通常合流はどの乱数を使うか、合流乱数を分離した理由、W.rngを通常mergeで使うか、shuffleは何の乱数か、choiceは何の乱数か、候補1台でも乱数を使うか、候補0台でもshuffleするか、hard deterministicで乱数を使うか、merge priorityが0ならどうするか、signalで通れないとき乱数を使うか、capacity不足でchoiceするか、clearance未充足でも乱数を使うか、World copyで合流乱数はどうなるか、baselineで合流乱数を引き継ぐか、Candidateで通常mergeを使うか、Level 2で通常mergeを使うか、FCFSとBATCHでnormal merge RNGを使うか、time_valueのgeneric fork、merge eventの順序依存、共通seed実装の残り、主要production接続が揃ったか、統合回帰前の状態

## 32.30 共通seed／RNG改修後N=1統合回帰の実測完了と4方式横断確認工程の訂正（2026-11-23）

執筆日は2026-11-23である。詳細正本は `ORDER_EXCHANGE_SEED_RNG_AND_BATCH_IMPLEMENTATION_BRANCH_STRATEGY.md` **§20** である。**§32.21** から **§32.29** の本文は削除も書換えもしない。研究契約 **§32.21** 自体は維持する。本節は、実装記録に混入した「4方式統合回帰」という未確定工程表現を訂正し、N=1 の実測完了を記録する。

**§32.29** および **§21.9.30** に残る「4方式統合回帰は未実行」「その後 4方式統合回帰へ」という文言は当時の計画表記である。最新の工程判断は **§20**、本 **§32.30**、**§21.9.31** を優先する。

利用者は「4方式統合回帰」を独立した正式工程として提案も承認もしていない。Copilot が **§15** の実装結果を文書化した際、具体設計なしで未実装事項へ追加した。Copilot が **§16** 以降の文書化でも、その記述を既定の残作業として自己参照的に転記した。反復によって、当初未確定だった表現が正式工程であるかのように格上げされた。この追加と格上げは不適切だった。利用者が知らない間に確定した工程ではない。最新の工程判断は **§20**、本 **§32.30**、**§21.9.31** を優先する。

「4方式統合回帰」は、**§32.21** にも **§14** にも、比較項目と合否基準まで含む独立工程として定義されていなかった。最初の明示的出現は実装結果正本 **§15** の未実装事項であり、**§16** 以降は Copilot による上記の自己参照的転記である。tracked file に、共通 seed 改修後の 4 方式一括回帰用の正式 script は確認されなかった。「4方式向け共通 seed／RNG 基盤」と「4方式一括回帰試験」は同義ではない。利用者承認済みの必須工程ではない。N=1 と同列の確定試験ではない。自動的に次工程へ進めない。将来 4 方式横断確認が必要なら、目的・network・台数・seed・比較項目・合否基準・出力方針を先に設計し、利用者判断を得る。

維持する研究契約は **§32.21** のままである。route choice と arrival tiebreaker の keyed 共通化、signalized UXsim の通常 merge 専用逐次 RNG、Candidate と Level 2 の境界、方式差による交通結果非一致、を否定しない。

N=1 の正式診断は tracked の `diagnostics/order_control/grid_n1_level_2_vs_fcfs_check.py` である。**§14.18** に対応する。6×6 grid、内部 Node 36、外部 OD 24、dynamic free routing、signal なし、internal Link 400、OD 300、free-flow speed 20、clearance 1 timestep、random seed 0、demand seed 42、BATCH `batch_size=1`、`order_control_batch_t_trigger_level=2`、virtual horizon 30、同一 Vehicle plan、N=1 shortcut なし、Level 2 実呼出し、である。集計 11 項目、Vehicle 別 7 項目、Vehicle 名集合、completion order を tolerance なしで比較し、`comparison_class != "exact_match"` なら script が `AssertionError` で終了する。

利用者 Terminal の実測（本記録時点）:

- 200 台: `comparison_class: exact_match`、mismatch 0、200／200 完走、Level 2 call 1497、resolved 1497、unresolved 0、fallback 0。代表 total travel time 32029.0 秒、average travel time 160.1 秒、average delay 0.4 秒、total distance 638800.0 m、last completed 684.0 秒。補助コマンドの `test: unknown condition: -eq` は zsh の `PIPESTATUS` 扱いであり、diagnostic 本体の失敗ではない。
- 1,000 台: exit status 0、exact_match、mismatch 0、全車完走。ログ `/tmp/n1_batch_vs_fcfs_1000_after_common_seed_836b99f.log`。
- 5,000 台: exit status 0、exact_match、mismatch 0、全車完走。Level 2 call 46266、resolved 46229、unresolved 37、fallback 37。ログ `/tmp/n1_batch_vs_fcfs_5000_after_common_seed_836b99f.log`。unresolved と fallback を含めて FCFS と N=1 BATCH が一致した。

10,000 台は今回未実行である。他 network・他 seed 一般化、性能優位、4 方式交通一致は示していない。

seed 改修前 5,000 台は call 46428、resolved 46390、unresolved 38、fallback 38 で exact_match だった。今回は 46266／46229／37／37 で exact_match である。counter 数値の旧新一致は要求しない。新共通 seed 環境で `FCFS = N=1 BATCH` が要求であり、fallback 38→37 は欠陥と断定しない。

共通 seed／RNG 改修後の N=1 BATCH 対 FCFS 統合回帰は、200・1,000・5,000 台で完了とする。

最新現在地: 完了は内部 entropy、Link 進入、route choice、arrival、normal merge RNG、および N=1（200・1,000・5,000、exact_match）。未確定は「4方式統合回帰」名称の一括試験とその設計要素全体。未完了は最終正本整理、全体受入れ、10,000 台 N=1 の要否、他条件 N=1 の要否、Candidate selection RNG（範囲外）、新 BATCH（未採用）、性能（合否外）。

次の直接作業: 本 Markdown 差分の利用者による全文独立確認。その後 Markdown 3 ファイルのみ stage・commit（production・test・diagnostic は含めない）。利用者判断なしに「4方式統合回帰」へ進まない。判断候補は全体受入れ可否、10,000 台 N=1、別条件 N=1、方式横断確認の新設計のみ列挙する。

**検索語:** 4方式統合回帰、工程訂正、具体設計なし、合否基準未確定、正式scriptなし、利用者未承認、§15初出、後続節転記、N=1 BATCH対FCFS、exact_match、200台、1000台、5000台、10000台未実行、aggregate mismatch 0、Vehicle-level mismatch 0、全車完走、completion order、Level 2 call count 1497、Level 2 call count 46266、resolved 46229、unresolved 37、fallback 37、seed改修前fallback 38、新共通seed環境、旧seed結果非互換、grid_n1_level_2_vs_fcfs_check.py、batch_size=1、Level 2、virtual horizon 30、clearance 1、random seed 0、demand seed 42、6x6 grid、strict comparison、toleranceなし、N=1 shortcutなし、feature/common-seed-rng-foundation、836b99f、共通seed改修の全体受入れ、4方式横断確認の事前設計、Copilotによる工程追加、Copilotによる自己参照転記、利用者未提案、利用者未承認、具体設計なしの工程追加、正式工程への不適切な格上げ、責任主体、工程追加の再発防止

## 32.31 共通seed／RNG改修に対する利用者Terminal原典とCopilot独立監査（2026-11-24）

執筆日は2026-11-24である。詳細正本は `ORDER_EXCHANGE_SEED_RNG_AND_BATCH_IMPLEMENTATION_BRANCH_STRATEGY.md` **§21** である。進捗は `ORDER_EXCHANGE_PROGRESS_4.md` **§21.9.32** である。**§32.21** から **§32.30** の本文は削除も書換えもしない。研究契約 **§32.21** 自体は維持する。N=1 の実測 **§32.30** は本節で置き換えない。

本節は、Grok による既存反証だけで共通 seed／RNG 改修を受け入れず、利用者 Terminal の原典出力を使って Copilot が独立監査した結果の設計上の位置づけである。Grok の完了報告は、今回の独立監査の根拠として扱わない。

### 32.31.1 production原典

分岐元 `fde6865` から監査開始時 HEAD `87d10fd` までの実差分を Terminal で確認した。production 変更は 6 ファイル、合計 910 行追加・53 行削除だった。対象は `uxsim/common_seed_rng_arrival_tiebreaker.py`、`uxsim/common_seed_rng_keyed_uniform.py`、`uxsim/common_seed_rng_route_choice.py`、`uxsim/order_control_tvt_mp_candidate_binding_transfer.py`、`uxsim/order_control_tvt_mp_candidate_local_vehicle_advance.py`、`uxsim/uxsim.py` である。

確認範囲は、既存 `W.rng` と `W.order_control_rng` の生成契約、既存 `SeedSequence` の entropy 保存、SHA-256 の pure keyed uniform、domain と key 部分の明示的直列化、origin route choice、in-trip route choice、Vehicle 別 Link 物理進入回数、origin attempt、current-Link 内 in-trip attempt、arrival tiebreaker、Node 訪問番号、normal merge 専用逐次 Generator、BATCH・FCFS・通常 transfer・Candidate binding の Link 進入接続、World copy、generic baseline fork、TVT rank 適用 baseline fork、Candidate local World、Level 2 mimic との境界、である。

判断は次である。route choice と arrival tiebreaker に、旧 `W.rng` または `W.order_control_rng` の消費が残っている形跡は確認されなかった。normal merge の shuffle と choice は `W.normal_merge_rng` へ分離されていた。Link 物理進入記録は、origin、BATCH、FCFS no-clearance、FCFS clearance、共通 transfer、Candidate binding へ接続されていた。Level 2 mimic は局所時刻推定用の参照計算であり、新しい実 World の Link 進入 identity を作らない既存境界として非接続を維持していた。Candidate local advance も新しい物理 Link 進入を起こさないため、Link 進入記録へ接続しない。World copy は pickle copy により、内部 entropy、Vehicle 状態、normal merge Generator 状態を複製する。この原典確認の範囲では、production に重大または high 相当の欠陥は見つからなかった。原典確認で見つからなかったことと、すべての将来条件で正しいことが証明されたこととは、同一視しない。

### 32.31.2 test独立性と再実行

専用 test の構造も Terminal で確認した。keyed uniform test には固定直列化 byte 列、SHA-256 digest、53-bit 整数の固定 vector がある。route choice の候補選択期待値は test 側の独立実装であり、production の selection helper を期待値生成に使っていない。arrival の Node 訪問番号は test 側で Node の inlink を独立集計している。normal merge の期待 Generator は test 側で `SeedSequence` と `spawn_key=(1,)` から独立生成している。production の正式経路を実際に通す test がある。source 文字列検査だけで全体を合格させる構成ではない。確認されたのは、独立性を高める構造である。test と production が同じ誤りを共有する可能性を完全に排除したとは書かない。

利用者 Terminal で専用 6 系統を再実行し、終了値 0 だった。表示は `Common seed/RNG keyed uniform tests passed.`、`Vehicle link-entry state tests passed.`、`Common seed/RNG route choice tests passed.`、`Common seed/RNG arrival tiebreaker tests passed.`、`Order-control current visit arrival tests passed.`、`Common seed/RNG normal merge tests passed.` である。直接関係する既存回帰 9 系統も `set -e` 付きで終了値 0 だった。対象は `tests_order_control_rng.py`、`tests/test_verification_route_choice.py`、`tests_fcfs_order_control_transfer.py`、`tests_order_control_batch_service_queue_transfer.py`、`tests_order_control_batch_t_trigger_level_2_reference.py`、`tests_order_control_batch_t_trigger_level_2_unarrived_reference.py`、`tests_order_control_batch_transfer.py`、`tests_order_control_tvt_mp_candidate_binding_transfer.py`、`tests_order_control_tvt_mp_candidate_unbound_fcfs_transfer.py` である。production 6 ファイルの `py_compile` も終了値 0 だった。`Traceback`、`AssertionError`、`FAILED`、`ERROR`、`failed:` の failure scan は該当なしだった。`grep` 終了値 1 は該当文字列なしであり、test 失敗ではない。

### 32.31.3 baseline fixture不足

`tests_order_control_tvt_baseline_fork_alignment.py` と `tests_order_control_tvt_mp_candidate_local_state.py` の最初の一括実行は、baseline fork alignment 側で終了値 1 となり、Candidate local state 側は `set -e` により未実行だった。失敗は `test_calls_alignment_once_per_node_in_target_node_order`、Vehicle `veh_b`、Node `junction_b`、node visit number 0 による arrival tiebreaker 記録の停止である。

`veh_b` は通常走行で `in_a` へ到達した後、`_place_vehicle_on_inlink_with_new_order_control_visit()` により上流の time_value Node を通過せず人為的に `in_b` へ移されていた。helper は `vehicle.link = inlink` と `vehicle.begin_order_control_visit_on_link_entry()` の間に `vehicle.record_successful_physical_link_entry()` を呼んでいなかった。新しい Visit だけが始まり、`in_b` の物理進入回数は 0 のままだった。これは production の自然走行欠陥ではない。改修後の厳格な整合性確認が、既存 fixture の不完全な人為配置を検知した。node visit number 0 の検証は緩めない。0 を 1 へ補正しない。修正は `tests_order_control_tvt_baseline_fork_alignment.py` だけである。人為配置の後、Visit 開始前に正式 helper を 1 回追加し、進入回数 1 以上と in-trip attempt の 0 reset を assert した。同じ inlink の位置だけを戻す `_place_not_yet_arrived_vehicle_at_snapshot()` は変更せず、二重計上を防いだ。production は変更していない。修正後は baseline fork alignment 25 tests passed、Candidate local state 25 tests passed、いずれも exit status 0 である。

### 32.31.4 旧診断の適用不能

`research_scripts/run_route_choice_rng_diagnostic_invariance_two_route.py` と `research_scripts/run_route_choice_rng_diagnostic_invariance_12_vehicle_tvt_mp.py` の再利用を調べた。2 本目は `--help` 非対応のため、`--help` 指定でも実 simulation が起動した。12 台 scenario は診断なしと診断ありの両方で simulation 完了後、coverage validation で停止した。required origin draws 12、observed origin draws 0、`RuntimeError: Origin draws 0 < 12.` である。

旧診断 `research_scripts/route_choice_rng_diagnostic.py` は `W.rng.choice` を一時 proxy で包み、呼出しと Generator state を記録する。本文にも、keyed randomization ではないこと、`W.rng.choice` を呼んだときだけ draw と数えること、改修前の逐次 RNG 経路選択を監視する設計であることが明記されていた。改修後の origin／in-trip route choice は `W.rng.choice` を使わない。origin draws 0 は、経路選択の不在も production 欠陥も示さない。新しい keyed 方式を旧診断が観測できないことを示す。旧診断 2 本は今回の改修後受入れ根拠から外す。過去用途まで無効だったとは判断しない。改修後の合否判定へ流用しない。旧診断 3 ファイルは今回変更していない。`research_scripts/route_choice_rng_diagnostic.py` の今回以前からの作業ツリー変更は、今回の成果へ含めない。

### 32.31.5 新方式専用の実走行反証

旧診断を大改造せず、`tests_common_seed_rng_full_simulation_invariance.py` を新設した。synthetic fixture であり、field network でも正式 3,000 台実験でもない。test は 3 件である。

`test_two_route_full_simulation_matches_after_world_rng_advance` は、同じ network、同じ Vehicle plan、同じ明示 seed の control と perturbed を独立構築し、全車追加後・本実行前に perturbed 側の `W.rng.random()` だけを 4 回消費した。`_common_seed_rng_internal_entropy`、`normal_merge_rng`、network、Vehicle plan、Vehicle name、OD、departure time、route preference 条件は変えていない。origin と走行途中の双方に 2 本以上の選択肢があり、signal なし、order control なし、hard deterministic mode なし、specified route なし、低需要、全車完走である。origin と in-trip の probabilistic choice count は各 World で 0 より大きい。in-trip は test 側が `Vehicle.route_next_link_choice` を薄く包み、元 method を 1 回だけ呼び、正式 attempt の増分だけを記録し、選択結果は変えず、`finally` で復元した。Vehicle 名集合、state、departure time、arrival time、travel time、destination、traveled route、`log_t_link`、completion order、total vehicles、completed trips、unfinished trips、total travel time、average travel time、total distance traveled、last completed trip time を、tolerance・丸め・近似なしで完全一致させた。結果は完全一致、全 3 台完走、origin choice 実作動、in-trip choice 実作動である。

`test_world_copy_preserves_route_choice_counts_and_normal_merge_state` は、実行途中の World を `W.copy()` した。World は別 object、entropy は同値、各 Vehicle の `link_entry_count_by_link_name` は同値かつ dict は別 object、origin attempt と current-Link attempt は同値、Link 進入記録が少なくとも 1 件実在、`normal_merge_rng` は別 Generator で copy 直後の state は同値、copy 側だけ進めると分離し、元 World の state は不変、である。

`test_ordinary_merge_full_simulation_matches_after_world_rng_advance` は、同じ seed の小規模 merge を 2 つ作り、perturbed 側の `W.rng` だけを本実行前に進めた。実行前の `normal_merge_rng` と entropy は同一、`W.rng` は意図どおり異なる。2 台は同時刻に各 inlink へ進入し、outlink 通過順と Vehicle 別・全体交通結果は完全一致した。merge 後に `normal_merge_rng` は開始 state から進み、終了 state は両 World で一致した。全車完走である。実行結果は 3 tests passed、exit status 0 である。

### 32.31.6 最終回帰、N=1、判定

fixture 修正と full-simulation test 追加後、専用 6 系統、baseline fork alignment、Candidate local state、full-simulation invariance の 9 系統を `set -e` 付きで再実行した。exit status 0、全 9 系統合格、baseline fork alignment 25 tests passed、Candidate local state 25 tests passed、full-simulation invariance 3 tests passed である。最終ログの `Traceback`、`AssertionError`、`FAILED`、`ERROR`、`failed:` は該当なしだった。`grep` 終了値 1 は該当なしの意味である。上記 2 test ファイルの `py_compile` は終了値 0 だった。tracked fixture の `git diff --check` は出力なし、未追跡新規 test の `git diff --no-index --check /dev/null ...` は警告なしだった。後者の終了値 1 は新規ファイル全体が差分であるためであり、trailing whitespace 等の警告は無かった。

**§32.30** の N=1 は維持する。200 台、1,000 台、5,000 台は exact_match である。5,000 台は Level 2 unresolved 37 件、fallback 37 件を含めて完全一致である。10,000 台は未実行である。N=1 は BATCH と FCFS の等価性であり、今回の full-simulation invariance は `W.rng` の余分な消費からの keyed route choice と normal merge の分離、および copy 状態である。両者は異なる証拠であり、相互補完する。

現時点の判断は、監査した範囲に限る。Grok の反証だけではなく、利用者 Terminal の原典出力による Copilot 独立監査を実施した。production 原典、test 独立性、専用 test、既存回帰、baseline fork、Candidate copy、World copy、実走行不変性まで確認した。baseline fixture 不足 1 件は production を緩めず test 側だけで修正した。旧診断は新方式の合格根拠に使わず、新方式専用の実走行反証へ置き換えた。production に重大または high 相当の欠陥は見つかっていない。監査した範囲では、全体受入れを妨げる事象は確認されていない。これは全体受入れ完了の断定ではない。全 network、全 seed、全将来条件の完全証明ではない。10,000 台 N=1、別 network、別 seed、性能評価、Candidate selection RNG、新 BATCH は未確認である。「4方式統合回帰」は撤回済みであり、今回を理由に復活させない。将来の方式横断確認は、目的と合否基準を別に設計し、利用者判断を得る。利用者による最終受入れ判断はまだ必要である。

今回の監査で新たに変更・追加したものは、`tests_order_control_tvt_baseline_fork_alignment.py` の修正と、`tests_common_seed_rng_full_simulation_invariance.py` の新規だけである。無関係な作業ツリー変更と未追跡ファイルには触れていない。今回以前から変更済みの `research_scripts/route_choice_rng_diagnostic.py` は今回の変更へ含めない。本節の文書化では production、test、diagnostic、research script、output を変更していない。

次の直接作業は、Markdown 3 ファイルの差分を利用者が Terminal で独立確認することである。その後の判断候補は、文書訂正、独立監査範囲に基づく最終受入れ可否、test 2 ファイルと Markdown 3 ファイルの commit、commit 確認後の別指示としての push、である。10,000 台 N=1、別 network、別 seed、方式横断確認へ自動的に進まない。

**検索語:** 共通seed RNG独立監査、Copilot独立確認、Terminal原典確認、Grok反証だけではない、production差分精読、test独立性、baseline fork fixture不足、veh_b、junction_b、node visit number 0、人為配置、record_successful_physical_link_entry、production非変更、baseline fork alignment 25 tests、Candidate local state 25 tests、旧route choice RNG診断、W.rng.choice監視、Origin draws 0、旧診断適用不能、keyed route choice、新方式専用実走行反証、full simulation invariance、W.rng余分消費、two-route、origin choice実作動、in-trip choice実作動、World copy、normal merge separation、完全一致、3 tests passed、最終9系統、exit status 0、failure scan該当なし、py_compile成功、N=1 BATCH FCFS equivalence、200台、1000台、5000台、unresolved 37、fallback 37、highなし、重大欠陥なし、全条件証明ではない、4方式統合回帰を復活させない、最終受入れ判断

## 32.32 共通seed／RNG後clearance=1 FCFS対TVT-MP再実行とVOT・役割・外部便益分析（2026-11-25）

共通seed／RNG改修後の production を使い、旧 clearance=1 結果を上書きせず、6×6ネットワーク・3000台について FCFS と TVT-MP を別 directory へ正式再実行した。記録対象は、全体結果、同一 Vehicle の FCFS 総旅行時間から TVT-MP 総旅行時間を引いた差、participating 2400 の VOT との関係、相互排他的役割区分、VOT Top 層、Top 1% の総旅行時間・局所実現短縮・支払と受取、FCFS 単独と nonparticipating の VOT 対照、短縮差、同経路・異経路分解、公式支払と公式補償の収支均衡、役割別金銭、フリーライダーの二層、将来の 1 台単位介入案、である。単一seed の観察であり、因果効果ではない。4方式統合回帰を復活させない。

### 32.32.1 新規runnerと再実行条件

既存 runner・既存 output・production は変更せず、`research_scripts/run_tvt_mp_6x6_grid_3000_vehicle_clearance_1_common_seed_rng.py` と `research_scripts/run_fcfs_6x6_grid_3000_vehicle_clearance_1_common_seed_rng.py` を新規別ファイルとして作成した。旧結果との完全一致は合格条件にしない。共通条件は、6×6 network、3000台、departure T=0..999、traffic seed 0、demand seed 42、VOT seed 1、cohort／nonparticipation seed 3、participating 2400、nonparticipating 600、clearance timesteps 1、TVT-MP candidate Visit 上限 10、hard deterministic mode なし、full completion、traffic clearance、旧 output 非変更、新規別 directory、既存 directory があれば停止、production 非変更、である。新 FCFS output は `research_outputs/trial/fcfs_6x6_grid_3000_vehicle_clearance_1_common_seed_rng_departure_999_seed_0_demand_seed_42_vot_seed_1_cohort_seed_3`。新 TVT-MP output は `research_outputs/trial/tvt_mp_6x6_grid_3000_vehicle_clearance_1_common_seed_rng_departure_999_seed_0_demand_seed_42_vot_seed_1_nonparticipation_seed_3`。両 runner は `py_compile` と static validation を通過してから、利用者 Terminal で `caffeinate` 付き実行を行った。新規 output はローカル出力であり、文書 commit へ自動的には含めない。`research_scripts/route_choice_rng_diagnostic.py` とその他の無関係な未追跡 script・CSV・output には触れない。

### 32.32.2 TVT-MP再実行結果

TVT-MP は正常完走した。3000台、participating 2400、nonparticipating 600、final World.T = 2022、evaluation end timestep = 2021、final actual passage timestep = 1975、full trip completion = True、traffic clearance = True、transaction count = 4,233、transaction audit rows = 4,233、Visit audit rows = 11,691、buyer audit rows = 4,966、seller audit rows = 6,068、nonparticipating audit rows = 657、FIFO violation total = 0、audit CSV validation passed。AWT = 477.346 s、AWWT = 454.0903012017529、Route-Conditional AWT = 464.13 s、Route-Conditional AWWT = 441.49287823490187、average detour = 13.216 s。participating cohort AWT = 480.37708333333336 s、AWWT = 464.0380557226082。nonparticipating cohort AWT = 465.2216666666667 s、AWWT = 414.29928311832987。exec_simulation seconds = 34,713.055519、final script total seconds = 34,776.145572。saved-result equality comparison performed = False。common-seed RNG production active = True。

### 32.32.3 FCFS再実行結果と平均総旅行時間

FCFS も正常完走した。3000台、clearance=1、full completion、traffic clearance、Vehicle plan hash matched、cohort hashes matched。AWT = 574.9213333333333 s、AWWT = 570.6055096886787、Route-Conditional AWT = 560.1053333333333 s、Route-Conditional AWWT = 556.215696107889、average detour = 14.816 s、average weighted detour = 14.389813580789948、average OD minimum free-flow trip time = 105.576 s、average actual-route free-flow trip time = 120.392 s。AWT identity passed、AWWT identity passed。FCFS simulation seconds = 5.738035792019218、production evaluation seconds = 54.16278566699475、script total seconds = 117.26025816705078、formal output success。saved-result equality comparison performed = False。全 3000台の平均総旅行時間は、FCFS = 574.9213333333333 + 105.576 = 680.4973333333333 s、TVT-MP = 477.346 + 105.576 = 582.922 s。FCFS対TVT-MP再実行では、TVT-MP は FCFS より平均 97.575秒短い（97.5753333333333 s）。この差は全車両平均であり、participating のみの値ではない。

### 32.32.4 旧clearance=1分析の再現

旧 clearance=1 保存済み結果から participating 2400 の VOT 分析を Terminal 上で再計算し、正本の旧値を完全再現した。`travel_time_saving = FCFS actual_travel_time_s − TVT-MP actual_travel_time_s`。正なら短縮、0 なら同じ、負なら悪化。旧結果は N = 2,400、mean saving = 144.22708333333333 s、median = 88.5 s、improved／equal／worsened = 1,793／20／587、improved rate = 74.70833333333333%、Spearman rho = 0.030141370025244956、p = 0.1398940588208832、Q1 = 141.614583 s、Q2 = 137.683333 s、Q3 = 147.554167 s、Q4 = 132.827083 s、Q5 = 161.456250 s、Q5−Q1 = 19.84166666666667 s。旧 clearance=1 では明瞭な順位相関は確認できなかった。

### 32.32.5 共通seed／RNG後のparticipating VOT

同一 Vehicle 名で一対一結合した。participating = 2,400、mean saving = 99.90166666666667 s、median = 54.5 s、improved／equal／worsened = 1,701／24／675。VOT Spearman rho = 0.0641324186596357、p = 0.0016697836402282693、Pearson r = 0.037868571128079904、Pearson p = 0.06361445730859616。五分位平均短縮は Q1 = 77.102083 s、Q2 = 95.564583 s、Q3 = 103.806250 s、Q4 = 84.750000 s、Q5 = 138.285417 s、Q5−Q1 = 61.18333333333332 s。完全単調ではない。Spearman 効果量は小さい。大標本の小さい p 値と強い効果量を混同しない。旧結果より正方向は見えやすくなった。単一seed のため一般化しない。

### 32.32.6 相互排他的役割区分

BUYER_ONLY は buyer_count > 0 かつ seller_count == 0。SELLER_ONLY は逆。BUYER_DOMINANT は両方を経験し buyer が多い。SELLER_DOMINANT は seller が多い。BALANCED は同数で 0 より大きい。NO_TRANSACTION は両方 0。人数は BUYER_ONLY = 356、SELLER_ONLY = 447、BUYER_DOMINANT = 585、SELLER_DOMINANT = 734、BALANCED = 250、NO_TRANSACTION = 28、合計 = 2,400。過去の広義 buyer dominant 941 台、広義 seller dominant 1,181 台は、今回の相互排他的役割区分では 585 台・734 台である。FCFS 比短縮は、BUYER_ONLY が N = 356、mean = 119.21910112359551 s、median = 52 s、Spearman rho = 0.1455488169339345、p = 0.005937436019902466、Q5−Q1 = 87.76604068857591 s。SELLER_ONLY が N = 447、mean = 75.1185682326622 s、median = 28 s、rho = 0.017622701488794062、p = 0.7102120148251589、Q5−Q1 = 16.477777777777774 s。BUYER_DOMINANT mean = 113.17606837606837 s（N = 585）。SELLER_DOMINANT mean = 95.0 s（N = 734）。BALANCED mean = 108.848 s（N = 250）。NO_TRANSACTION mean = 21.214285714285715 s（N = 28）。BUYER_ONLY では正の VOT 関係が比較的明瞭だが、SELLER_ONLY では確認できない。関連分析であり、因果効果ではない。

### 32.32.7 VOT Top層

役割を先に限定せず、全参加車の VOT Top 層を先に取る。Top 20% は N = 480、threshold = 1.1026898912438625、mean saving = 138.28541666666666 s、median = 81 s、BUYER_ONLY = 211（43.96%）、BUYER_DOMINANT = 204（42.50%）、buyer 側合計 = 86.46%、BALANCED = 37（7.71%）、SELLER_DOMINANT = 13（2.71%）、SELLER_ONLY = 9（1.88%）、NO_TRANSACTION = 6（1.25%）。Top 10% は N = 240、threshold = 2.2128076988664263、mean = 136.75416666666666 s、median = 83 s、BUYER_ONLY = 143（59.58%）、BUYER_DOMINANT = 79（32.92%）、buyer 側 = 92.50%。Top 5% は N = 120、threshold = 4.006230310754763、mean = 127.09166666666667 s、median = 62 s、BUYER_ONLY = 85（70.83%）、BUYER_DOMINANT = 25（20.83%）、buyer 側 = 91.66%。Top 1% は N = 24、threshold = 10.793873103649728、mean FCFS 比 saving = 129.375 s、median = 38.5 s、improved／equal／worsened = 19／0／5、improved rate = 79.1666667%、BUYER_ONLY = 19（79.17%）、BUYER_DOMINANT = 5（20.83%）、buyer 側 = 100%、seller 側・BALANCED・NO_TRANSACTION = 0。Top 1%全車buyer側。24 台は小さく、内部 Spearman は制限範囲相関であり主指標にしない。主要結論は高 VOT 層ほど buyer 側へ偏ることである。

### 32.32.8 VOT Top 1%の総旅行時間・局所実現短縮・金銭

participating 2,400 台の true VOT 99パーセンタイル以上。cutoff = 10.793873103649728、N = 24、BUYER_ONLY = 19（79.16666666666667%）、BUYER_DOMINANT = 5（20.833333333333332%）。全 24 台は mean TVT-MP total travel time = 533.875 s（Top 1%平均総旅行時間533.875秒）、median = 574.0 s、mean realized signed saving = 11.916666666666666 s（Top 1%局所実現短縮11.9167秒）、median = 10.0 s、mean payment = 5.7788930240214 円（Top 1%平均支払5.7789円）、median payment = 4.313735607715271 円、mean compensation = 0.6694662526163522 円、median compensation = 0 円、mean net receipt = −5.109426771405048 円（Top 1%平均正味受取マイナス5.1094円）、median net receipt = −3.697115454486527 円。BUYER_ONLY 19 台は mean travel time = 441.89473684210526 s、mean realized saving = 11.631578947368421 s、median = 9.0 s、mean payment = 5.70492020956274 円、median payment = 4.004600075648474 円、compensation = 0、mean net receipt = −5.70492020956274 円。BUYER_DOMINANT 5 台は mean travel time = 883.4 s、mean realized saving = 13.0 s、median = 15.0 s、mean payment = 6.059989718964308 円、median payment = 5.6487336305911215 円、mean compensation = 3.2134380125584903 円、median compensation = 0、mean net receipt = −2.8465517064058177 円。時間を買う側へ選別され、平均約 11.92 秒の局所実現短縮と平均約 5.11 円の支払超過。支払は全 BUYER_ONLY 平均支払3.471円より大きい。5 台と 24 台は単一seed の探索的記述値であり一般化しない。局所実現短縮と FCFS 比最終総旅行時間短縮を混同しない。

### 32.32.9 FCFS単独とnonparticipating対照

FCFS participating 2,400 台の VOT vs OD waiting は Spearman rho = 0.03421327460298571、p = 0.09379330766429333。VOT vs travel time は rho = 0.03398814088045213、p = 0.095975506608839。waiting 五分位は Q1 = 576.527083 s、Q2 = 562.554167 s、Q3 = 584.414583 s、Q4 = 566.170833 s、Q5 = 611.727083 s、Q5−Q1 = 35.2 s。travel time 五分位は Q1 = 682.002083 s、Q2 = 667.954167 s、Q3 = 690.889583 s、Q4 = 672.820833 s、Q5 = 717.602083 s、Q5−Q1 = 35.6 s。非単調であり、FCFS単独VOT相関なし。nonparticipating 600 台は mean saving = 88.27 s、median = 41.5 s、rho = 0.03263077060366099、p = 0.42496736732706486、improved／equal／worsened = 422／5／173、improved rate = 70.33333333333333%、Q1 = 81.35 s、Q2 = 96.358333 s、Q3 = 52.75 s、Q4 = 110.908333 s、Q5 = 99.983333 s、Q5−Q1 = 18.63333333333334 s。nonparticipating VOT相関なし。整理は、FCFS 単独 rho 約 0.034、nonparticipating rho 約 0.033、participating の FCFS 比短縮 rho 約 0.064、BUYER_ONLY rho 約 0.146。因果効果ではない。

### 32.32.10 平均短縮差

participating は mean = 99.90166666666667 s、median = 54.5 s、sd = 246.38767867050322 s、1,701／24／675、improved rate = 70.875%。nonparticipating は mean = 88.27 s、median = 41.5 s、sd = 233.89172566001636 s、422／5／173、improved rate = 70.33333333333333%。差は 11.631666666666675 s。bootstrap参考値は車両単位 20,000 回、95% CI = −9.640885416666666 ～ 32.79994791666663 s。並べ替え検定参考値は two-sided p = 0.29678516074196293。11.63 秒差は明瞭とは確認できない。OD未調整。車両間相互作用のため独立ではない。参考値であり、参加属性の因果効果や正式検定とは扱わない。

### 32.32.11 同経路・異経路と外部便益

経路JSON正規化により JSON list を tuple 比較した。全 nonparticipating は net total saving = 52,962 s、gross positive = 79,742 s、worsening = 26,780 s。同経路nonparticipating は N = 236（39.333333333333336%）、mean = 66.24152542372882 s、median = 23.5 s、sd = 120.58603767048422 s、188／4／44、improved rate = 79.66101694915254%、net = 15,633 s、gross positive = 17,425 s、worsening = 1,792 s、寄与 = 29.51738982666818%。異経路nonparticipating は N = 364（60.666666666666664%）、mean = 102.5521978021978 s、median = 107.5 s、sd = 283.43911171581937 s、234／1／129、improved rate = 64.28571428571429%、net = 37,329 s、gross positive = 62,317 s、worsening = 24,988 s、寄与 = 70.48261017333182%。差は 36.31067237846898 s。経路変更だけでは説明できない。同経路でも平均 66.24 秒の外部便益が残る。異経路が正味短縮の約 70.48% を担う。TVT 対象交差点付近だけが原因とは未確認。通常 Node、下流混雑、他車の経路・取引連鎖も含み得る。

### 32.32.12 収支均衡とtime benefit、total benefit

Visit は buyer 4,966、seller 6,068、nonparticipating 657。Visit 表の公式支払合計と公式補償合計はいずれも 3,173.109890768508 円、差 0。Transaction 表はいずれも 3,173.1098907685086 円、差 0。記録額は 3173.109890768508円。表間差は約 4.55e-13 円。nonparticipating の公式支払・公式補償は全件 0。収支均衡は成功。参加車全体の平均総便益は平均時間便益と一致する。`time benefit` は true VOT ×（FCFS travel time − TVT-MP travel time）。`total benefit` は time benefit に net money（seller compensation − buyer payment）を足す。対数正規 VOT の平均は 1 円。全参加車の mean time benefit = mean total benefit = 123.04433689226586 円、median total benefit = 12.143195283855919 円、positive rate = 72.91666666666666%。nonparticipating の mean time benefit = mean total benefit = 90.39869486556745 円、median = 9.01200841974001 円、positive rate = 70.33333333333334%。BUYER_ONLY は time benefit 434.31824788778533 円、net money −3.470934530729829 円、total benefit 430.84731335705544 円、median 79.26256715674683 円、positive 79.7752808988764%。SELLER_ONLY は 16.653930848775815 円、+0.8411989809585508 円、17.49512982973437 円、median 1.9382861084679557 円、positive 75.39149888143176%。BUYER_DOMINANT は 168.1063230519461、−0.35152551144866095、167.75479754049746。SELLER_DOMINANT は 27.13066695174298、+1.2244997614845778、28.35516671322756。BALANCED は 59.3376204329145、+0.6659853908765333、60.003605823791034。NO_TRANSACTION は 5.510413135258408、0、5.510413135258408。方向は制度と整合し、金額は FCFS 比時間便益より小さい。参加効果の因果とは解釈しない。

### 32.32.13 局所実現短縮

`baseline_minus_actual_passage_seconds` の車両単位符号付き合計であり、FCFS 比最終差とは別である。全参加車は mean travel time 586.352 s、mean realized +2.308 s、median +2 s、payment と compensation は各 1.322 円、net receipt ほぼ 0。BUYER_ONLY は travel 497.447 s、realized +12.028 s、payment 3.471 円、compensation 0、net −3.471 円。詳細は Visit 1,197、合計 BUYER_ONLY 4282秒（1.1894444444444445 hours）、Visit 平均 3.5772765246449456 s、車両平均12.028秒、356／0／0。平均支払3.471円。総旅行時間 497.447 秒に対し約 2.42%。SELLER_ONLY は travel 491.691 s、SELLER_ONLY平均遅延7.989秒、平均補償0.841円、net +0.841 円。BUYER_DOMINANT は 638.950 s、+10.453 s、payment 2.441、compensation 2.090、net −0.352。SELLER_DOMINANT は 689.605 s、−2.933 s、0.422、1.646、+1.224。BALANCED は 501.136 s、+3.460 s、0.799、1.465、+0.666。NO_TRANSACTION は 183.143 s、0、0。NONPARTICIPATING は 569.202 s、trade-scope外部効果0.717秒、median 0、money 0。BUYER_ONLY の FCFS 比短縮合計 42,442 秒と局所 4,282 秒の差 38,160 秒は、そのまま間接効果とは断定しない。

### 32.32.14 フリーライダー、将来案、判定

直接取引層では、buyer の局所便益を nonparticipating が同程度に無償取得する構造は確認されない。顕著なフリーライダーは見えにくい。ネットワーク全体層では nonparticipating が金銭なしで大きなネットワーク外部効果を受け、同経路でも平均 66.24 秒短縮する。フリーライダー問題は消滅したのではなく、取引局面からネットワーク外部効果の層へ移っている可能性がある。「回避できた」とは断定しない。参加資格介入と VOT介入は未実行・未採用。案 A は nonparticipating 1 台だけを participating へ変え、15 台なら五分位ごとに 3 台、1 回約 9 時間 30 分、15 回約 142.5 時間、探索的。案 B は participating 1 台の VOT を 99パーセンタイル10.793873103649728 へ上げ、正直申告なら true と declared を同時変更。段階案は元、2 倍、5 倍、99 パーセンタイル。今すぐ実行しない。

総合判定は、全 3000台平均で TVT-MP が約 97.575秒短いこと、participating に弱い正の VOT 関係があり BUYER_ONLY でより明瞭なこと、Top 1%全車buyer側で局所約 11.92 秒と支払超過約 5.11 円であること、FCFS 単独と nonparticipating に明瞭な VOT 相関がないこと、OD未調整の短縮差を参加効果としないこと、収支均衡、金銭が役割方向と整合し時間便益より小さいこと、局所と FCFS 比を混同しないこと、である。複数 seed、OD・departure 調整、介入は将来課題。4方式統合回帰を復活させない。本節では runner、production、output、CSV、JSON、Git を変更していない。次は利用者 Terminal での見出し・数値・差分・書式の独立確認。その後に文書訂正、runner 2 本と Markdown 3 本の commit 可否、output の Git 包含は別判断。push は別指示。新しい simulation や局所介入へ自動的に進まない。

**検索語:** 共通seed RNG後clearance 1、6×6ネットワーク、3000台、FCFS対TVT-MP再実行、平均総旅行時間、97.575秒、participating 2400、nonparticipating 600、VOT Spearman、Q5−Q1、BUYER_ONLY、SELLER_ONLY、BUYER_DOMINANT、SELLER_DOMINANT、BALANCED、NO_TRANSACTION、相互排他的役割区分、Top 20%、Top 10%、Top 5%、Top 1%、Top 1%全車buyer側、Top 1%平均総旅行時間533.875秒、Top 1%局所実現短縮11.9167秒、Top 1%平均支払5.7789円、Top 1%平均正味受取マイナス5.1094円、FCFS単独VOT相関なし、nonparticipating VOT相関なし、bootstrap参考値、並べ替え検定参考値、OD未調整、車両間相互作用、同経路nonparticipating、異経路nonparticipating、経路JSON正規化、外部便益、公式支払、公式補償、収支均衡、3173.109890768508円、time benefit、total benefit、局所実現短縮、baseline_minus_actual_passage_seconds、BUYER_ONLY 4282秒、平均12.028秒、平均支払3.471円、SELLER_ONLY平均遅延7.989秒、平均補償0.841円、trade-scope外部効果0.717秒、フリーライダー、ネットワーク外部効果、参加資格介入、VOT介入、99パーセンタイル10.793873103649728、単一seed、因果効果ではない、4方式統合回帰を復活させない

## 32.33 共通seed／RNG後signalized UXsim再実行とFCFS・TVT-MP全体効率比較（2026-11-25）

TVT-MP の全体効率を FCFS だけでなく signalized UXsim とも比較する。FCFS 対 TVT-MP は同一 Vehicle、VOT、buyer／seller、金銭、外部便益の詳細比較である。signalized UXsim は同一 network・需要・seed の全体効率比較であり、個車・役割・金銭の対応分析ではない。TVT-MP は FCFS より高いが、今回の正式 signalized UXsim 条件より低く、signalized UXsim に劣る。全体効率だけで代替とは位置づけない。固有価値は VOT選別、seller補償、便益配分、外部便益にある。BATCH目標は signalized UXsim超過目標だが未達・未確認。BATCHベースTVT-MP は未採用、未実装、未検証。単一seed、特定信号設定であり一般化しない。4方式統合回帰を復活させない。

### 32.33.1 runnerと正式条件

runner は `research_scripts/run_signalized_uxsim_6x6_grid_3000_vehicle_common_seed_rng.py`。基準は `research_scripts/run_signalized_uxsim_6x6_grid_3000_vehicle_awt_awwt_od_reference_validation.py`。scenario は `signalized_uxsim_6x6_grid_3000_vehicle_common_seed_rng_departure_999_seed_0_demand_seed_42_vot_seed_1_cohort_seed_3_signal_59_0_59_0`。output は `research_outputs/trial/` 配下の同名 directory。既存 runner、旧 signalized output、FCFS、TVT-MP、production は非変更。旧結果との完全一致は非要求。共通seed RNG後signalized UXsim の別 directory 保存である。output は文書 commit に自動包含しない。`route_choice_rng_diagnostic.py` と無関係な未追跡物には触れない。

条件は 6×6、3000台、departure T=0..999、traffic seed 0、demand seed 42、VOT seed 1、cohort seed 3、比較用 cohort 2,400／600。cohort は比較用であり、signalized UXsim に TVT 参加制度差はない。signal setting 59 0 59 0、API cycle 118、effective phases `[60, 1, 60, 1]`、group 0 と 2、phase 1 と 3 は link 未割当の all-red equivalent、offset 0 29.5 59 88.5、内部信号 Node 36、外部非信号 Node 24、order control used false、common-seed RNG production active true、saved-result equality comparison performed false。あらゆる信号条件・最適信号制御一般・他 network 一般の代表とは断定しない。

### 32.33.2 static validation 自己検出

初回は `RuntimeError: Static contract must not fix saved AWT values.`。全文検索が検査文自身の `REFERENCE_AWT`、`EXPECTED_AWT`、`EXPECTED_WORLD_T` を検出した。全文部分文字列検索を削除し、module 直下の `ast.Assign` と `ast.AnnAssign` の代入先だけを検査する。コメント、docstring、エラーメッセージでは誤検出しない。AWT／AWWT 恒等と simulation 本体は変更していない。修正後は `py_compile` 成功、static validation 成功、新 directory 未存在、`PRE_RUN_VALIDATION_STATUS=0`。

### 32.33.3 完走と正式AWWT

exit status 0、3,000 台、order control false、full completion と traffic clearance は True、World.T = 2025、evaluation end = 2024。AWT 353.473秒、AWWT 348.7114914206239、Route-Conditional AWT 338.545秒、Route-Conditional AWWT 333.62701197899923、平均detour 14.928秒、VOT 加重 detour 15.084479441624135。participating AWT 353.46541666666667 s、AWWT 351.3497355587132。nonparticipating AWT 353.50333333333333 s、AWWT 338.15851486826585。exec_simulation 3.9692655000835657 s、evaluation 39.65598008292727 s、output write 0.08221795782446861 s、script total 58.38720687502064 s。平均総旅行時間459.049秒。

正式AWWT定義は vehicle countで除算する。`sum(weighted_od_based_waiting_time) / 3000`、Route-Conditional も同様、VOT 加重 detour も `sum(weighted_detour_time) / 3000`。VOT合計で除算しない。誤って `sum(VOT × waiting) / sum(VOT)` を一度表示したが直ちに訂正し、保存値と 1e-9 以内で一致した。誤正規化値不使用。

### 32.33.4 全体比較、差、detour

同一の平均 OD 最小自由流 105.576 s。恒等は平均総旅行時間 = AWT + 105.576 s。

| 方式 | 平均総旅行時間 s | AWT s | AWWT | Route-Conditional AWT s | Route-Conditional AWWT | 平均detour s | VOT加重平均detour |
|---|---:|---:|---:|---:|---:|---:|---:|
| FCFS | 680.497333333333 | 574.921333333333 | 570.605509688679 | 560.105333333333 | 556.215696107889 | 14.816 | 14.389813580790 |
| TVT-MP | 582.922000000000 | 477.346000000000 | 454.090301201753 | 464.130000000000 | 441.492878234901 | 13.216 | 12.597422966852 |
| signalized UXsim | 459.049000000000 | 353.473000000000 | 348.711491420623 | 338.545000000000 | 333.627011978999 | 14.928 | 15.084479441624 |

TVT-MP対FCFS 97.575秒14.34%（97.575333333333 s、14.338826701256%）。signalized versus FCFS は 221.448333333333 s、32.542130951285%。signalized対TVT-MP 123.873秒21.25%（123.873000000000 s、21.250355965292%）。AWT 改善率は 16.971945147278%、38.518023335366%、25.950358859192%。数値順位は signalized UXsim < TVT-MP < FCFS。効率順位は signalized UXsim > TVT-MP > FCFS（全体効率順位signalized UXsim TVT-MP FCFS）。すべての信号設定、最適信号制御一般、他条件の母平均とは断定しない。detour は TVT-MP が最小だが、signalized UXsim の旅行時間優位を覆さない。detour の小ささだけで全体効率を判断しない。

### 32.33.5 役割、BATCH、判定

FCFS詳細比較は作用機序、VOT、buyer／seller、支払・補償、外部便益、同経路・異経路、フリーライダー。signalized全体比較は全体効率だけであり、同じ役割分析を要求しない。表現は、「TVT-MP は FCFS より全体効率が高いが、今回の正式 signalized UXsim 条件には劣る。全体効率だけで代替とは位置づけない。VOT による buyer 選別、seller 補償、便益配分は固有機能である。劣る事実を明示した上で FCFS 詳細比較で作用機序と分配を評価する。」

BATCH 比較の想定は FCFS、TVT-MP、signalized UXsim、BATCH。BATCH が signalized UXsim を上回ることは未達・未確認。BATCHベースTVT-MP は BATCH baseline に VOT 取引を重ね、効率的な基本順位を baseline とし、限定範囲の再配分と必要補償を扱い、BATCH 効率を大きく損なわない取引だけを採用する構想である。未採用、未実装、未検証。

総合判定は 3 方式比較完了、順位 signalized UXsim > TVT-MP > FCFS、約 97.575 秒・14.34%、約 123.873 秒・21.25%、不利な結果の明示、役割分担、一般化しない、BATCH は目標のみ、である。4方式統合回帰を復活させない。本節では runner、production、output、CSV、JSON、Git を変更していない。次は利用者 Terminal での見出し、数値、正式 AWWT、誤正規化不使用、劣ることの明記、役割分担、BATCH 未実装、差分、runner 差分の独立確認。その後に文書訂正、runner 1 本と Markdown 3 本の commit 可否、output の Git 包含は別判断。push は別指示。新しい simulation、BATCH 改修、BATCHベースTVT-MP へ進まない。

**検索語:** 共通seed RNG後signalized UXsim、FCFS・TVT-MP・signalized UXsim全体比較、signal setting 59 0 59 0、API cycle 118、offset 0 29.5 59 88.5、3000台、平均総旅行時間459.049秒、AWT 353.473秒、AWWT 348.7114914206239、Route-Conditional AWT 338.545秒、Route-Conditional AWWT 333.62701197899923、平均detour 14.928秒、全体効率順位signalized UXsim TVT-MP FCFS、TVT-MP対FCFS 97.575秒14.34%、signalized対TVT-MP 123.873秒21.25%、正式AWWT定義、vehicle countで除算、VOT合計で除算しない、誤正規化値不使用、signalized UXsimに劣る、FCFS詳細比較、signalized全体比較、VOT選別、seller補償、外部便益、BATCH目標、signalized UXsim超過目標、BATCHベースTVT-MP、未採用、未実装、未検証、単一seed、特定信号設定、一般化しない、4方式統合回帰を復活させない

## 32.34 共通seed／RNG後clearance=0三方式比較、設計思想上の解釈、50％相補割当準備（2026-11-29）

本節は、共通seed／RNG後の clearance=0 系三方式を、同一 Vehicle plan・seed・需要で横断し、TVT-MP の平均交通効率と VOT 加重効率を分けて設計思想と照合する。実装上の runner と現在地は戦略正本 **§24**、進捗は **§21.9.35**。暫定モデルの探索であり、最終論文値ではない。既存 **§32.33** の clearance=1 系 signalized `[59,0,59,0]` 比較は変更しない。

**clearance=0 の意味。** FCFS と TVT-MP では、方向変更後に次の timestep で通過可能、clearance timesteps = 0、clearance=1 より 1 timestep 短い。これは安全性または実装可能性の証明ではない。clearance による性能損失と、clearance 短縮時の性能ポテンシャルを見る感度条件である。signalized の対応条件は `[59,59]`、all-red equivalent なし、API cycle 118、effective phase durations `[60,60]`、effective cycle 120、east-west group 0、north-south group 1、offset `[0,29.5,59,88.5]` である。同じ変数の変更ではない。類似する物理的サービス条件は、timestep 1 秒、1 Link・1 timestep の進入が最大 1 台、方向切替時に追加の空白 timestep を要求しないこと、同一 network・plan・OD・departure・seed、全車完走と traffic clearance である。したがって「方向切替時に追加clearance timestepを要求しない類似の最小通過間隔条件下での方式比較」と位置づける。

**制御構造。** FCFS clearance=0 は到着・物理条件に応じた逐次処理で、原則として早い順、固定長の方向別位相はない。TVT-MP clearance=0 はその逐次処理を基礎に、VOT 取引で限定的に順位を再配分し、固定長の方向別位相はない。signalized `[59,59]` は固定二位相で、各方向群へ約 60 timestep ずつ通行権を交互に与え、一方向を流す間は反対方向が待つ。到着に応じた方向切替ではない。性能差はこの制御構造の相違を含む方式差である。signalized 一般の優劣とはしない。

**runner と共通条件。** 新規 runner は `run_fcfs_6x6_grid_3000_vehicle_clearance_0_common_seed_rng.py`、`run_signalized_uxsim_6x6_grid_3000_vehicle_no_all_red_common_seed_rng.py`、`run_tvt_mp_6x6_grid_3000_vehicle_clearance_0_common_seed_rng.py`。既存 runner、production、既存 output は非変更。別 scenario・別 directory。旧保存交通結果との完全一致は非要求。共通seed／RNG production は有効。三方式で一致するのは、6×6、3,000 台、Link 200 m、自由流 60 km/h、Vehicle 名、plan hash `0b1fc2d2b084c3c5ce94d0ec0c476de4b2c60d40543f58f789dd644d1e3d71d9`、name／OD／departure、T=0..999、seed 0／42／1／3、比較用 cohort 2,400／600、平均 OD 最小自由流 105.576 秒、common-seed RNG、full completion、traffic clearance である。signalized の cohort は比較用であり、TVT 制度上の参加差ではない。

**FCFS clearance=0。** exit 0、clearance semantics は next timestep passage is allowed、equality comparison False、formal output success。平均総旅行時間 125.756 秒、AWT 20.180 秒、AWWT 20.718790788876102、Route-Conditional AWT 19.284 秒、Route-Conditional AWWT 19.540619001244753、平均 detour 0.896 秒、VOT 加重平均 detour 1.178171787631352、平均 actual-route 自由流 106.472 秒。CSV は 3,000 行・名前一意・欠損なし、独立再計算は 1e-9 以内、恒等 residual 0。

**TVT-MP clearance=0。** exit 0、participating 2,400、nonparticipating 600、semantics は next timestep passage is allowed after direction change、candidate Visit 上限 10、hard deterministic mode False、World.T 1184。transaction 2,465、transaction audit 2,465、Visit audit 5,522、buyer 2,636、seller 2,773、nonparticipating audit 113、actual arrival 5,522、FIFO 0、audit CSV validation passed、formal output success。平均総旅行時間 125.581 秒、AWT 20.005 秒、AWWT 18.971887076820874、Route-Conditional AWT 19.109 秒、Route-Conditional AWWT 17.89853971444065、平均 detour 0.896 秒、VOT 加重平均 detour 1.0733473623802254、平均 actual-route 自由流 106.472 秒。CSV は 3,000 行・名前一意・欠損なし、独立再計算は 1e-9 以内、恒等 residual 約 1.42e-14。経済恒等は `sum(G) - sum(R) = sum(surplus)`、residual 0、`sum(G) = 5837.434589073977`、`sum(R) = 823.6264983141591`、`sum(surplus) = 5013.808090759818`。これは今回監査した恒等である。別定義の buyer 公式支払合計と seller 公式補償合計の一致は未確認のまま追加しない。

**signalized `[59,59]`。** exit 0、比較用 cohort 2,400／600、phase 数 2、all-red phase count 0、offset interval 29.5、内部 36、外部 24、order control False、World.T 2232、equality comparison False。平均総旅行時間 533.430 秒、AWT 427.854 秒、AWWT 408.86320311644073、Route-Conditional AWT 413.238 秒、Route-Conditional AWWT 393.1320837428641、平均 detour 14.616 秒、VOT 加重平均 detour 15.731119373576625、平均 actual-route 自由流 120.192 秒。CSV は 3,000 行・名前一意・欠損なし、独立再計算は 1e-9 以内、恒等 residual 0。初回完走 output の `run_summary.txt` には `formal output success` がなかった。その後 runner だけを修正し、成功パスの `summary_lines` 末尾へその行を追加し、AST 検査を加えた。信号、network、simulation 本体、評価、schema は不変。py_compile と AST 監査は成功、simulation 再実行なし、既存 output は不変。static validation の再実行は既存 directory 拒否により exit 1 であり、修正失敗ではなく実行前契約による停止である。生成済み output は正式結果として維持し、差は run summary 末尾の成功行と対応 AST 契約だけである。

**正式定義。** `AWWT = sum(weighted_od_based_waiting_time) / vehicle_count`。Route-Conditional AWWT と VOT-weighted average detour も vehicle_count = 3,000 で除算する。VOT 合計では除算しない。

**比較表。** 数値が小さいほど高効率。

| 方式 | N | 平均総旅行時間 s | AWT s | AWWT | Route-Conditional AWT s | Route-Conditional AWWT | 平均detour s | VOT加重平均detour | 平均OD最小自由流 s | 平均actual-route自由流 s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| FCFS clearance=0 | 3000 | 125.756 | 20.180 | 20.718790788876102 | 19.284 | 19.540619001244753 | 0.896 | 1.178171787631352 | 105.576 | 106.472 |
| TVT-MP clearance=0 | 3000 | 125.581 | 20.005 | 18.971887076820874 | 19.109 | 17.89853971444065 | 0.896 | 1.0733473623802254 | 105.576 | 106.472 |
| signalized UXsim `[59,59]` | 3000 | 533.430 | 427.854 | 408.86320311644073 | 413.238 | 393.1320837428641 | 14.616 | 15.731119373576625 | 105.576 | 120.192 |

TVT-MP − FCFS は平均総旅行時間 −0.175 秒（saving 0.175 秒、約 0.139%）、AWT −0.175 秒（約 0.866%）、AWWT −1.746903712055228（約 8.43%）。signalized − FCFS は +407.674 秒、signalized − TVT-MP は +407.849 秒で、いずれも signalized の方が長い。数値順位は `TVT-MP clearance=0 < FCFS clearance=0 << signalized [59,59]`。効率順位は `TVT-MP clearance=0 > FCFS clearance=0 >> signalized [59,59]`。TVT-MP と FCFS の平均差はほぼ同等と解釈する。

**clearance=1 からの変化。** FCFS は 680.497333333333 秒から 125.756 秒へ 554.741333333333 秒短縮、約 81.52%。AWT 約 96.49%、AWWT 約 96.37%。TVT-MP は 582.922 秒から 125.581 秒へ 457.341 秒短縮、約 78.45%。AWT 約 95.81%、AWWT 約 95.82%。clearance=1 の参照 AWWT は FCFS 570.605509688679、TVT-MP 454.090301201753、AWT は FCFS 574.921333333333、TVT-MP 477.346。signalized は `[59,0,59,0]` の 459.049 秒、AWT 353.473、AWWT 348.7114914206239 から、`[59,59]` の 533.430 秒へ 74.381 秒・約 16.20% 悪化し、AWT も 74.381 秒悪化、AWWT は約 60.152 悪化する。これは clearance パラメータの同一変更ではない。

**設計思想。** TVT-MP は平均交通効率の向上だけを目的としない。高 VOT 車が優先される機会、限られた待ち時間の VOT 再配分、buyer の支払、seller への補償、平均効率と VOT 加重効率の区別が中心である。当初の予想は、平均交通効率は若干低下しうる一方、効用ベースの待ち時間 AWWT は改善しうる、というものであった。clearance=1 では FCFS の AWT 574.921 秒という非効率な基礎に対し、TVT-MP は AWT 477.346 秒、AWWT 454.090 であり、VOT 再配分に加え、詰まり方や方向切替連鎖を副次的に改善した可能性がある。平均効率と VOT 加重効率の改善が同時に現れた。clearance=0 では FCFS の AWT 20.180 秒で基礎が既に高効率、TVT-MP の AWT 20.005 秒、平均総旅行時間差 0.175 秒、AWWT は 20.719 から 18.972 へ約 8.43% 改善した。記録する解釈は次である。「clearance=0 では FCFS が既に高効率であり、TVT-MP による平均交通効率の追加改善余地はほぼ消失した。一方、AWWT は約 8.43% 改善した。この結果は、TVT-MP の中心機能が交通処理能力の増強だけではなく、限られた待ち時間を VOT に応じて再配分することにあるという設計思想と整合的である。」さらに「今回の単一 run では、平均効率をほぼ損なわず、VOT 加重待ち時間を改善した。」断定しないのは、TVT-MP が一般に平均効率を損なわないこと、AWWT 改善が VOT 選別だけであること、設計思想どおりの作動を証明したこと、clearance=1 の改善が TVT-MP だけに起因すること、他条件での再現である。安全な表現は、設計思想と整合的、設計思想を支持する探索結果、機序は VOT 層別・役割別・複数 seed で追加確認が必要、である。

**signalized の解釈。** `[59,59]` は all-red equivalent を除いても `[59,0,59,0]` より 74.381 秒悪化した。all-red を除けば必ず効率が上がる、とは言えない。追加空白 timestep を置かない点は類似しても、固定二位相と逐次処理は違う。大差はその制御構造差が現れた可能性がある。原因は確定しない。signalized 一般、最適固定信号、短 cycle、actuated、adaptive、Node 別 split や offset、他 network・他需要へ一般化しない。

**言えることと言えないこと。** 言えるのは、clearance=0 で FCFS と TVT-MP の絶対性能が大幅に改善したこと、FCFS clearance=0 が AWT 約 20.18 秒で既に高効率なこと、TVT-MP が平均総旅行時間と AWT でほぼ同等なこと、AWWT が約 8.43% 低いこと、平均効率をほぼ維持して VOT 加重効率を改善し設計思想と整合的なこと、signalized `[59,59]` が今回は大幅に遅いこと、類似の最小通過間隔条件でも固定二位相と逐次処理で大きな差が出たこと、である。言えないのは、clearance=0 の安全性と実装可能性、一般的優位、他 seed・network・新しい投入モデルでの再現、clearance だけが唯一原因であること、AWWT 改善が VOT 選別だけであること、因果、最終論文の主要推定値である。モデルは暫定的である。将来は車両投入を指数分布へ、OD のランダム性と恣意性耐性を改善し、BATCH を完成させ、複数条件・複数 seed で評価する予定である。今回は本格実験前の情報収集・仮説形成・設計支援である。

**50% 相補割当。** Pattern A runner は `run_tvt_mp_6x6_grid_3000_vehicle_clearance_1_common_seed_rng_nonparticipating_50_pattern_a.py`、Pattern B は `run_tvt_mp_6x6_grid_3000_vehicle_clearance_1_common_seed_rng_nonparticipating_50_pattern_b_complement.py`。clearance=1、3,000 台、1,500／1,500、candidate 上限 10、seed 0／42／1／3、同一 plan・OD・departure・true VOT、common-seed RNG。`random.Random(3).shuffle` の前半が Group A、後半が Group B。Pattern A は A が participating、B が nonparticipating。Pattern B はその逆。participating の declared VOT は true VOT、nonparticipating は None。固定するのは true VOT で、declared VOT は label に従う。hash は true VOT assignment `6b56e754fcc34d6b9b877389e184289db6fbc50dc6e752aa06a6107463a35932`、Group A shuffle-order `eea09bc60090845150f497f7ab244c6d7b47ae1e495a6fb3b515496f1ab23503`、Group B shuffle-order `796dfbfc7ee5bdd62d13035670aa5e6838b519ee16f5a52f26b48d90a3f4918e`、Group A plan-order `07d8cc591f62cbae4e4ca1e663481d10009c663b11d53326ce68375b568fa53d`、Group B plan-order `bcac57de76b618058faa857959831752e55ee29193c52648ee51f15477db84ef`、pair `2d0a8db67ab4b690c22a0b4a55ec41363d2b5d793b0bf0cd91652fe99163ca34`。事前監査は py_compile と static validation が成功、output 未存在、各 1,500、重複・欠落なし、全 3,000 被覆、plan と true VOT が一致、group と pair の hash が一致、A participating = B nonparticipating、逆も一致、全 3,000 台で label 反転、declared VOT は label に従い、failure count 0。事前監査時点では simulation 未実行、Git 操作なし。shuffle-order は分割手順、plan-order は集合と相補対応を確認する。評価対象は参加率 50% 固定の参加者構成感度、相補割当に対する network 結果、どの集合が参加するか、OD・departure・true VOT が結び付いた構成差である。OD だけ、departure だけ、VOT だけ、個車の独立因果、自発参加率の均衡、他 seed への一般化はできない。OD と departure だけを交換した実験とは書かない。

**現在地と次。** 以下は 2026-11-29 時点の記録である。clearance=0 三方式は完走・監査・独立再集計・条件監査が済み、文書化中である。Pattern A は別 Terminal で長時間 simulation 実行中、結果は未確認・未記録。Pattern B は未実行で、Pattern A の完走・監査後にだけ実行する。片方だけで比較を確定しない。80% は未着手。次の直接作業は Pattern A 完走後の事後監査である。その後、合格時だけ Pattern B、監査、補集合の再確認、2 pattern 比較、80% へ進むかの判断である。Pattern B 実行、80% runner、新しい clearance simulation、BATCH 改修、4 方式統合回帰の復活、Pattern A 結果の推測、clearance=0 の追加詳細分解は今行わない。branch は `feature/common-seed-rng-foundation`。利用者が示した最新 push 済み commit は `b1f60c6cde4c241cca5a2825e4d570496617331b`。新規 runner と今回の output は未 commit・未追跡。`research_scripts/route_choice_rng_diagnostic.py` と既存の大量未追跡物、`diagnostics/order_control.zip`、`g_0_0` には触れない。Git は利用者が行う。本節の作成では runner、production、output、CSV、JSON、Git を変更していない。**2026-12-01 追記:** 上の「Pattern A 実行中、Pattern B 未実行、80% 未着手」は歴史である。完走、監査契約、横断結果、解釈規則の最新正本は **§32.35**。進捗は **§21.9.36**。本節の clearance=0 比較と 50% 割当の hash は維持する。

**検索語:** 共通seed RNG後clearance 0、FCFS clearance 0、TVT-MP clearance 0、signalized UXsim 59 59、方向変更後次timestep通過、追加clearanceなし、類似最小通過間隔、固定二位相、逐次処理、平均総旅行時間125.756秒、平均総旅行時間125.581秒、AWT 20.180秒、AWT 20.005秒、AWWT 20.718790788876102、AWWT 18.971887076820874、AWWT 8.43%改善、平均効率ほぼ同等、VOT加重効率、TVT-MP設計思想、平均効率をほぼ維持、待ち時間再配分、signalized 533.430秒、signalized 59 59悪化、all-redなし、signalized一般へ一般化しない、clearance 0安全性未証明、暫定モデル、指数分布投入予定、ODランダム性改善予定、50%相補割当、Pattern A、Pattern B complement、Group A、Group B、shuffle順hash、plan順hash、true VOT固定、declared VOT label依存、全3000台label反転、参加者構成感度、個車因果効果ではない、Pattern A実行中、Pattern B未実行、80%未着手

## 32.35 clearance=1 参加率系列の確定設計、監査契約、横断結果、解釈規則（2026-12-01）

本節は、共通 seed／RNG 後の clearance=1 で、FCFS、TVT-MP nonparticipating 20%、50% Pattern A、50% Pattern B complement、80% complement-of-20 を、同一 Vehicle plan 上の正式系列として固定する。50% の割当手順と hash の数値は **§32.34** に既にある。本節は、その後の完走、監査、補集合の確定、横断比較、および以後の分析で守る解釈規則である。**§32.34** の「Pattern A 実行中、Pattern B 未実行、80% 未着手」は 2026-11-29 時点の歴史であり、現在の未実行を意味しない。clearance=0 の三方式比較は **§32.34** のまま有効である。transaction 2,465 は clearance=0 の TVT-MP であり、本節の clearance=1・20% の 4,233 と混同しない。進捗の再開地点は `ORDER_EXCHANGE_PROGRESS_4.md` **§21.9.36**。暫定モデルの単一 seed であり、最終論文値ではない。

**共通条件。** 6×6、3,000 台、departure T=0..999、traffic seed 0、demand seed 42、VOT seed 1、nonparticipation seed 3、clearance timesteps 1、candidate Visit 上限 10、baseline horizon 30、hard deterministic mode False、common-seed RNG、full completion と traffic clearance を必須とする。Vehicle 名、OD、departure、true VOT、vehicle plan は系列内で固定する。vehicle plan hash は `0b1fc2d2b084c3c5ce94d0ec0c476de4b2c60d40543f58f789dd644d1e3d71d9`、true VOT assignment hash は `6b56e754fcc34d6b9b877389e184289db6fbc50dc6e752aa06a6107463a35932`。平均 OD 最小自由流は 105.576 秒で、全体の平均総旅行時間の差は AWT の差と一致する。FCFS の保存 `final_world_t=5000` は TVT-MP の清空停止時刻と直接比較しない。交通の終わりは最終 actual arrival を使う。hard deterministic mode False は runner の World 構築契約である。80% の manifest にはその保存欄がない。保存済み事実と構築契約を分けて読む。

**正式系列。** FCFS は `research_outputs/trial/fcfs_6x6_grid_3000_vehicle_clearance_1_common_seed_rng_departure_999_seed_0_demand_seed_42_vot_seed_1_cohort_seed_3`。20% は `research_scripts/run_tvt_mp_6x6_grid_3000_vehicle_clearance_1_common_seed_rng.py` と、同名の `research_outputs/trial/` directory。50% Pattern A と Pattern B の runner 名は **§32.34** のとおり。Pattern B の正式 output は scenario 名末尾 `_pattern_b_complement_audit_fix_rerun` の directory である。初回の `_pattern_b_complement` directory は失敗証跡として残し、正式結果には使わない。80% runner は `research_scripts/run_tvt_mp_6x6_grid_3000_vehicle_clearance_1_common_seed_rng_nonparticipating_80_complement_of_20.py`。80% output は scenario 名 `tvt_mp_6x6_grid_3000_vehicle_clearance_1_common_seed_rng_departure_999_seed_0_demand_seed_42_vot_seed_1_nonparticipation_seed_3_nonparticipating_80_complement_of_20` の directory である。

**50% 相補設計。** `random.Random(3).shuffle` の前半 1,500 が Group A、後半 1,500 が Group B である。`sample` は使わない。Pattern A は Group A が participating、Group B が nonparticipating。Pattern B はその逆である。全 3,000 台で label は反転する。plan、OD、departure、true VOT は固定し、declared VOT だけが各 pattern の label に従う。participating の declared VOT は true VOT、nonparticipating は空である。shuffle-order、plan-order、pair hash は **§32.34** の値を維持する。これは参加率 50% を固定した参加者構成の感度である。個車の参加因果、OD だけ、departure だけ、VOT だけの効果ではない。

**20%／80% 相補設計。** 20% は participating 2,400、nonparticipating 600 である。割当は `random.Random(3).sample(plan_names, 600)` を集合化し、plan 順へ戻す。80% は、その 600 台を participating、残る 2,400 台を nonparticipating にする。新たに `sample(..., 2400)` は行わない。20% の nonparticipating 600 台が 80% の participating 600 台、20% の participating 2,400 台が 80% の nonparticipating 2,400 台である。全 3,000 台で label は反転し、欠落と重複はない。true VOT は固定、declared VOT は各 run の label に従う。name hash は、20% nonparticipating = 80% participating が `d03652284a7e07af117c0c60b77b627a52d2185c4cd316a7506710f0680d2529`、20% participating = 80% nonparticipating が `79866a40a53f065634d7766b6c944a3083e19cad5558f0b1c4a1306bbabb9481` である。80% participation assignment は `7bfb9f569a493e3df5502db6111a8c0f6b13650bf5c54ed322195198f0610d50`。complementary 20/80 pair は `5b6be7a318532efa54f07090fa75ce86193eddf767e12ed3f460766dc218c5ad` である。pair hash の入力は experiment family、vehicle plan、true VOT、base 20% の二つの name hash、seed 3、counts 600／2,400 であり、80% 固有の反転後 label は入れない。保存値と CSV 再計算は一致した。この比較は同じ固定 Vehicle 集合の比較であるが、残り全員の label も反転し network 全体が変わる。個車の独立な参加因果効果とは表現しない。

**正式受入れ。** 20%、50% A、50% B の audit-fix rerun、80% は、いずれも正式結果として受け入れる。共通して exit 0、full completion True、traffic clearance True、全車 state=end、Link 残車 0、FIFO violation 0、audit CSV validation passed、formal output success、waiting-time の独立再計算が保存値と 1e-9 以内である。20% の final World.T は 2022、最終 actual arrival は 2020、transaction 4,233、Visit 11,691、buyer 4,966、seller 6,068、nonparticipating Visit 657 である。50% A は final World.T 2237、最終 actual arrival 2235、transaction 2,419、Visit 6,747、buyer 2,663、seller 3,085、nonparticipating Visit 999 である。50% B の正式 rerun は final World.T 2028、最終 actual arrival 2026、transaction 2,290、Visit 6,288、buyer 2,501、seller 2,875、nonparticipating Visit 912 である。80% は final World.T 2401、evaluation end 2400、final actual passage timestep 2044、最終 actual arrival 2399、transaction 490、Visit 1,316、buyer 511、seller 534、nonparticipating Visit 271、same-inlink max party 2 である。経済恒等 `surplus = total_G - total_R` は、80% で sum(G) 2134.0276310337017、sum(R) 368.80932605653624、sum(surplus) 1765.2183049771688、行残差 0、合計残差約 3.41e-12 である。buyer 公式支払合計と seller 公式補償合計の別定義は、未確認のまま本節へ追加しない。

**50% B 初回 run と audit-fix。** 初回 directory は scenario 名末尾 `_pattern_b_complement` であり、証跡として残す。simulation 自体は完走した。停止は、nonparticipating Visit `veh_1551:6` の candidate passage が horizon 30 内で未観測のまま、旧 runner 監査が production の正式な None を拒否したためである。exit 1。production の値落ちでも、CSV 変換で整数が消えたのでもない。research と audit の candidate passage はどちらも空欄で、predicted status は `unobserved_at_horizon`、actual は `actual_passage_observed`、同じ candidate の buyer と seller は candidate passage を持っていた。初回の 7 交通 CSV と audit-fix rerun の対応 7 CSV は、scenario 名を除いて不一致セル 0 である。監査修正は交通結果を変えていない。正式結果は audit-fix rerun である。固定 Vehicle や row 5192 だけの特例は置かない。

**unobserved_at_horizon 監査契約。** candidate passage の空欄を受け入れるのは、次をすべて満たすときだけである。research と audit の双方で candidate passage が空、predicted status が双方 `unobserved_at_horizon`、role が nonparticipating、baseline の arrival と passage がある、actual の arrival と passage がある、actual status が `actual_passage_observed`、candidate identity と transaction identity がある、同じ candidate の buyer と seller の candidate passage が解決済み、research と audit が一致する。このときだけ正式許容とし、件数、role、Visit key を summary と manifest へ保存する。buyer または seller の空欄、observed なのに空、未知 status、unobserved なのに整数がある、identity の欠落、baseline または actual の欠落は RuntimeError のままである。horizon 未観測件数は、20% が 0、50% A が 0、50% B が 1 で nonparticipating `veh_1551:6`、80% が 0 である。20% と 50% A の run summary には、後から追加したこの集計行がない。Visit CSV で 0 件であることを確認した。次の概念は別であり、一つの「未観測」にまとめない。candidate の `unobserved_at_horizon`、actual passage unobserved、buyer unevaluated、seller unevaluated、rank difference unavailable、nonparticipating candidate unpredictable、ex-post infeasible である。80% では、horizon 未観測以外のこれらの件数も 0 であり、ex-post infeasible だけが 21 件である。

**ex-ante、ex-post、満足度。** ex-ante の economically feasible は、取引形成時の予測値で、総 buyer 価値が総 seller 必要補償を満たすことである。ex-post feasible／infeasible は、実績通過時刻で取引全体を再評価したときの、buyer 側時間短縮価値合計と seller 側必要補償合計の関係である。buyer satisfaction は、その buyer の実現時間価値と支払額の関係である。seller satisfaction は、その seller の補償額と実現遅延損失の関係である。ex-post infeasible を、個々の buyer または seller の不満足件数とは書かない。監査上 `economically_feasible=False` は、20%、50% A、50% B、80% のいずれも 0 である。ex-post infeasible は別に、20% が 210／4,233 = 4.961%、50% A が 105／2,419 = 4.341%、50% B が 101／2,290 = 4.410%、80% が 21／490 = 4.286% である。

**waiting-time の分析規則。** AWT は `sum(od_based_waiting_time_s) / vehicle_count` である。AWWT は `sum(true_vot_per_second × od_based_waiting_time_s) / vehicle_count` であり、保存列 `weighted_od_based_waiting_time` の合計を vehicle_count で割った値と一致する。Route-Conditional AWWT は `sum(weighted_route_conditional_waiting_time) / vehicle_count`、VOT 加重平均 detour は `sum(weighted_detour_time) / vehicle_count` である。分母は Vehicle 数である。全体は 3,000、50% の cohort は 1,500、20%／80% の固定 600 台は 600、固定 2,400 台は 2,400 である。VOT の合計では除算しない。AWWT−AWT は `sum((VOT−1)×waiting) / vehicle_count` である。VOT 平均がほぼ 1 でも、VOT と waiting の対応で gap は大きく正にも負にもなる。AWWT の分子は、少数の高 VOT かつ長い待ちの車に強く寄る。全体平均だけで評価しない。併記する最小セットは、AWT、AWWT、AWWT−AWT、VOT 上位 10 台、`(VOT−1)×waiting` の寄与上位 10 台、上位 3 台と上位 10 台を除いた記述的 gap、正負寄与の合計、固定 Vehicle 集合の比較である。上位を除いた gap は記述であり、その車を除いた反事実の再 simulation ではない。

**条件付き局所効果。** `baseline_minus_actual_passage_seconds` は FCFS との差ではない。baseline は、その意思決定時点までの過去の TVT-MP 取引、確定順位、交通状態をすでに含む条件付き baseline である。保存値は、今回の取引をしない条件付き baseline と、今回の取引を行った actual または candidate との、限界的な局所差である。区別するのは、今回の取引の条件付き限界局所効果、TVT-MP 環境全体での個車の FCFS 差、TVT-MP の全体平均の FCFS 差、である。局所の限界便益が正でも、最終旅行が FCFS より短いとは限らない。

**Pattern A の高寄与 10 台。** この 10 台の buyer Visit の `baseline_minus_actual_passage_seconds` 合計は +136 秒、seller は −1 秒である。seller の −1 秒は局所遅延 1 秒、buyer と seller を合わせた局所純効果は +135 秒である。同じ 10 台の FCFS 比の最終 waiting 悪化合計は 1,567 秒で、内訳は route-conditional waiting 1,399 秒と detour 168 秒である。10 台すべてで Pattern A と FCFS の物理 route は異なる。Pattern B で同じ 10 台は nonparticipating になり、合計では FCFS より 858 秒短い。ただし 10 台中 4 台は FCFS より長いままである。A と B の waiting 差は、A が合計 2,425 秒長い。正規化した物理 route は、A と FCFS が 10／10、B と FCFS が 10／10、A と B が 9／10 で異なる。同じなのは `veh_1781` だけである。これは個車の参加因果効果ではない。network の参加集合全体が反転している。

**横断結果。** 小さいほど待ちと旅行時間が短い。FCFS の平均総旅行時間は 680.497333 秒、AWT は 574.921333 秒、AWWT は 570.605510 である。

| 条件 | participating | nonparticipating | 平均旅行時間 | AWT | AWWT | AWWT−AWT | transaction | transaction／参加車 | horizon未観測 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 20% | 2,400 | 600 | 582.922 | 477.346 | 454.090301 | −23.255699 | 4,233 | 1.76375 | 0 |
| 50%A | 1,500 | 1,500 | 652.408333 | 546.832333 | 543.946452 | −2.885881 | 2,419 | 1.612667 | 0 |
| 50%B | 1,500 | 1,500 | 622.972333 | 517.396333 | 501.570544 | −15.825789 | 2,290 | 1.526667 | 1 |
| 80% | 600 | 2,400 | 685.789 | 580.213 | 581.837105 | +1.624105 | 490 | 0.816667 | 0 |

性能順は `20% < 50% B < 50% A < FCFS < 80%` である。50% B は 50% A より平均旅行時間が 29.436 秒短い。同じ 50% でも参加者構成の感度はこの幅がある。80% は 50% A より 33.381 秒、50% B より 62.817 秒長い。80% は 50% の帯の外側にある。80% 対 FCFS は、平均旅行時間と AWT が 5.292 秒長く、AWWT が 11.232 長い。この seed の 80% 全体には、FCFS 比の短縮がない。20%、50% A、50% B の全体平均は FCFS より短い。

**50% の AWWT−AWT。** Group A は、Pattern A で participating のとき gap 約 +26.786、Pattern B で nonparticipating のとき約 +20.848 であり、どちらも AWWT > AWT である。Group B は、Pattern A で nonparticipating のとき約 −32.558、Pattern B で participating のとき約 −52.499 であり、どちらも AWWT < AWT である。符号は参加 label だけではなく Group 構成に強く対応する。Group A の正の gap は、寄与上位 3 台を除くと、参加でも非参加でも負へ反転する。単一 seed であり一般化しない。

**固定 600 台。** 20% では nonparticipating、80% では participating である。true VOT 合計は 589.039306835415、平均は 0.981732178059025 である。80% の AWT は FCFS より 8.873 秒長い。80% の AWWT は FCFS より 11.660 短い。20% の非参加時と比べ、80% の参加時の AWT は 97.143 秒長い。OD 待ちが 20% より短いのは 172 台、同じ 1 台、長いのは 427 台である。正規化 route の一致は、80% と 20% が 225／600、80% と FCFS が 252／600 である。AWT は FCFS より悪く、AWWT は FCFS より良い、という並存は、この 600 台の中の VOT 加重が平均待ちと違う方向を向いていることを示す。参加だけを動かした因果ではない。

**固定 2,400 台。** 20% では participating、80% では nonparticipating である。true VOT 合計は 2390.969146359554、平均は 0.9962371443164809 である。20% の AWT は FCFS より約 99.902 秒短い。80% の AWT は FCFS より約 4.396 秒長い。20% と 80% の AWT 差は、80% が 104.298 秒長い。20% network の全体短縮は、この 2,400 台が FCFS より短いことに大きく対応する。同じ車が 80% network で nonparticipating になると、その FCFS 比短縮は消える。正規化 route が 20% と一致するのは 878／2,400 である。gap の符号も変わる。20% participating では AWWT−AWT が −16.339、80% nonparticipating では +19.362 である。正の台数 522 と負の台数 1,877 は両状態で同じであり、符号の台数はほぼ VOT が 1 を超えるかに対応する。net の符号が変わるのは、waiting の大きさが変わり、正の寄与合計の増え方が負の寄与の絶対値の増え方より大きいためである。

**取引密度。** participating は 2,400 から 600 で 75% 減である。transaction は 4,233 から 490 で 88.424% 減である。transaction／参加車は 1.76375 から 0.816667 で 53.697% 減である。取引経験率は 2,372／2,400 = 98.833% から 483／600 = 80.500% へ下がる。取引なしの参加車は 28 台から 117 台へ増える。20% の内訳は buyer のみ 356、seller のみ 447、両方 1,569、なし 28 である。80% の内訳は buyer のみ 163、seller のみ 166、両方 154、なし 117 である。50% の transaction／参加車は A が 1.612667、B が 1.526667 であり、80% の 0.816667 はどちらよりも低い。参加車数に比例する以上に、参加車あたりの取引は薄い。以後の密度指標は、transaction／参加車、buyer Visit／参加車、seller Visit／参加車、取引経験率、取引なし参加車率を分けて残す。

**80% の AWWT。** 全体は AWT 580.213、AWWT 581.837105、gap +1.624105 である。participating 600 の gap は −69.327399、nonparticipating 2,400 の gap は +19.361981 である。全体の正の gap を作るのは固定 2,400 台の側である。その寄与上位 3 台を除くと、全体 gap は −31.444 になる。上位 10 台を除くと −67.518 になる。広い層が一様に AWWT > AWT なのではない。2,400 台自身の gap も、上位 3 台を除くと −21.974、上位 10 台を除くと −67.065 である。寄与上位は `veh_2017`、`veh_2975`、`veh_1503` から始まり、10 台合計は 207425.622 で、正寄与全体の 25.735% であるが、net の 46468.755 より大きい。

**参加 600 台の VOT 上位 10 台。** 車名は両状態で `veh_860`、`veh_2998`、`veh_1595`、`veh_1361`、`veh_978`、`veh_2600`、`veh_30`、`veh_1771`、`veh_1110`、`veh_1165` である。平均 waiting は、FCFS が 522.4 秒、20% で nonparticipating のとき 408.7 秒、80% で participating のとき 393.1 秒である。80% 参加時は FCFS より平均 129.3 秒短く、20% 非参加時より平均 15.6 秒短い。FCFS 比は改善 7、悪化 3、同じ 0 である。20% 比は改善 5、悪化 5、同じ 0 である。JSON として正規化した物理 route は、80% と FCFS が 3／10、80% と 20% が 3／10 である。FCFS と一致するのは `veh_860`、`veh_1361`、`veh_30` である。空白を残した文字列のまま FCFS と比べると 0／10 に見える。これは JSON の空白差であり、link 列の差ではない。正本の route 一致は正規化後である。差は交差点の局所 passage だけではなく、network 全体の route と混雑を含む。`veh_860` は VOT 93.835 で最大寄与であるが、80% の waiting 192 秒は FCFS の 184 秒より 8 秒長い。上位 10 台の平均が短いことと、最高 VOT の 1 台が短いことは同じではない。

**この seed で読める対比。** 80% では、network 全体、非参加 2,400 台の単純平均、参加 600 台の単純平均 AWT は、いずれも FCFS 比の時間短縮を持たない。参加 600 台の AWWT は FCFS より 11.660 短い。その内部では、VOT 上位 10 台の平均 waiting が FCFS より 129.3 秒短い。平均時間便益が消えても、参加車内部の高い VOT への配分が残って見える、という対比である。フリーライディングの価値が弱まる一方、最高 VOT 層が参加する価値は一定程度残る、という読みは仮説である。参加料金の上限でも、純粋な参加因果でもない。

**仮説として残すこと。** 確定結論にしない。少数の非参加車は、TVT-MP の全体改善へ便乗できる可能性がある。非参加率が 80% になると市場が薄くなり、非参加車自身も FCFS 比の便益を失う可能性がある。非参加率の上昇とともにフリーライディングの価値が低下し、消える可能性がある。同時に、参加車全体の平均時間便益も消える。ただし参加車内部の最高 VOT 層への配分便益は残る可能性がある。混雑については、低混雑では交換できる便益自体が小さく、中程度の混雑では局所の順位交換が有効になり得て、強い混雑では小さな局所差が route、queue、下流状態を大きく分岐させ、最終旅行の便益を保持しにくい可能性がある。clearance=0 では FCFS が既に高効率で、TVT-MP の平均効率の追加余地がほぼ消え、AWWT は改善した、という **§32.34** の探索結果と並べて読む。強い渋滞では BATCH が有効だという構想は将来仮説である。本結果だけで BATCH の優位は断定しない。

**断定しないこと。** 参加率 80% 非参加の一般的効果、個車の参加因果効果、Group 差が VOT だけ、OD だけ、または departure だけによること、自発参加率の均衡、フリーライダー均衡、他 seed への一般化、TVT-MP の一般的な有効性または無効性、BATCH の優位性、最適参加率、20%／50%／80% から連続反応曲線が確定したこと、参加料金の上限、である。50% は同じ share でも 29.436 秒違う。80% はその帯の外にある。share に沿った一方向の並びは、この seed のこの 5 本について言える範囲である。

**現在地。** 実装、runner、監査契約、simulation output は、本節の執筆時点で未 commit、未 push である。文書反映のあと、差分確認、runner と文書の py_compile と static validation、既存 output の保全確認、commit 対象の確認が残る。Git 操作は利用者の Terminal で行う。Cursor は Git 操作をしない。次回は、文書差分の確認、py_compile と static validation、output 保全、commit 対象確認、利用者 Terminal での commit、commit 後確認、別指示での push、のあと次の研究作業を決める。本節の作成では production、runner、output、CSV、JSON、他文書、Git index を変更していない。

**検索語:** clearance=1参加率系列、nonparticipating 20%、50% Pattern A、50% Pattern B complement、80% complement-of-20、完全補集合、sample 2400なし、transaction 4233、transaction 2465はclearance=0、4.961%、4.341%、4.410%、4.286%、unobserved_at_horizon、veh_1551:6、audit-fix rerun、candidate passage空欄の正式許容、buyer seller空欄は拒否、economically feasible、ex-post infeasible、buyer satisfaction、seller satisfaction、AWT、AWWT、vehicle_countで除算、VOT合計で除算しない、AWWT−AWT、上位3台、上位10台、条件付きbaseline、baseline_minus_actual_passage_seconds、局所純効果135秒、FCFS比1567秒、20% < 50%B < 50%A < FCFS < 80%、80%対FCFS 5.292秒悪化、固定600台、固定2400台、97.143秒、99.902秒、104.298秒、取引密度、98.833%、80.500%、取引なし28から117、全体gap +1.624105、上位3台除外で−31.444、VOT上位10台、FCFS 522.4秒、80% 393.1秒、正規化route 3/10、フリーライディング仮説、参加密度、強い混雑、BATCH優位を断定しない、最適参加率未確定、連続反応曲線未確定、単一seed

## 32.36 2,000台 clearance=1 Top1%分析、悪化6台、route_conditional最小旅行時間、traffic seed反復（2026-12-02）

本節は、6×6・**2,000 台**・nonparticipating **20%**（400／1,600）・**clearance timesteps 1**・**traffic seed 0**・demand seed 42・VOT seed 1・nonparticipation seed 3・departure T=0..999 における、participating の **VOT Top 1%** 事後分析、3,000 台 Top 1% との**方向性**比較、局所正・最終悪化 6 台の分解、および production 指標 `route_conditional_minimum_trip_time_s` の定義確認を記録する。さらに **traffic seed 0〜4** の反復 runner 準備と現在地を記す。単一 seed（現状 seed 0）の観察であり、混雑度・需要の因果効果ではない。3,000 台の数値正本は **§32.32.7〜§32.32.8** のまま維持する。本節の作成では production、runner（seed 0 既存を除く新規 8 本は別作業で追加済みだが本節では再実行しない）、formal trial output、analysis output、Git を変更していない。

### 32.36.1 共通条件と正式データ源

**正式 trial（traffic seed 0）。** FCFS は `research_outputs/trial/fcfs_6x6_grid_2000_vehicle_clearance_1_common_seed_rng_departure_999_seed_0_demand_seed_42_vot_seed_1_cohort_seed_3`。TVT-MP は `research_outputs/trial/tvt_mp_6x6_grid_2000_vehicle_clearance_1_common_seed_rng_departure_999_seed_0_demand_seed_42_vot_seed_1_nonparticipation_seed_3`。runner は `research_scripts/run_fcfs_6x6_grid_2000_vehicle_clearance_1_common_seed_rng.py` と `research_scripts/run_tvt_mp_6x6_grid_2000_vehicle_clearance_1_common_seed_rng.py` である。Vehicle plan、OD、departure、true VOT、参加 1,600／非参加 400 は demand seed 42、VOT seed 1、nonparticipation seed 3 で固定する。**traffic seed** は `World.random_seed`（FCFS は `RANDOM_SEED`、TVT-MP は `TRAFFIC_SEED`）のみが経路選択などシミュレーション乱数に入る。

**分析スクリプト（読取り参照のみ）。** Top 1% 集計・2k/3k 比較は `research_scripts/analyze_fcfs_tvt_mp_2000_vs_3000_high_vot_top_1_percent.py`、混雑スクリーニングは `research_scripts/analyze_fcfs_tvt_mp_2000_vehicle_clearance_1_congestion_screening.py`、局所正・最終悪化 6 台は `research_scripts/analyze_tvt_mp_2000_top1_local_positive_final_worsened_causes.py` である。出力はそれぞれ `research_outputs/analysis/` 配下の対応 directory である。本節はそれらの数値を研究記録へ転記する。

**Top 1% 選定規則（2,000 台）。** **participating のみ**を母集団とする。`true_vot_per_second` について `numpy.percentile(..., 99)` を閾値とし、閾値以上の全車を包含する（同値タイは全員含む）。2,000 台 seed 0 では **N = 16**、閾値は分析出力 `vot_top_group_comparison.csv` に記録される。これは 3,000 台公式分析の Top 1%（N = 24）とは**集合が一致しない**。

### 32.36.2 2,000 台 traffic seed 0・Top 1%（N = 16）

| 項目 | 値 |
|---|---:|
| N | 16 |
| FCFS 平均総旅行時間 | 224.75 s |
| TVT-MP 平均総旅行時間 | 189.1875 s |
| 平均最終短縮（FCFS − TVT） | 35.5625 s |
| 最終短縮の中央値 | 8.0 s |
| 改善／不変／悪化 | 9／1／6 |
| buyer 経験率 | 100% |
| seller 経験率 | 0% |
| buyer-only | 16 |
| 平均局所短縮（条件付き baseline 差） | 13.0625 s |
| 局所正 | 16／16 |
| 局所・最終符号一致 | 9／16 |
| 局所正・最終悪化 | 6／16 |
| 平均支払 | 8.731208685408 円 |
| 平均正味受取 | −8.731208685408 円 |
| 同経路（route audit 比較） | 7 |
| 異経路 | 9 |

**読み方。** 2,000 台・中程度の混雑においても、Top 1% 16 台は全車 buyer 側取引経験であり、局所短縮は全員正である。一方、局所正でも最終旅行が FCFS より悪化するのが 6／16 台あり、局所・最終符号一致は 9／16 にとどまる。**「中混雑の 2,000 台では局所短縮が総旅行時間へより素直に残る」**とは、この seed 0 単発では確認できなかった。ただし **単一 seed の方向性確認**であり、需要 2,000 台と 3,000 台の混雑度差の因果効果とは書かない。FCFS と TVT-MP で乱数消費順が異なることによる **seed 交絡**の可能性は **§32.17** 以降の整理どおり残る。

### 32.36.3 3,000 台 Top 1%（N = 24）との方向性比較

**条件。** 3,000 台・20% nonparticipating・clearance=1・traffic seed 0。正本数値は **§32.32.7**。分析は同一スクリプト `analyze_fcfs_tvt_mp_2000_vs_3000_high_vot_top_1_percent.py` による。

| 項目 | 3,000 台 Top 1% |
|---|---:|
| N | 24 |
| 平均最終短縮 | 129.375 s |
| 中央値 | 38.5 s |
| 改善／悪化 | 19／5 |
| buyer 経験率 | 100% |
| seller 経験率 | 20.8%（5 台） |
| 局所・最終符号一致 | 19／24 |

**比較の制約。** 2k と 3k で **Top 1% の車両集合は一致しない**（母集団サイズ、VOT 分布、パーセンタイル閾値が異なる）。したがって平均最終短縮や悪化台数の差から **混雑度の因果効果**を主張しない。記録できるのは、同一選定規則・同一 seed 契約のもとで、3k 側がより大きな平均最終短縮とより高い局所・最終符号一致率を示した**方向性**のみである。

### 32.36.4 Top 1%・局所正・最終悪化 6 台（traffic seed 0）

**抽出条件。** participating Top 1% のうち、局所短縮 > 0 かつ最終短縮（FCFS 比）< 0。

**対象車両。** `veh_273`、`veh_1947`、`veh_1503`、`veh_1823`、`veh_1705`、`veh_1274`。

**監査・取引可能性。** 6 台とも、TVT-MP 正式出力において **unobserved_at_horizon = 0**、**ex-post infeasible = 0**（当該 run の transaction／Visit 監査上、horizon 未観測や ex-post 不可として分類された件に該当しない）。

**待ち時間分解（方式間差分）。** 各車について、FCFS と TVT-MP の正式 `network_wide_waiting_time_vehicles.csv` を用いる。**route_conditional_minimum_trip_time_s の差 = 0**、**detour_time_s の差 = 0**、最終悪化量は **od_based_waiting_time_s（≈ route-conditional waiting）の増分と一致**する。すなわち、この 6 台では観測された悪化は **waiting 増加として記録された**。

**経路。** 6 台のうち FCFS と TVT で **route_audit_identity が一致しない**のが 4 台ある。悪化の説明に用いた分解上、**route_conditional_minimum の方式間差は 0** であるが、これは **経路変更が悪化原因ではない**という意味ではない（後述 **§32.36.5**）。

**因果機序の未確定。** 現行 formal output には **FCFS と TVT の対応 Link 通過時系列**（queue 長、通過順、逐次 arrival）が保存されていない。したがって次は **特定不能**として記録する。

- queue のどこで待ちが増えたか
- 順位・clearance 通過順の変化
- 経路変更そのものが下流 waiting を変えたか
- 早着・合流による混雑流入

**将来必要な trace。** Visit／transaction と整合する **Node または Link 単位の arrival 時系列**、可能なら FCFS 並行 World との **同一 physical route key 上の waiting 積算**、route 分岐時点の **traffic 状態スナップショット**。診断 runner を増やす場合は既存 formal output を上書きしない別 directory とする。

### 32.36.5 `route_conditional_minimum_trip_time_s` の production 定義

**正本コード。** `uxsim/network_wide_waiting_time_evaluation.py`。モジュール冒頭および `VehicleWaitingTimeRecord` 組み立て（`evaluate_network_wide_waiting_time`）が正とする。

**意味。** **当該 run・当該方式**において、その車が **実際に走行した link 列**を、待ちなし・単車・無干渉の **reference replay** したときの旅行時間（`reference_minimum_trip_timesteps × DELTAT`）。`route_conditional_minimum_trip_time_s` プロパティは内部 `minimum_trip_time_s` と同一である。

**これは次ではない。**

- **route identity 判定**（link 名列の一致は `route_audit_identity` 等で別途行う）
- **OD 間理論最短自由流**（それは `od_minimum_free_flow_trip_time_s` と OD reference replay）
- **FCFS と TVT の経路を直接比較する横断指標**（各方式ごとに実走行ルート条件の reference が別々に計算される）

**恒等関係（各 run 内）。** `od_based_waiting = route_conditional_waiting + detour`。**detour = route_conditional_minimum − od_minimum**。両方式で detour が 0 なら、その run 内では実走行ルート reference が OD 最短 reference と同長である。

**悪化 6 台への含意。** 方式間で **route_conditional_minimum の差が 0** であることは、**最終悪化の数値分解上、自由流 reference 差は寄与しない**ことを示す。**ただし** FCFS と TVT で link 列が異なることがあり得るにもかかわらず reference 秒数が一致しうる（`physical_route_key` は link 名を含まない、同一 length／u 列の別名経路など）。**「経路変更が悪化原因ではない」**とは結論しない。経路変更は **waiting・queue・下流状態**を変え得るが、その効果は **od_based_waiting** に残り、reference 最小旅行時間差には現れない場合がある。

### 32.36.6 traffic seed 0〜4 反復（2,000 台）

**固定。** vehicle_count = 2000、clearance = 1、demand_seed = 42、vot_seed = 1、nonparticipation_seed = 3、network、TVT-MP 設定一式、departure T=0..999。

**変更。** **traffic seed のみ**（0、1、2、3、4）。

**目的。** Top 1% 車両が FCFS 比で改善する傾向が、**traffic 変動**（経路選択乱数の反復）下でも再現されるかを見る。単一 seed 0 の Top 1% 結果の頑健性確認であり、30 反復本番の代替ではない。

**runner（既存 seed 0 は変更なし）。** seed 1〜4 用に FCFS・TVT-MP 各 4 本、計 8 本の別ファイル runner を追加済み（`run_*_2000_vehicle_clearance_1_common_seed_rng_traffic_seed_{1..4}.py`）。scenario 名は `departure_999_seed_{k}_...`、出力は `research_outputs/trial/<SCENARIO_NAME>/`。既存 seed 0 directory は `_refuse_existing_output_directory` により上書きしない。

**現在地（2026-12-02）。** **traffic seed 1 の FCFS 完了**。**TVT-MP traffic seed 1 は実行開始段階**（利用者 Terminal 上の進行状況。本節では simulation を実行していない）。

**推奨ペア順。** 各 k について FCFS seed k → TVT-MP seed k。vehicle plan は traffic seed に依らず同一（demand 固定）。

### 32.36.7 断定しないことと次の研究作業

**断定しないこと。** 2,000 台が 3,000 台より Top 1% で「良い」混雑条件であること、6 台悪化の単一物理原因、route_conditional_minimum 一致が経路同値を意味すること、traffic seed 1 台の結果の一般化、参加率 20% の因果。

**次の研究作業。** traffic seed 1〜4 の TVT-MP 完走と FCFS ペア完走、5 seed 横断の Top 1% 再集計（新規 analysis スクリプトは別判断）、必要なら Link 時系列 trace の設計。**Git commit／push は利用者 Terminal**。

**検索語:** 2000台、20% nonparticipating、clearance=1、traffic seed 0、Top 1% N=16、平均最終短縮35.5625、局所正16、局所正最終悪化6、veh_273、route_conditional_minimum、reference replay、detour 0、waiting増加、3k Top 1% N=24、129.375、集合不一致、混雑度因果ではない、traffic seed 1〜4、runner traffic_seed、§32.36

## 32.37 route-choice RNG：未コミット保留 route_choice_rng_diagnostic.py（2026-12-03）

本節は、`research_scripts/route_choice_rng_diagnostic.py` の **未コミット・保留**中の作業ツリー変更について、将来の route-choice RNG 系再調査で同じ確認を繰り返さないための記録である。本節の執筆では production、research script、test、Git（commit／push／reset）、runner、formal output を変更していない。

### 未コミットファイル route_choice_rng_diagnostic.py の保留判断（2026-12-03）

**調査対象。** `research_scripts/route_choice_rng_diagnostic.py` の未コミット差分。

**確認時点の git diff stat（利用者調査）。** **301 additions**、**11 deletions**。

**確認結果（実装差分の性質）。** 単なるコメント追加ではない。少なくとも次を含む **実装変更**である。

- `target_vehicle_names`（特定車両のみ route-choice draw を記録するフィルタ）
- `maximum_recorded_events`（記録件数上限、超過時 `RuntimeError`）
- `route_choice_diagnostic_filter_summary`（フィルタ設定の要約）

**関連 runner（読取り参照）。**

- `research_scripts/run_route_choice_rng_diagnostic_target_filter_invariance.py`
- `research_scripts/run_fcfs_6x6_grid_3000_vehicle_buyer_only_worsened_17_route_choice_rng_diagnostic.py`
- `research_scripts/run_tvt_mp_6x6_grid_3000_vehicle_buyer_only_worsened_17_route_choice_rng_diagnostic.py`

**内容からの分類（確定ではなく高い可能性）。** **buyer_only_worsened_17** 系 **route-choice RNG 診断**における、**対象車両限定記録（target filter）** 機能の拡張である可能性が高い。invariance 用の `run_route_choice_rng_diagnostic_target_filter_invariance.py` は、このフィルタが観測結果・件数上限を壊さないことを確認する位置づけと読める。

**追跡済みファイルの git 履歴（利用者確認）。**

```
git log --follow -- research_scripts/route_choice_rng_diagnostic.py
```

最終コミット（当該ファイル）: **`4bc431932ed5158f386be7c0a5bbf8b1fafd3e55`**

コミットメッセージ: `implement and document route-choice RNG diagnostics without seed changes and verify observation preserves small-network and 12-vehicle TVT-MP results across baseline-Candidate World copies`

**既存正本との関係（歴史として維持）。**

- route-choice RNG 診断の第一層・第二層不変性: **§32.20**、進捗 **§21.9.21**
- 旧診断と keyed route choice の非互換、改修後受入れ根拠からの除外: **§32.31.4**（`origin draws 0` 等）
- 共通 seed 受入れ時に「今回の成果へ含めない」作業ツリー変更としての言及: **§32.31** 付近

今回の未コミット差分は、上記 **4bc43193** 以降の **保留中の追加作業**として解釈する。正体不明の孤立コードとして扱わない。

**今回のスコープとの無関係（コミット判断）。** 次の作業線とは **無関係**であるため、利用者コミット **`0d9d106`** には **含めなかった**。

- 2,000 台 Top 1% 分析（**§32.36**）
- `route_conditional_minimum_trip_time_s` 定義監査（**§32.36.5**）
- traffic seed 0〜4 反復 runner と trial（**§32.36.6**）

**現時点の扱い。**

- **破棄しない。** 作業ツリーに **保留**のまま残す。
- **「正体不明コード」ではない。** **2026-11-14 前後の route-choice RNG 診断系統の未コミット保留変更**として記録する。

**将来の再評価タイミング。** 次を再開するときに、コミット・整理・invariance 再実行の要否を判断する。

- buyer_only_worsened 系診断（FCFS／TVT-MP 17 台 runner）
- route divergence 診断
- route-choice RNG 診断全般（**§32.20** 以降の設計・production keyed RNG との整合）

### 本節の位置付けと不確実性

本節は **2026-12-03 時点**で実施した次の **調査結果**に基づく記録である。未コミット差分が作成された当時の **一次記録ではない**。

- `git diff` および `git diff stat`
- `git log`（当該ファイルの追跡履歴）
- 関連 runner の確認（ファイル名・参照関係の読取り）
- 既存正本（**§32.20**、**§32.31** 付近等）の読取り

**事実（調査時点で確認した範囲）。** 作業ツリーに未コミット差分が存在し、diff stat が 301 additions・11 deletions であること。差分に `target_vehicle_names`、`maximum_recorded_events`、`route_choice_diagnostic_filter_summary` 等の実装が含まれること。追跡済み履歴上の当該ファイル最終コミットが `4bc43193` であること。関連 runner が上記 3 本存在すること。

**推測（調査時点で最も整合的と判断した解釈）。** 差分が **buyer_only_worsened_17** 系 **route-choice RNG 診断**における **target filter** 拡張である可能性。差分が **2026-11-14 前後の route-choice RNG 診断系統**の作業の延長である可能性。いずれも関連 runner・既存正本・コミットメッセージとの **整合に基づく推定**であり、作成者メモや当時の commit により **確定した事実ではない**。

将来の追加調査（差分の作者確認、invariance runner の実行記録、 buyer_only_worsened_17 診断との接続テスト等）により、上記推定は **修正されうる**。

本節は、未コミット差分の **成立過程を確定した記録**ではなく、**2026-12-03 時点の調査結果および解釈記録**として扱う。

**検索語:** 未コミット、保留、route_choice_rng_diagnostic.py、target_vehicle_names、maximum_recorded_events、route_choice_diagnostic_filter_summary、target filter、buyer_only_worsened_17、route-choice RNG、4bc43193、0d9d106、§32.37、invariance、run_route_choice_rng_diagnostic_target_filter_invariance

## 32.38 2000台・traffic seed 0〜4横断分析（FCFS比・Top1%・nonparticipating・利益分布）（2026-12-04）

本節は、**2000台**・clearance=1・20% **nonparticipating**・**traffic seed** 0〜4 の FCFS 対 TVT-MP **read-only 事後分析**の横断結果と解釈メモである。analysis 出力・production・runner は変更していない。数値は `research_outputs/analysis/` 配下の当該 manifest 付き CSV／summary を根拠とする。

**検索語:** 2000 vehicle、2000台、traffic seed、Top1%、nonparticipating、freeriding、free riding、benefit retention、local positive final worsened、local saving、final saving、UXsim setting sensitivity、variance、distribution、risk、uncertainty、標準偏差、振れ幅、ばらつき、§32.38

### 32.38.1 2000台 traffic seed 0〜4 横断（network-wide）

FCFS 比で TVT-MP は全 5 **traffic seed** で改善方向である。

**AWT 改善（秒）:** seed0 17.752、seed1 39.166、seed2 34.7205、seed3 60.722、seed4 33.733。平均 **37.2187** 秒。

**AWWT 改善:** 5 seed 平均 **46.0973** 秒。

**traffic seed** 変更に対して改善方向は頑健である（本分析スコープ内の観測記録）。

### 32.38.2 Participating Top1%（16台）

**対象:** **participating** 車両 1600 台母集団の上位 1%（5 seed 共通 16 台、VOT 閾値・選定は **§32.36** と同型）。

**横断（5 seed）平均最終短縮（final saving）:** **50.3** 秒。

**改善率:** **77.5%**。**悪化率:** **21.25%**。**同値率:** **1.25%**。

**buyer 経験率:** **96.25%**。

高 VOT **participating Top1%** の利益獲得は、buyer 回数や **local saving**（局所短縮量）のみでは説明しきれず、**利益保持**（**benefit retention**）— 局所利益を **final saving** へ変換できたか — が重要因子である可能性を記録する。

### 32.38.3 常勝組と不安定組（participating Top1%）

**常勝組**（always_win、6 台）: `veh_860`, `veh_183`, `veh_1402`, `veh_484`, `veh_1020`, `veh_1180`。

**local positive final worsened** 率（観測単位: 車両×seed）:

- 常勝組（always_win + mostly_win、10 台コホート）: **8%**
- 不安定組（mixed + mostly_lose、6 台コホート）: **40%**

buyer 回数と **local saving** 平均は両コホートで大差なし（analysis コホート比較 CSV 上の記録）。

成否の主要因は取引獲得数（buyer 回数差）ではなく、**局所利益の最終利益への変換**（**利益保持**／**benefit retention**）である可能性を記録する。

### 32.38.4 Nonparticipating 分析

**nonparticipating 全 400 台（5 seed 平均）:** 平均 **final saving** **39.5745** 秒。改善率 **70.9%**。

**nonparticipating Top4%**（16 台）: 平均 **final saving** **58.725** 秒。

**解釈規則:** **nonparticipating** では VOT は順位決定・取引に用いられない。Top4% の利益が大きいことを、高 VOT であることの**因果効果**とは解釈しない。有限サンプル、OD 配置、交通状態との偶然相関の可能性を残す。

### 32.38.5 フリーライド（free riding / freeriding）

**nonparticipating 全 400 台**も平均 **final saving** で利益を得ることを確認した。

TVT-MP の全体効率改善の利益が**非参加車両**へ波及している可能性が高い、と記録する。

経済システムとしての TVT-MP における**主要弱点候補**として **freeriding**／**free riding** を記録する（参加・支払いと便益の非対称）。

**不確実性（distribution／risk／uncertainty）の併記:** **nonparticipating 全 400 台**は、5 **traffic seed** 横断の平均 **final saving** で **39.5745** 秒の改善を示した一方、**std**（**標準偏差**）はおおよそ **100 秒**、**P10** は多くの seed で負であり、数百秒規模の改善と悪化が共存した（**振れ幅**・**ばらつき**・**variance** が大きい）。したがって本節の「非参加も平均利益」は、**非参加者が確実に利益を得る**ことを意味しない。個車・seed では悪化や大きな負の分位も観測される。

### 32.38.6 現行 UXsim 設定下での利益分布（final saving）

**現行設定:** **deterministic route choice ではない**条件（経路選択に乱数・モデル依存がある設定）。

**分布指標（本節・§32.38.5〜§32.38.7）:** 本節で用いる **std**、**P10**、**median**、**p90**（および p25／p75 等）は、いずれも **`final_travel_saving_s` 分布**の**ばらつき**・**不確実性**（**uncertainty**／**risk**）評価のための指標である（対象母集団は各小節のとおり All400・Top1% 等）。

**nonparticipating 全 400 台:** **final saving** の標準偏差はおおよそ **100 秒**程度。**P10**（**10th percentile**、当該 seed・母集団における全観測の**下位10%境界**）は多くの **traffic seed** で負である。本節では **P10** を**下位側リスク**確認の代表指標として参照する。数百秒規模の改善と悪化が共存する。

平均では利益を得るが、利益は保証的ではなく大きな不確実性を伴う。

### 32.38.7 Participating Top1% の分布（final saving）

**participating Top1%** も **final saving** で大きな**振れ幅**を持つ（seed 別 **std** はおおよそ 68〜134 秒、participating Top1% distribution analysis）。

**Participating Top1% と Nonparticipating All400 の比較（final saving distribution）:** **participating Top1%** の平均 **final saving** は **nonparticipating All400** より大きかった（Top1% 横断平均 **50.3** 秒 vs All400 5 seed 平均 **39.5745** 秒）。一方、**標準偏差**（5 seed 別 std の代表的なオーダー）は **participating Top1%** ≈ **96** 秒、**nonparticipating All400** ≈ **101** 秒で**同程度オーダー**であった（**ばらつき**・**variance** は参加者上位層でも縮小しきれていない）。

**local saving**（参加者の局所短縮）は、期待 **final saving**（平均）の押し上げ効果は示唆されたが、**distribution** の大幅な分散縮小効果は現時点では確認できなかった。

### 32.38.8 今後の課題（UXsim setting sensitivity）

**freeriding**、**利益保持**（**benefit retention**）、**final saving**／**local saving** を含む**利益分布**（**distribution**）、**振れ幅**、**不確実性**（**uncertainty**／**risk**／**variance**／**標準偏差**／**ばらつき**）は、**現行 UXsim 設定**へ依存する可能性がある。

それらを TVT-MP 固有のメカニズム効果と切り分けるため、次段階として **UXsim 機能設定変更による感度分析**（**UXsim setting sensitivity**）を行うことを明記する（設定を変えずに得た本節の結論だけでは、**benefit retention**・**free riding**・個車**risk**のどれが実装・経路・乱数設定に由来するか確定できない）。

### 32.38.9 対応 analysis 出力（参照のみ・変更なし）

読取り参照（パスはリポジトリ相対の例）:

- `research_outputs/analysis/fcfs_tvt_mp_2000_vehicle_top_1_percent_traffic_seed_0_4/`
- `research_outputs/analysis/fcfs_tvt_mp_2000_top1_vehicle_stability_across_traffic_seeds/`
- `research_outputs/analysis/fcfs_tvt_mp_2000_top1_local_positive_final_outcome_stability/`
- `research_outputs/analysis/tvt_mp_2000_nonparticipating_high_vot_top_group_traffic_seed_0_4/`
- `research_outputs/analysis/tvt_mp_2000_nonparticipating_local_positive_final_outcome/`
- `research_outputs/analysis/tvt_mp_2000_nonparticipating_top4_vs_all/`
- `research_outputs/analysis/tvt_mp_2000_nonparticipating_distribution/`
- `research_outputs/analysis/fcfs_tvt_mp_2000_participating_top1_distribution/`
- network-wide seed 横断: `research_outputs/analysis/fcfs_tvt_mp_2000_vehicle_traffic_seed_0_4_summary/`（AWT 改善等）

**検索語:** 2000 vehicle、2000台、traffic seed 0〜4、Top1%、participating Top1% distribution、nonparticipating Top4% vs All400、local positive final worsened 8% 40%、benefit retention、freeriding、final saving distribution、UXsim setting sensitivity、variance、distribution、risk、uncertainty、標準偏差、振れ幅、ばらつき、Top1 std 96 All400 101、§32.38、§21.9.39

## 32.39 TVT-MP実システム想定・UXsim経路情報更新見直し（600秒から50秒・route_choice_update_gradual=False・duo_update_weight=0.5）（2026-12-06）

本節は、TVT-MP を**現実世界へ導入すると仮定**したときに、交差点ごとの数秒級時間短縮を積み重ねるシステムとして、**経路情報の更新機能がどうあるべきか**を検討し、**方針を確定**した記録である。見出しの「TVT-MP実システム想定」は**検討の発端**を示す。**`duo_update_time` 等は UXsim の経路選択機能**であり、50 秒更新仕様は TVT-MP 専用の最終仕様ではなく、比較 **4 方式**で共通化すべき**設定候補**である（段階的適用は **§32.39.1**・**§32.39.9**）。

**歴史的注記（2026-12-08）。** 本節を書いた **2026-12-06 時点**では、設計前段階であり、FCFS／TVT-MP の 50 秒 runner の作成・実行・検証は**未着手**であった。production、既存 runner、既存 output、Python 実装、Git もその時点では変更していない。本節内に残る「未着手」「未実施」「次の直接作業は runner 作成」は、その当時の記録であり削除しない。その後、FCFS／TVT-MP の 2,000 台・traffic seed 0・50 秒 trial は実行済みであり、内部十字路の即時Uターンが発見された。50 秒設定の最終評価、Uターン禁止、再実験の最新正本は **§32.40**（進捗 **§21.9.41**）。本節のパラメータ方針そのものは、当時確定した設定候補の記録として残す。production は **§32.40 時点でも未変更**である。

**検索語:** TVT-MP実システム、UXsim経路情報更新、duo_update_time、600秒、50秒、route_search_all、route_choice_update_gradual、duo_update_weight、duo_noise、hard_deterministic_mode、instantaneous_TT_timestep_interval、traveltime_instant、route_pref、homogeneous_DUO、情報鮮度、交差点数秒、§32.39、§21.9.40

### 32.39.1 位置づけ・問題設定（感度分析ではない）

**目的。** 本検討は、TVT-MP の数値結果を**有利に見せる設定**を探す **UXsim setting sensitivity**（感度分析）**ではない**。**§32.38.8** は、利益分布・freeriding・benefit retention が現行 UXsim 設定に依存しうることを記し、設定変更の検討余地を示した**当時の課題記載**である。今回確定した作業は、そのうち「経路情報更新頻度」に限定し、**実システム導入時の交通工学上の説明可能性**を主眼に置く。

**問題。** 現行 2,000 台試行で用いる **`duo_update_time=600` 秒**（経路最短木の再計算周期）では、研究ネットワークにおいて 1 台の**総旅行時間が概ね 600 秒**であるため、**走行中に新しい経路情報の影響をほとんど受けずに旅行を終える車両**が生じ得る。交差点で積み上げた**数秒単位**の便益が、**低頻度の経路情報更新**によって旅行全体へ反映されにくく、**失われ得る**ことを問題とする。

**実システムの想定イメージ（研究上の仮定）。** 中央管理型 TVT-MP が、ネットワーク上の瞬間混雑を観測し、**一定間隔で最短経路木（経路案内情報）を更新**し、利用者の経路選好へ反映する。更新の**時期**と**反映の強さ**は、第三者へ説明可能なパラメータで記述できることが望ましい。当該更新機能は UXsim **全比較方式が共有する経路案内レイヤ**に位置づけ、最終的には **signalized UXsim・FCFS・BATCH・TVT-MP の 4 方式**で**同一の経路情報更新仕様**を適用できる**システム仕様候補**として検討する。

**段階的適用順（方針）。**

1. **まず** FCFS と TVT-MP の **2 方式**について、2,000 台・**traffic seed 0**・`duo_update_time=50` 秒の**新規別 trial**を作成し実行する。
2. 50 秒更新の**実作動**、交通挙動の**安定性**、経路の不自然な**振動**、既存**監査契約**、**全車完走**、**traffic clearance**、**計算負荷**を確認する。
3. 上記確認が**良好**であれば、**同じ**経路情報更新設定を **signalized UXsim** と **BATCH** にも展開し、**4 方式で共通化**する（**現時点では未着手・未確定**。FCFS／TVT-MP の**最初の確認結果**を受けて判断する）。
4. 4 方式へ展開する場合、方式ごとに都合のよい更新設定を選ばず、**同一経路情報更新仕様の共通適用**を基本とする。方式固有処理との技術的接続や計算負荷に問題が判明した場合は、**原典と理由を記録**したうえで展開可否を**改めて判断**する。

**過去の「4方式統合回帰」との区別。** 本節の 4 方式展開は、過去に**撤回された**「**4方式統合回帰**」工程**とは別物**である。ここでいうのは、経路情報更新設定を**共通仕様として各方式に適用するか**の**条件付き検討**であり、「4方式統合回帰」を**復活させる**ことでもない。利用者判断なしに、新たな大規模 4 方式検証工程を**追加しない**。

### 32.39.2 現行 UXsim 実装の確認事項（2000 台 trial・原典読取り）

以下は `uxsim/uxsim.py` および現行 2,000 台 runner が前提とする設定に関する**確認済み事項**である（本節作成時点で **py_compile・simulation 再実行は行っていない**。内容は直近の原典読取り調査に基づく）。

| 項目 | 確認内容 |
|------|----------|
| `DELTAT` | 現行 2,000 台試行では **`DELTAT=1` 秒**（1 タイムステップ＝1 秒） |
| `DELTAT_ROUTE` | `int(duo_update_time / DELTAT)`。**`duo_update_time=600`** → **`DELTAT_ROUTE=600`**。原則 **`T=0, 600, 1200, 1800, …`** で `route_search_all` |
| `duo_update_time=50`（方針） | **`DELTAT_ROUTE=50`**。原則 **50 timestep ごと**に最短経路木を再計算 |
| `instantaneous_TT_timestep_interval=5` | 各 `Link` の **`traveltime_instant`** は **5 秒（5 timestep）ごと**に再計算（それ以外のステップは直近値を継承）。**World 内**に 5 秒粒度の瞬間旅行時間**履歴**が蓄積される |
| `route_search_all` の入力 | **600 秒分・50 秒分の旅行時間を平均・集計して使用するわけではない**。実行時点の各 `Link` の **`traveltime_instant` 配列末尾値**を用いる |
| 5 秒瞬間 TT と経路更新周期 | **別機能**。World 内の `traveltime_instant` 履歴は 5 秒粒度で更新されうるが、**最短経路木の再計算**は `DELTAT_ROUTE` 境界でのみ行われる（非 gradual 時） |
| 正式 output と `traveltime_instant` 履歴 | **今回確認したのは World 内の再計算・継承挙動まで**である。**現行の正式 output** に 5 秒粒度の `traveltime_instant` 履歴が**すべて保存されている**とは**断定しない** |

**50 秒 trial での `instantaneous_TT_timestep_interval`。** 最初の新規 trial では **`instantaneous_TT_timestep_interval=5` を維持**する。これにより **World 内**の各 `Link` について **5 秒粒度の `traveltime_instant` 履歴**を維持する。50 秒ごとの経路更新時は、実行時点の**末尾 `traveltime_instant`** を `route_search_all` に用いる。**5 秒から 50 秒へ変更する案は、今回の trial では採用しない**（方針は維持）。当該履歴は、**必要な診断出力を設計すれば**短時間混雑変化の事後監査に**利用し得る**が、**現行正式 output だけでそれが可能かは未確認・未確定**である。50 秒 trial の **runner 設計時**に、既存 output のみで必要な監査が足りるか、**追加の読取り専用監査出力**が要るかを確認する（**未実施**）。`instantaneous_TT_timestep_interval` を 50 へ変える要否は、50 秒 trial の**計算時間・挙動確認後**に別途判断する。

### 32.39.3 確定パラメータ方針（新規 trial・未実装）

新規 **別 trial** として、次を**方針確定**する（**runner 未作成・未実行**）。

| パラメータ | 現行 2,000 台 | 新規 trial 方針 |
|----------|---------------|-----------------|
| `route_choice_update_gradual` | `False` | **`False` 維持** |
| `duo_update_time` | `600` | **`50` 秒**（600 から変更） |
| `duo_update_weight` | `0.5` | **`0.5` 維持** |
| `duo_noise` | `0.01` | **`0.01` 維持** |
| `hard_deterministic_mode` | `False` | **`False` 維持** |
| `instantaneous_TT_timestep_interval` | `5` | **`5` 維持**（World 内 5 秒粒度 `traveltime_instant` 履歴；**正式 output への全履歴保存は未確認**） |

**変更しないもの（明示）。** 既存 **production**、既存 **FCFS runner**、既存 **TVT-MP runner**、既存 **output**（600 秒条件の結果物）は**変更しない**。

**監査出力（runner 設計時・未確定）。** 50 秒 trial 用 runner を設計する際、短時間混雑の事後監査に **現行正式 output だけで足りるか**、**読取り専用の追加監査出力**が要るかを確認する（**未実施**）。`instantaneous_TT_timestep_interval=5` 維持の方針は変えない。後続作業で **FCFS 2,000 台・50 秒更新用 runner** と **TVT-MP 2,000 台・50 秒更新用 runner** を**新規に別 trial として**作成する。

**最初の実行条件（方針）。** **traffic seed 0** の 2,000 台条件で実行する。既存 **600 秒更新**による同条件 FCFS／TVT-MP 結果と**比較**する（比較目的は **§32.39.9**）。

**新規 runner の第一段階（2 方式）。** 後続で作成するのは**まず** **FCFS** と **TVT-MP** の 50 秒更新用 runner のみである（**§32.39.11**）。signalized UXsim／BATCH 用 50 秒 runner は**作成済みではなく**、4 方式展開は**未確定**である。

### 32.39.4 `route_pref` の意味と `route_choice_update_gradual=False` 時の更新式

- **`route_pref`:** 目的地ごとに異なる、各 `Link` に付けられた**選好値**（ベクトル）。
- **`route_search_all`:** 瞬間旅行時間（実行時点の `traveltime_instant` 末尾）と **`duo_noise`** を用い、目的地ごとに**最短経路木**（`next`）を計算する。
- **`homogeneous_DUO_update`:** 今回の最短経路木に沿う `Link` を **1**、沿わない `Link` を **0** とする**今回値**を構成する。

**`route_choice_update_gradual=False` かつ `duo_update_weight=0.5` の更新（`DELTAT_ROUTE` 境界、一括）:**

```
新しい route_pref
  = 過去の route_pref × 0.5
  + 今回の最短経路木に基づく 0 または 1 の値 × 0.5
```

- **初期** `route_pref` が空の場合は、今回の最短経路木により**初期化**される。
- 同一 `Link` が連続して最短方向なら、その `Link` の `route_pref` は**高い状態を維持**しうる。
- 最短方向が別 `Link` へ変わった場合、旧 `Link` の選好を**直ちに 0 にせず**、過去の影響を**半分残す**。**全車が最新最短へ一度に反転**することを緩和する履歴保持である。

**車両の分岐選択（`hard_deterministic_mode=False`）。** 複数候補 `Link` に**正の** `route_pref` があれば、`route_pref` を**確率重み**として車両単位の選択を行う。**共通 seed／RNG 改修後**は、対応する経路選択イベントに**再現可能なキー付き乱数値**を与える基盤が整った（確率性そのものが消えたわけではない）。**同じキー付き乱数値**でも、FCFS と TVT-MP で**交通状態・候補 Link・route_pref・選択確率**が異なれば**別 Link**を選びうる。これは共通 seed の失敗ではなく、**方式差による交通状態差**に伴う**内生的な経路差**である。

### 32.39.5 `route_choice_update_gradual=False` を維持する理由

- UXsim の docstring では **`route_choice_update_gradual=True` が推奨**と記載がある。**`False` は後方互換性のための既定**という記載もある。
- 原典 docstring に、True を推奨する**詳細な交通工学上の根拠・適用条件**が十分に書かれているとは**本研究では断定しない**。
- **今回 False を維持する理由は後方互換性ではない。** 本研究が想定する**中央管理型 TVT-MP**では、新しい交通情報を**取得した更新時点**で経路選好へ反映する方が**説明しやすい**。情報反映の**時期**は更新時点に置き、反応の**強さ**は **`duo_update_weight=0.5`** で制御する。
- **`True`**（最短経路木を把握した後も毎 timestep 少しずつ浸透）は、情報配信遅れ・利用者反応遅れ・中央による段階導入など**追加の交通工学仮定**を要する。現研究ではその追加仮定を**置いていない**ため、**一括更新（False）**の方が第三者へ説明しやすいと判断した。
- TVT-MP の結果に応じて True／False を**都合よく選ぶ方針ではない**。

### 32.39.6 `duo_noise=0.01` と `hard_deterministic_mode=False` を維持する理由

**`duo_noise`.** `route_search_all` 実行時に各 `Link` の瞬間旅行時間へ**最大約 1%**の微小ノイズを乗せる。6×6 格子では同率・僅差経路が多く、リンク登録順等だけで同一経路に固定されるのを避ける役割。**車両ごとに直接振り分けるわけではない**が、更新時点の**最短経路木**とその後の **`route_pref` 更新・配分**に間接影響しうる。

**`hard_deterministic_mode=True` を今回採用しない理由。** True は経路選択の決定化に加え、Dijkstra 入力からのノイズ除去、通常 merge の outlink 処理順、merge 候補車両の選択など**交通流挙動全体**を変える。**経路案内だけ**を決定論化する目的で True を使うと、通常 merge を含む挙動まで変更してしまうデメリットがある。**`False` 維持**とする。

**共通 seed／キー付き経路選択（§32.39.4 とは別角度の整理）。** 対応する経路選択イベントについて、**他用途の逐次乱数消費順の違い**により FCFS と TVT-MP の乱数入力がずれる問題は、共通 seed／キー付き経路選択改修により**除去済み**である（**確率性そのものは残る**）。一方、交通状態・候補 Link・`route_pref`・Link 訪問回数・attempt が異なれば**別の選択結果**となりうる。それは共通 seed の失敗や逐次乱数列のずれではなく、**方式差に伴う内生的な経路差**である。以上を踏まえ **`hard_deterministic_mode=False` のまま確率分岐を維持**する。

### 32.39.7 50 秒を最初の候補とする交通上の理由（最適値の断定はしない）

- 研究ネットワーク: **Link 長 200 m**、**自由流 60 km/h** → 自由流で 1 Link 走行は**約 12 秒**。
- **50 秒**は自由流で**約 4 Link**進む時間のオーダー。
- **50 秒より大幅に短い**更新は、少数 Link 進行のうちに最短経路木を何度も作り直すことになり、**初期候補として過剰**と判断した（**50 秒より短いことが常に不適切**とは断定しない）。
- **600 秒**は総旅行時間**約 600 秒**と同程度 → 旅行中の経路情報更新影響が乏しい車両が生じ得る。
- **約 600 秒**の旅行なら **50 秒**更新では単純計算上**約 12 回**の更新境界が存在しうる。各車の実際の更新回数は**出発時刻・走行時間・分岐到達時刻**に依存する。
- **50 秒は普遍的な最適値ではない。** Link 自由流時間・総旅行時間・情報鮮度・計算負荷を踏まえた、**事前に説明可能な最初のシステム仕様候補**である。採否は **§32.39.9** の基準で判断する。

### 32.39.8 計算負荷・TVT-MP baseline／Candidate との関係（実測前の理論メモ）

- **`duo_update_time` を 600 → 50 秒**にすると、**設定上の経路更新頻度**（`DELTAT_ROUTE` 境界の間隔）は **12 倍**となる。
- 有限シミュレーションでは **`T=0` を含む更新境界の個数**、**最終実行 timestep**、**交通解消による終了時刻**等の影響を受けるため、**実際の `route_search_all` 呼び出し回数の比**が正確に 12 倍になるとは**限らない**。
- **`route_search_all` の実呼び出し回数**は FCFS と TVT-MP **それぞれで計測**し、600 秒条件と比較する（**未実施**）。
- **シミュレーション全体の実行時間が 12 倍になるとは限らない**（経路探索以外の処理、TVT-MP 固有計算がある）。**計算負荷は実測で判断**する。
- TVT-MP の **baseline 全 World** は実 World 設定を pickle copy で引き継ぎ通常の `exec_simulation` を走らせるため、**50 秒更新も引き継ぐ**（設計上の理解。実測は未実施）。
- baseline **horizon は 30 timestep**。baseline 開始時刻によって、**50 秒の経路更新境界をまたぐ場合とまたがない場合**がある。
- **Candidate 局所計算**は、通常の `route_next_link_choice` を新規実行せず、既存 binding 進路・baseline 由来進路・決定的代替進路を用いるため、**通常の 50 秒 route choice をそのまま内部で毎回行う処理ではない**（経路更新頻度変更の負荷は主に**実 World・baseline 側の `route_search_all`**に寄与しうる）。

**確認対象（後続・未実施）:** `route_search_all` 呼び出し回数、FCFS／TVT-MP **実行時間**、50 秒設定の**計算負荷増**の実測。

### 32.39.9 実験の位置づけ・比較・採否基準

**位置づけ.** 新規 trial は **実システム導入想定**の経路情報更新候補を UXsim 上で**実作動確認**する試行である。**50 秒を正式仕様として採用済みではない**（**検証済み・完走済み・実装済み**でもない）。

**600 秒結果との比較.** 同一 Vehicle plan、OD、departure、VOT、参加区分、**traffic seed**（まず seed 0）で、更新頻度変更が**経路・交通状態・利益保持・freeriding・outcome variability・全体効率・実行時間**へ与える影響を**記録**する。比較は **TVT-MP 有利かどうかだけ**を見るためではない。

**採否をしてはならない判断.** TVT-MP の評価結果が有利だから採用、不利だから棄却、という選択は**行わない**。

**採否の中心（方針）.** **交通工学上の説明可能性**、**情報鮮度**（交差点数秒便益が旅行全体に伝わりうるか）、**交通挙動の安定性**（経路の不自然な振動の有無を含む）、**許容可能な計算負荷**。50 秒設定の採否および 4 方式への展開は、**TVT-MP の数値が有利／不利になったかだけ**を条件に**しない**。

**「結果が良好」の定義（4 方式展開の前提・未確定）。** 「良好」は、**TVT-MP の評価結果が有利になること**を意味**しない**。次を満たすことである。

- 50 秒更新が**設計どおり実作動**する（`route_search_all`・選好更新・監査上の整合を含む）。
- **重大な経路振動**、交通挙動の**不安定化**、**監査不整合**、**許容困難な計算負荷**が生じない。
- **交通工学上の説明可能性**（更新時点の情報反映・重み 0.5 等）を維持できる。

FCFS／TVT-MP の seed 0 確認が上記「良好」であれば、**§32.39.1** のとおり**同一**経路情報更新設定の **signalized UXsim・BATCH** への展開と **4 方式共通化**を**検討**する。展開は**確定済み・実装済み・実行済みではない**。問題があれば 50 秒採否・展開を**見直す**（TVT-MP 比較数値のみで棄却／採用しない）。

**実行後に確認すべき項目（未実施・チェックリスト）:**

- 正常完走、**全車完走**、**traffic clearance**
- 既存**監査契約**の充足
- **経路更新の実作動**（`DELTAT_ROUTE=50` で `route_search_all` が想定回数動くこと）
- 経路の**不自然な振動**
- `route_search_all` 回数と FCFS／TVT-MP 実行時間

### 32.39.10 採用しなかった案（今回）

| 案 | 不採用理由（要約） |
|----|-------------------|
| `route_choice_update_gradual=True` への切替 | 追加の交通工学仮定が要る（**§32.39.5**）。TVT 結果に応じた都合選択もしない |
| `instantaneous_TT_timestep_interval=50` への変更 | 50 秒 trial では **5 維持**（World 内 5 秒粒度 `traveltime_instant` 履歴）。正式 output だけで監査可能かは **runner 設計時に未確定確認**；5→50 は今回採用しない。要否は 50 秒 trial 後に再判断 |
| `hard_deterministic_mode=True` | 経路以外の merge 等まで変え、比較対象の挙動が別物になりうる（**§32.39.6**） |
| `duo_update_time` を 50 秒未満に即設定 | 過剰更新の初期候補として保留。50 秒は第一段階の説明可能な候補 |

### 32.39.11 未実装・未確認・次の直接作業

**未実装（確定）。**

1. FCFS 2,000 台・**50 秒** `duo_update_time` 用**新規 runner**
2. TVT-MP 2,000 台・**50 秒**用**新規 runner**
3. traffic seed 0 での trial **実行**
4. 600 秒同条件との**比較記録**（analysis は既存契約に沿って後続設計）
5. **計算負荷実測**、完走・監査・経路振動確認

**次の直接作業（2026-12-06 時点）。** 上記 1〜2（**FCFS／TVT-MP** 新規 runner 作成）から着手する、という記録である（production・既存 runner・既存 output **非変更**）。**2026-12-08 以降の次作業はこれではない。** runner 作成と 50 秒／600 秒比較のあと、内部十字路の即時Uターンが確認された。最新の次作業は **§32.40.10** の改修設計である。

**条件付きの後続作業（未着手・未確定）。** FCFS／TVT-MP の seed 0 確認が **§32.39.9** の「良好」を満たした場合に限り、**signalized UXsim** と **BATCH** へ**同一**経路情報更新設定を適用する runner／trial の**展開可否を検討**する。4 方式共通化は**実施確定ではない**。過去に撤回した「**4方式統合回帰**」の**復活**ではない（**§32.39.1**）。

**歴史参照。** **§32.38**（2000 台・traffic seed 0〜4 事後分析）・**§32.38.8**（UXsim 設定感度の一般課題）は維持する。**2026-12-06 時点**では、経路更新の方針正本を**本節 §32.39** とした。**2026-12-08 以降**、即時Uターンを含む最新正本は **§32.40** である。本節は削除しない。

**検索語:** §32.39、TVT-MP実システム、UXsim経路情報更新、4方式共通、signalized UXsim、BATCH、まずFCFS TVT-MP、600秒から50秒、duo_update_time 50、4方式統合回帰と別、良好の定義、感度分析ではない、runner未着手、§21.9.40

**2026-12-08 追記.** 本節末尾の「runner未着手」「次の直接作業は runner 作成」は当時の記録である。即時Uターン、折返し、逆方向Link、内部十字路、外部OD Node、`route_next_link_choice`、route oscillation、経路振動、極端遅延、600秒と50秒の監査、BATCHを含む共通制約、未実装、修正必須、再実験の最新正本は **§32.40**。

## 32.40 内部十字路の即時Uターン：発見、原典、600秒・50秒監査、採用方針、未確定事項（2026-12-08）

本節は、2,000 台・traffic seed 0 の **600秒** と **50秒** の経路更新 trial で見つかった、内部十字路での**即時Uターン**（折返し、逆方向Link）の記録である。確定事実、有力な機序仮説、採用方針、**設計前**の未確定事項を分ける。**2026-12-08 時点**の記述として維持する。production、runner、analysis、既存 output は本節の作成では変更していない。**2026-12-09** に**実装前確定設計**を **§32.41** へ追記した（進捗 **§21.9.42**）。本節の「詳細設計未着手」は**当時の状態**であり、最新の確定設計は **§32.41** を優先する。即時Uターン禁止は**修正必須**だが**実装未着手**（**§32.41.15**）。50秒設定を positive、negative、mixed のいずれとも最終評価しない。再実験まで保留する。

**検索語:** Uターン、即時Uターン、折返し、逆方向Link、内部十字路、外部OD Node、経路更新、route_next_link_choice、route oscillation、経路振動、極端遅延、600秒、50秒、BATCH、未実装、修正必須、再実験、§32.40、§21.9.41

### 32.40.1 記録の分け方

| 区分 | 本節での意味 |
|------|----------------|
| 確定事実 | 保存済み output または `uxsim/uxsim.py` の原典読取りで確認した内容 |
| 有力な機序仮説 | 事実と整合するが、Uターン直前の `route_pref` 時系列が保存されていないため未実証の説明 |
| 確定方針 | 利用者が採用した研究上の制約。実装箇所は未設計 |
| 未確定事項 | 改修設計で決める項目。本節では確定しない |

### 32.40.2 発見の経緯（確定事実）

UXsim の経路情報更新間隔を既定の **600秒** から **50秒** へ変えた、FCFS および TVT-MP の 2,000 台・traffic seed 0 trial を実行した。FCFS 50秒 trial と TVT-MP 50秒 trial は、全車完走、traffic clearance、正式 output、route information update 監査を通過した。

50秒条件の FCFS 対 TVT-MP 比較で、VOT 上位 10％の **veh_1411** が、FCFS より TVT-MP で **281秒** 遅い極端遅延として検出された。veh_1411 の実経路を追跡すると、内部グリッド上で同一道路を逆方向へ折り返す即時Uターンが複数回あった。

その後、**600秒** 条件も再監査した。Uターンは 50秒化で初めて起きたものではない。従来の 600秒条件でも発生していた。過去に観察された「同じ Link 対を往復するような経路」は、当時、Uターンが許容されているとは想定していなかったため、見逃されていた可能性が高い。この見逃しの可能性は、当時の観察記録の解釈であり、当時の output を改変したという意味ではない。

### 32.40.3 UXsim production 原典で確認した構造（確定事実）

走行中 Vehicle の次 Link 選択は、`Vehicle.route_next_link_choice()` で概ね次のように行われる。

```
outlinks = list(s.link.end_node.outlinks.values())
```

その後、`links_prefer`、`links_avoid`、`route_pref`、`hard_deterministic_mode` または通常の確率的選択で次 Link を決める。

現行 production には、次を候補集合から除外する処理がない。

- 現在走行中の inlink
- その inlink の start_node へ戻る逆方向 outlink

そのため、双方向 Link のある Node では、Vehicle が A→B を走行した直後に B→A を次 Link として選べる。

例:

- `h_4_3_4` は `g_4_3` から `g_4_4` へ進む Link
- `h_4_4_3` は `g_4_4` から `g_4_3` へ進む逆方向 Link

したがって `h_4_3_4` → `h_4_4_3` は、`g_4_3` → `g_4_4` → `g_4_3` という内部十字路での即時Uターンである。

同様に `h_1_3_4` → `h_1_4_3` → `h_1_3_2` は、`g_1_3` → `g_1_4` → `g_1_3` → `g_1_2` である。`g_1_4` でUターンして `g_1_3` へ戻り、その後さらに西側の `g_1_2` へ進む。

今回の研究ネットワークでは、一方通行や、方向別に異なる道路属性を持つ非対称 Link は想定していない。内部グリッド道路は双方向・対称 Link を基本とする。

### 32.40.4 veh_1411 の確定事実（50秒 TVT-MP、および 600秒対照）

**基本属性（50秒条件で確認した参加・VOT・role）。**

| 項目 | 値 |
|------|-----|
| Vehicle | veh_1411 |
| OD | bottom_1 → top_2 |
| true VOT | 2.264518553856872 |
| 参加 | 参加 Vehicle |
| VOT 上位 10％ | 閾値 2.224493984508841 を上回り、上位 10％ |
| role | BUYER_DOMINANT |
| buyer_count | 9 |
| seller_count | 1 |
| transaction_count | 10 |

**50秒の旅行時間。**

| 項目 | 秒 |
|------|-----|
| FCFS actual travel time | 159 |
| TVT-MP actual travel time | 440 |
| TVT-MP − FCFS（TVT-MP が遅い） | 281 |
| FCFS route-conditional minimum trip time | 97 |
| TVT-MP route-conditional minimum trip time | 193 |
| 経路自体の自由流所要時間差 | 96 |
| FCFS route-conditional waiting | 62 |
| TVT-MP route-conditional waiting | 247 |
| 追加 waiting 差 | 185 |

96 秒 + 185 秒 = 281 秒。

**50秒 TVT-MP の実経路に含まれる即時Uターン（検出 3 回）。**

1. `h_4_3_4` → `h_4_4_3`。これは `g_4_3` → `g_4_4` → `g_4_3`。直後に `h_4_4_3` → `h_4_3_4` が続くため、`g_4_3` → `g_4_4` → `g_4_3` → `g_4_4` の連続往復になる。この往復は即時Uターン 2 回として数える。
2. `h_1_3_4` → `h_1_4_3`。これは `g_1_3` → `g_1_4` → `g_1_3`。

合計 3 回。

veh_1411 の TVT 取引による局所通過差は、buyer 9 回と seller 1 回を合計して正味約 +30 秒であり、局所的には baseline より早く通過している。したがって 281 秒遅延は、seller として大きく譲った結果ではない。主な分解は、実経路の大迂回による 96 秒と、その経路上の追加 waiting による 185 秒である。

**600秒 TVT-MP の veh_1411（確定事実）。** Uターン 0 回。TVT-MP 269 秒。FCFS 211 秒。FCFS 比 58 秒遅れ。detour 0 秒。

### 32.40.5 即時Uターンの定義と 600秒・50秒監査（確定事実）

**定義.** `route_audit_identity` 内で、ある有向 Link A→B の直後に、その逆方向 Link B→A が現れること。今回の命名では、例えば次を即時Uターンとして検出した。

- `h_r_a_b` → `h_r_b_a`
- `v_c_a_b` → `v_c_b_a`

これは行程終了時に保存された実経路 identity 上の隣接対である。更新と更新のあいだの経路選択時系列そのものではない。

| 条件 | Vehicle 数 | Uターン Vehicle | 率 | 即時Uターン事象 |
|------|------------|-----------------|-----|-----------------|
| 600秒 TVT-MP | 2,000 | 33 | 1.65％ | 67 |
| 50秒 TVT-MP | 2,000 | 222 | 11.1％ | 386 |

600秒から 50秒への変化: Uターン Vehicle 数は約 6.7 倍（222／33）。即時Uターン事象数は約 5.8 倍（386／67）。

### 32.40.6 極端遅延への寄与（確定事実）

**600秒 TVT-MP。** TVT-MP の FCFS 比遅延上位群に占める Uターン Vehicle:

| 上位 | 台数 | 割合 |
|------|------|------|
| 10 | 2 | 20％ |
| 20 | 3 | 15％ |
| 50 | 8 | 16％ |
| 100 | 12 | 12％ |

TVT-MP 旅行時間上位群に占める Uターン Vehicle:

| 上位 | 台数 | 割合 |
|------|------|------|
| 10 | 1 | 10％ |
| 20 | 1 | 5％ |
| 50 | 2 | 4％ |
| 100 | 3 | 3％ |

600秒条件では、Uターンは最悪値を含む一部の極端事例に強く影響するが、極端遅延全体の主因ではない。

**600秒の veh_631（確定事実）。** true VOT 4.110017181676594。VOT 上位 10％。TVT-MP 884 秒。FCFS 390 秒。FCFS 比 494 秒遅れ。Uターン 4 回。`h_2_2_3` と `h_2_3_2` の間を連続往復。50秒条件では Uターン 0 回。50秒条件では TVT-MP 155 秒、FCFS 304 秒で、TVT-MP が 149 秒短い。

**50秒 TVT-MP。** TVT-MP の FCFS 比遅延上位群に占める Uターン Vehicle:

| 上位 | 台数 | 割合 |
|------|------|------|
| 10 | 8 | 80％ |
| 20 | 12 | 60％ |
| 50 | 23 | 46％ |
| 100 | 41 | 41％ |

TVT-MP 旅行時間上位群に占める Uターン Vehicle:

| 上位 | 台数 | 割合 |
|------|------|------|
| 10 | 5 | 50％ |
| 20 | 11 | 55％ |
| 50 | 25 | 50％ |
| 100 | 42 | 42％ |

50秒条件では、即時Uターンは極端旅行時間と FCFS 比遅延の主要因の一つである。ただし、Uターンがない極端遅延 Vehicle も存在するため、極端遅延の全件を Uターンだけで説明しない。

### 32.40.7 600秒から 50秒への変更との関係

**確定事実。**

- 600秒条件でも Uターンは発生していた。
- 50秒条件では Uターン Vehicle 数と事象数が大幅に増えた（**§32.40.5**）。
- `route_next_link_choice()` は逆方向 Link を候補から除外しない（**§32.40.3**）。
- 50秒条件では実 World の `route_search_all` が 50 timestep 間隔で実行された。
- veh_1411 では、TVT 意思決定時に保存された `formal_route_next_link_name` と、実際の Node 通過時の `actual_route_next_link_name` が異なる Visit が存在した。
- formal と actual の相違は、直ちにコード欠陥を意味しない。意思決定後の経路更新による変更である可能性がある。

**有力な機序仮説（未実証）。**

- Vehicle が Link を走行している間に、`route_search_all` による経路情報更新が行われる。
- 下流 Node へ到着するまでに、最短経路木または route preference が変わる。
- 更新後の最適方向が、Vehicle が走ってきた Link の逆方向になることがある。
- 現行 UXsim は逆方向 Link を候補から除外しないため、交差点で即時Uターンが選択される。
- さらに次の更新で選好が再び変わると、同じ Link 対を往復する route oscillation（経路振動）が起こり得る。
- 50秒化は、この既存の制約欠落を新たに作ったのではなく、更新機会を増やすことで顕在化・増幅した可能性が高い。

各 Uターン直前の `route_pref` 時系列は保存されていない。したがってこの機序は、現時点では直接実証済みではない。

### 32.40.8 600秒・50秒の評価の扱い（確定した位置づけ）

- 600秒更新は、主要交通が約 1,300 timestep 程度で解消する simulation に対して、実世界の情報更新仕様として低頻度すぎる可能性がある。
- 50秒更新は、より新しい混雑情報を反映するという意味で、本来の情報システムとして不自然に短すぎるとは直ちに評価できない。
- 50秒条件では、FCFS、TVT-MP とも平均旅行時間が短縮し、高 VOT 上位群にも複数の改善指標が観測された。
- 一方、現行の Uターン許容構造では、50秒化により不自然な往復と極端遅延が大幅に増えた。
- したがって、現行結果から「50秒が短すぎる」と結論づけない。
- より適切な位置づけは、高頻度更新に必要な物理的経路制約、特に即時Uターン禁止が欠落していたため、更新頻度増加の利点と不自然な往復の悪影響が混在した、である。
- 現行 600秒・50秒結果は、Uターン許容下の旧結果として保存する。削除しない。output も変更しない。
- Uターン禁止後に再実験するまで、50秒設定を positive、negative、mixed のいずれとも最終評価しない。
- Uターン禁止後も不自然な経路振動が残る場合に限り、100秒、150秒、300秒等の中間間隔や、経路変更への慣性・切替ペナルティを検討する。
- 現時点で中間更新間隔の trial へ広げない。

**§32.39.9 との関係.** **§32.39.9** の「重大な経路振動があれば見直す」は、2026-12-06 時点のチェックリストである。本節は、観測された往復を「50秒が短すぎる」という結論へ短絡しない。物理的制約の欠落を先に扱う。

### 32.40.9 確定方針

1. 今回の研究が対象とする 200 m 格子、双方向道路、一般車両、単車線の内部十字路では、直前に走行した Link の逆方向 Link へ直後に進む即時Uターンを禁止する。これは**修正必須**の物理的経路制約である。**未実装**である。
2. 対象は 6×6 グリッドの内部 **36** Node。
3. 外部 **24** OD Node には Uターン禁止を適用しない。
4. 外部 Node は、発着・connector 構造に必要な特別な接続を持つため、内部 Node と同じ制約を一律適用しない。
5. 今回の研究では、一方通行道路、方向別に異なる長さ・速度・容量を持つ非対称 Link、タクシー、配送車、二輪車、沿道施設での転回等を対象としない。
6. 200 m 格子では、逆方向へ転換する必要がある場合、内部交差点で即時Uターンせず、周辺街区を回るブロック迂回で表現できる。
7. Uターンへ高いペナルティを付けて残す方式ではなく、内部 Node での即時逆方向 Link 選択を完全禁止する方式を基本案とする。
8. これは TVT-MP 固有の補修ではない。UXsim の通常経路選択を使う研究**交通制御方式**全体に共通する物理的経路制約とする。**適用対象方式**（評価指標ではない）には少なくとも次を含める。signalized UXsim、FCFS、今後改修予定の BATCH、TVT-MP、将来検討する BATCH ベース TVT-MP、その他同じ UXsim 経路選択を利用する将来方式。
9. 通常の実 World だけでなく、必要に応じて次との整合を確保する。TVT-MP baseline full-World fork、Candidate 局所仮想計算、BATCH の将来仮想計算、経路監査、waiting-time evaluation、formal route、predicted route、actual route の記録。これらのうち、どこへ直接制約を実装し、どこでは実 World 側の禁止済み進路を継承するだけかは**未設計**である。
10. 既存 production はまだ変更しない。
11. 既存 runner、既存 600秒・50秒 output、既存 analysis output は変更・削除しない。
12. **修正後の再実験で確認する評価指標**（交通制御方式ではない）。Uターン禁止改修と再実験のあと、各方式 run の出力から、少なくとも次と旧結果（Uターン許容下）を比較・記録する。**方式名と混同しない。**
    - **network-wide 待ち時間:** AWT、AWWT、Route-Conditional AWT、Route-Conditional AWWT
    - **旅行・迂回:** actual travel time、detour time（および study で既に用いる VOT 加重 detour 等があれば同様に）
    - **FCFS 比遅延:** p90、p95、p99、最大値（当該比較の定義に従う）
    - **極端遅延件数:** 120 秒超、180 秒超（actual travel time または当該分析で既に定義した FCFS 比遅延のしきい値超；定義は再実験設計で既存 analysis 契約に合わせる）
    - **VOT 上位群:** 上位 10％・1％について、上記と同種の指標（旅行時間、FCFS 比遅延、Uターン件数 0 監査等）

### 32.40.10 未確定事項と次の改修設計

次は未確定である。本節では決めない。

- Uターン禁止を World 設定、Node 属性、Link 属性、Vehicle 経路選択規則のどこへ表現するか
- 内部 Node をどのように識別するか
- 外部 24 OD Node をどのように明示的に除外するか
- 現在の inlink に対する逆方向 Link を、start_node／end_node の object identity で判定するか
- 同じ Node 対を結ぶ複数 Link がある場合の扱い
- `specified_route` 利用時の扱い
- `links_prefer`／`links_avoid` との優先順位
- 候補を除外した結果 outlink が 0 件になる場合の扱い
- destination Node、trip-end、dead end の扱い
- origin の `Node.generate()` には直前 Link がないため、通常は今回の禁止対象外とするか
- `hard_deterministic_mode` と通常確率選択の双方で同じ制約を保証する方法
- common-seed RNG の attempt count と乱数消費契約を変えない方法
- `route_next_link_choice()` 以外に次 Link を設定・上書きする経路がないか
- order-control 通常 transfer と BATCH service queue の双方で、禁止済み `route_next_link` を一貫して使う方法
- TVT-MP の formal route 保存時と actual route 通過時の整合
- baseline fork が production 経路選択を通ることで自動的に制約を継承するか
- Candidate 局所仮想計算で逆方向進路が外部入力として入る可能性
- BATCH 改修時の適用方法
- 既存 tests への影響
- 新規 trial を production 変更として行うか、まず別 trial 実装で検証するか
- 既存 600秒・50秒条件を同じ Vehicle plan・seed で再実行する方法
- 修正後の正式監査へ、内部 Node の Uターン件数 0 をどう保存するか

**次の作業（2026-12-08 時点）。** Uターン禁止改修の詳細設計である、という記録であった。削除しない。影響範囲調査・反証レビュー・確定設計は **2026-12-09** に **§32.41** へ移した。production 未変更、**実装未着手**（**§32.41.15**）。中間の更新間隔 trial には広げない（**§32.40.8**）。

**検索語:** §32.40、即時Uターン、折返し、逆方向Link、内部十字路、内部36 Node、外部24 OD Node、外部OD Node、route_next_link_choice、route oscillation、経路振動、極端遅延、veh_1411、veh_631、600秒、50秒、33台、67事象、222台、386事象、BATCH、未実装、修正必須、再実験、§21.9.41

**2026-12-09 追記.** 改修の**実装前確定設計**の最新正本は **§32.41**（進捗 **§21.9.42**）。本節 §32.40 は発見・監査・採用方針・設計前の **§32.40.10** 未確定一覧の **歴史的記録**として維持する。

## 32.41 内部十字路即時Uターン禁止：実装前確定設計（2026-12-09）

本節は、**§32.40** で記録した即時Uターン問題について、影響範囲調査と反証レビューを経て**利用者と確定した**改修の**実装前確定設計**である。**確定設計**と**未実装**を区別する。本節作成時点で production、runner、test、既存 output は**変更していない**。**コード実装は未着手**である。

**検索語:** Uターン、即時Uターン、逆方向Link、内部36 Node、外部24 OD Node、全車両、TVT取引当事者、baseline、Candidate局所計算、順位確定対象、順位確定対象外、保存済み進路、仮進路、BATCH Level 2、共通判定、fail-fast、route_next_link_choice、common-seed RNG、未実装、実装前確定設計、§32.41、§21.9.42、prohibit_immediate_u_turn、is_immediate_u_turn

**§32.40 との関係.** 発見経緯、600秒 33台・67事象、50秒 222台・386事象、veh_1411・veh_631、Uターン許容下の旧結果保持、50秒評価保留は **§32.40** のまま有効。**§32.40.9〜§32.40.10** の採用方針骨子は本節で具体化する。**§32.40.10** に列挙した未確定のうち、本節で確定した項目は本節を優先し、未確定のまま残す項目は **§32.41.16** を参照。

### 32.41.1 設計の目的と適用原則（確定設計）

1. 今回の研究が対象とする 200 m 格子、双方向道路、一般車両、単車線の**内部十字路**では、直前に走行した Link の**逆方向Link**へ直後に進む**即時Uターン**を禁止する。

2. 禁止対象は 6×6 グリッドの内部 **36 Node**。

3. **外部24 OD Node** には禁止を適用しない。

4. 外部 OD Node は、境界の内部 Node との間に往復 connector を**1 組**だけ持つ。外部 Node 側では実質的に**唯一の outlink**しかなく、禁止を適用すると**合法候補 0 件**となりやすい。内部 Node と**明示的に区別**する。

5. 禁止は、TVT 取引への関与、取引成立・不成立、**buyer**、**seller**、**nonparticipating**、**順位確定対象**、**順位確定対象外**、FCFS、TVT-MP、BATCH 等によって**変わらない**。

6. 内部 36 Node では、**すべての車両**について同じ物理的経路制約を適用する（**全車両**）。

7. TVT 取引では、**Uターン方向を最初から合法な進路候補から除外**する。その残った**合法な進路**を前提として、**TVT取引当事者**になるか、baseline 順位、buyer・seller 等を判断する。

8. 今後は、**Uターン進路を前提とした車両が TVT 取引当事者になること**を認めない。

9. これは TVT-MP 固有の補修ではない。同じ UXsim 経路選択を利用する**交通制御方式**全体に共通する物理的経路制約である。適用対象（方式。評価指標ではない）には少なくとも次を含む。signalized UXsim、FCFS、今後改修予定の BATCH、TVT-MP、将来検討する BATCH ベース TVT-MP、その他同じ UXsim 経路選択を利用する将来方式。

10. **AWT**、**AWWT**、**Route-Conditional AWT**、**Route-Conditional AWWT** は交通制御方式ではない。修正後の再実験で再評価する**指標**である（**§32.40.9** 項 12）。この区別を維持する。

### 32.41.2 設定構造（確定設計）

1. 即時Uターン禁止は **Node ごとの明示的な bool 属性**として表現する。

2. **既定値は False**。設定しない既存 UXsim 利用者は従来どおり Uターンを**許可**する（後方互換）。

3. 研究の**新規 runner** で、内部 **36 Node** だけ禁止を **True** に設定する。既存 600秒・50秒 runner は**変更しない**。

4. **外部24 OD Node** は **False** のままとする（明示的に False を書いてもよい）。

5. **World 全体の既定値を禁止へ変更しない**。

6. 禁止対象 Node 名の集合だけを World 側に持つ方式は**第一候補にしない**。Node 自体が禁止状態を持つことを**正本**とする。

7. 左折禁止、右折禁止、時間帯別規制、一般的な turn restriction table まで**第一実装で一般化しない**。

8. Node 属性、設定 API、**共通判定** helper の**正式な実装名**は実装直前に最終確認する。意味として次を満たす。

| 役割 | 名称候補（コード未固定） |
|------|--------------------------|
| Node が即時Uターン禁止か | `prohibit_immediate_u_turn`（既定 False） |
| 即時Uターンか判定 | `is_immediate_u_turn` |
| 候補 outlink 群から除外 | `filter_outlinks_excluding_immediate_u_turn` |
| 保存済み進路の合法性 | `require_route_is_not_prohibited_immediate_u_turn` |

9. dill による World 複製（baseline fork、Candidate 局所 World 等）で、Node 属性が保存される設計とする（実装後 test で確認）。

### 32.41.3 即時Uターンの共通判定（確定設計）

**Link 名解析に依存しない。** **Node object identity** を基本とする。

禁止対象 Node（`prohibit_immediate_u_turn is True`）で、次を**すべて**満たすとき**即時Uターン**とする。

- `current_inlink.end_node is target_node`
- `current_inlink.start_node is not target_node`
- `candidate_outlink.start_node is target_node`
- `candidate_outlink.end_node is current_inlink.start_node`

**意味（確定）。**

- A→B を走った直後に B→A へ進む運動を禁止する。通常の A→B 走行では A と B（`current_inlink.start_node` と `target_node`）が異なるため、B→A は従来どおり即時Uターンとして禁止する。
- `current_inlink.start_node is target_node` のとき、現在の inlink は **self-loop** である。このとき 2 条件目（`current_inlink.start_node is not target_node`）を満たさないため、**即時Uターンとは判定しない**（self-loop を Uターン 禁止の判定対象に入れない）。
- 同一 Node 対を結ぶ**平行 Link**が複数あっても、B から A へ戻る outlink は**すべて**禁止する（特定の逆方向 Link object だけを探さない）。
- 一方通行で B→A が存在しなければ、除外対象はない。
- 今回の研究ネットワークに **self-loop** はない（**§32.40** の前提）。**汎用 production** でも **self-loop は今回の即時Uターン判定の対象外**とする（**§32.41.12**）。第一実装で self-loop 一般対応を追加しない方針は維持する。
- Node の `outlinks` 登録が壊れている場合、Uターン 処理で補正せず、**既存の network 不整合**として扱う。

**`route_next_link_choice()` だけでは不十分**である理由（確定事実の要約）は **§32.40** および **§32.41.5〜§32.41.7**。Candidate 局所計算・BATCH Level 2 は通常の choice を通らない経路があるため、**共通判定**を共有する。

### 32.41.4 新しく進路を選ぶ場合（確定設計）

**共通原則（新規選択）。**

1. 禁止対象 Node か確認する。
2. 現在の inlink へ戻る逆方向 outlink を候補集合から除外する（**共通判定**）。
3. 残った**合法候補**だけを用いて、既存の選択方式を実行する。
4. 除外後に合法候補が 0 件なら、Uターンを再許可せず、設定または network topology の不整合として**明示停止**（**fail-fast**）。
5. **隠れた fallback** で Uターンを復活させない。

**適用箇所（少なくとも）。**

- 通常の実走行における次 Link 選択（`Vehicle.route_next_link_choice()`）
- signalized UXsim、FCFS、TVT-MP **実World**
- **baseline** full-World fork
- **Candidate局所計算**内で**保存済み進路がない**車両の**仮進路**
- **BATCH Level 2** 内で固定進路が使えない車両の**仮進路**
- 将来の BATCH 仮想計算（同じ helper を再利用）

**通常実走行。** `route_next_link_choice()` では、Uターン候補を除外した合法候補集合を作った**後**、既存の hard deterministic または通常の確率的選択を行う。**links_prefer**／**links_avoid** との順序は **§32.41.9**。

**origin** の最初の Link 選択（`Node.generate()`）には直前 Link がないため、**即時Uターン禁止を適用しない**。

**destination 到着**、trip-end、dead end、trip abort の**既存意味は変更しない**（選択に入る前に終わる経路はそのまま）。

### 32.41.5 保存済み進路を使う場合（確定設計）

TVT-MP **Candidate局所計算**および **BATCH Level 2** には、`route_next_link_choice()` を通らず、**保存済み進路**または固定進路を直接使う処理が存在する（影響範囲調査で確認）。

**第一契約（確定）。**

- **共通判定**で合法性を検査する（`require_route_is_not_prohibited_immediate_u_turn` 相当）。
- **保存済み進路**が禁止即時Uターンなら **fail-fast** で明示停止する。
- **自動的に別 outlink へ差し替えない**。
- Uターンを例外的に再許可しない。
- 新規実験で実 World と **baseline** の双方に禁止が正しく適用されていれば、通常は**不合法な保存進路は生成されない**はずである。
- 発生した場合は、設定漏れまたは上流処理との不整合として原因を調査する。
- TVT 取引が成立したか不成立かにかかわらず、保存進路の合法性契約は**同じ**。

### 32.41.6 TVT-MP Candidate局所計算の整理（確定設計）

**用語（チャット・本メモで優先する普通の表現）。**

| 表現 | 意味 |
|------|------|
| Candidate局所計算 | ある取引候補を採用した場合に、対象交差点の通過時刻がどうなるかを試す**局所仮想計算** |
| 順位確定対象車両 | 今回の局所順位列へ拘束される車両 |
| 順位確定対象外の車両 | 同じ交差点の局所仮想計算には登場するが、今回の局所順位列へ拘束されない車両 |
| 保存済み進路 | 順位確定時または baseline 計算で確認・保存された進路 |
| 仮進路 | 保存済み進路がない場合に Candidate 局所計算内で決定的に補う進路 |

**「Candidate unbound Vehicle」という表現は、別分類に見えるため、チャットおよび本メモでは原則使用しない。**

**経路の種類と契約。**

1. **順位確定対象車両** — **順位確定時に保存された進路**を使う → **§32.41.5**（保存済み進路検査、差し替えなし）。

2. **順位確定対象外の車両** — **baseline で保存された進路**がある場合 → **§32.41.5**。

3. **順位確定対象外の車両**で保存済み進路がない場合 → **§32.41.4** の仮進路原則（通行可能 outlink から Uターン除外後、従来どおり **Vehicle ID** による決定的選択）。合法候補 0 件なら明示停止。

**TVT取引当事者**の判断（buyer／seller／nonparticipating を含む）は、**Uターン を除外した合法進路**を前提に行う（**§32.41.1** 項 7〜8）。

### 32.41.7 BATCH Level 2（確定設計）

**BATCH Level 2** の小規模仮想計算には次の 2 経路がある。

1. 実 World から取得した**固定進路**を使う。
2. 固定進路を利用できない場合、通行可能な outlink 群から **Vehicle ID** で決定的に**仮進路**を選ぶ。

**確定設計。**

- 固定進路は**共通判定**で合法性を検査する。禁止即時Uターンなら **fail-fast**。
- **仮進路**選択では、禁止 Uターン を候補から除外する。残る合法候補だけで従来の Vehicle ID 選択。
- 合法候補 0 件なら明示停止。
- **BATCH Level 2 だけ Uターン 可能**になることを認めない。
- 今回、BATCH 本体の大規模改修・**BATCH ベース TVT-MP**・全 World 仮想 BATCH を**同時実装しない**（**§32.41.15**）。
- 将来の BATCH 改修から同じ**共通判定**を再利用できる構造とする。

### 32.41.8 最終通過時の防御検査（確定設計）

進路を決める場所に加え、交差点から実際に次 Link へ移る**直前**にも、同じ**共通判定**を用いる**薄い防御検査**を置く。

**正式契約（確定）。**

- これは**第二の経路選択ではない**。
- 禁止即時Uターンを検出しても、**別 outlink を選び直さない**。
- `route_next_link` を**書き換えない**。
- Uターン を例外許可しない。
- 設定漏れまたは上流不整合として **fail-fast**。
- 通常 transfer、order-control transfer、**BATCH service queue** 等、実際に Vehicle を outlink へ移す主要経路で一貫性を確認する。
- 禁止判定を別実装せず、**共通 helper** を使う。

### 32.41.9 links_prefer、links_avoid、specified_route（確定設計）

今回の研究 trial では **specified_route**、**links_prefer**、**links_avoid** を**利用しない**。主要な交通結果への直接影響の中心論点ではない。汎用 production の**契約**として次を確定する。

1. 即時Uターン禁止は**物理的経路制約**である。
2. **links_prefer** は「候補に優先道路が存在すれば、その道路を優先する」という**弱い希望**であり、強制指定ではない。
3. Uターン 方向だけが links_prefer に含まれていても、**まず**禁止 Uターン を除外する。
4. その後、合法候補の中に優先道路がなければ、残る合法候補全体から既存ルールで選択する。
5. links_prefer を理由に Uターン を**例外許可しない**。
6. **links_avoid** は、Uターン 除外**後**の合法候補へ既存ルールで適用する。
7. **specified_route** は道路列を明示する**強い指定**である。
8. specified_route が禁止対象の内部 Node で即時Uターンを要求する場合、勝手に別進路へ差し替えず**明示停止**する。
9. specified_route を理由に Uターン を例外許可しない。
10. **物理的経路制約**を、利用者による経路指定より**優先**する。

### 32.41.10 common-seed RNG（確定設計）

Uターン 候補の除外により、候補数が 2 件以上から 1 件へ変わる場合がある。その結果、

- route-choice 用乱数を使わなくなる、
- `current_link_route_choice_attempt_count` が増えなくなる、
- Uターン 許容下の**旧結果**とは以後の選択系列が変わり得る。

これは**欠陥ではない**。**合法候補集合を変更したことによる必要な仕様変更**とする（**§32.40.8** の再実験文脈と整合）。

**維持する契約（確定）。**

- **keyed randomization** の domain や key 構成は**不必要に変更しない**。
- 候補 1 件なら乱数を使わない**既存契約**を維持する。
- 候補 2 件以上なら既存の keyed uniform を使う。
- attempt を強制消費して旧結果へ見かけ上合わせることは**しない**。
- Uターン 禁止**後**の FCFS と TVT-MP で、同じ inlink、同じ Node 設定、同じ**合法候補集合**なら、**paired common-seed** 比較の対応を維持できる。
- Uターン 許容下の旧結果との**完全な乱数系列一致は要求しない**。

### 32.41.11 合法候補 0 件と例外契約（確定設計）

1. 禁止 Uターン を除外した後に他の合法候補が残れば、通常どおりその合法集合から選択する。
2. 禁止 Uターン しかなく合法候補 0 件なら、Uターン を再許可せず**明示停止**する。
3. **保存済み進路**が禁止即時Uターンなら、差し替えず**明示停止**する。
4. **specified_route** が禁止即時Uターンを要求する場合も**明示停止**する。
5. trip abort への自動変換、warning だけで継続、隠れた fallback は**採用しない**。

**例外メッセージ**（実装時）は少なくとも次を含む。Python 初学者が原因を理解できる明示的な表現とする。

- Vehicle 名
- Node 名
- 現在の inlink 名
- 問題の outlink 名、または合法候補 0 件であること
- 即時Uターン禁止に抵触したこと
- network topology、**保存済み進路**、specified_route、Node 設定のどこを確認すべきか

（文面の具体例は実装時に **§32.41.2** の helper 名に合わせて固定する。）

### 32.41.12 self-loop（確定設計）

今回の研究ネットワークには self-loop はない。

即時Uターンは「直前にいた**別 Node**へ戻る運動」と定義し、**self-loop は今回の即時Uターン判定の対象外**とする。判定上の除外は **§32.41.3** の `current_inlink.start_node is not target_node` により行う（self-loop 上では即時Uターンとみなさない）。

第一実装で self-loop 一般対応を追加しない。

### 32.41.13 test と監査の確定要件（確定設計）

**実装後**に、少なくとも次を確認する（本節は要件のみ。**test 追加は未着手**）。

**共通判定の単体 test:** A→B 直後の B→A 禁止、A→B 後の B→C 許可、禁止 False で B→A 許可、平行な複数 B→A をすべて禁止、一方通行で逆なしは影響なし、self-loop は判定対象外。

**通常走行:** hard deterministic、通常確率選択、候補 2→1、合法候補 0 件、links_prefer、links_avoid、specified_route、origin、destination、dead end、trip abort。

**TVT-MP Candidate局所計算:** 順位確定対象の**保存済み進路**合法／禁止、順位確定対象外の baseline **保存済み進路**合法／禁止、**仮進路**、仮進路合法 0 件、buyer／seller／nonparticipating を含む全役割。

**BATCH Level 2:** 固定進路合法／禁止、仮進路 Uターン 除外、合法 0 件。

**複製・統合:** dill／World copy で Node 属性保持、signalized UXsim、FCFS、TVT-MP 実World、**baseline** fork、**Candidate局所計算**、BATCH service queue、transfer 直前の防御検査。

**正式 trial 監査（新規 scenario・新規 output directory）:** 内部 Node 即時Uターン Vehicle 数 **0**、事象数 **0**；**外部24 OD Node** は禁止監査対象外と明示；`route_audit_identity` 上の内部 Node 逆方向隣接対 0；full completion、traffic clearance、FIFO、transaction 監査；**AWT**、**AWWT**、Route-Conditional AWT／AWWT、actual travel time、detour、FCFS 比遅延 p90／p95／p99／最大、120 秒超／180 秒超、VOT 上位 10％／1％。

**既存 600秒・50秒 output は変更しない。**

### 32.41.14 実装単位と順序（確定設計）

実装は次の順を**基本**とする（**実装指示は本節では出さない**。未着手）。

1. Node 属性と**共通判定** helper。
2. 通常走行の次 Link 選択（`route_next_link_choice()`）への接続。
3. 共通判定、通常選択、合法候補 0 件、**common-seed RNG**、World copy の単体 test。
4. **Candidate局所計算**の**保存済み進路**検査。
5. Candidate 局所計算の**仮進路**候補除外。
6. **BATCH Level 2**の固定進路検査。
7. BATCH Level 2 の仮進路候補除外。
8. transfer 直前の薄い防御検査。
9. 方式別の小規模統合 test。
10. **既存 runner を変更せず**、新規 runner で内部 36 Node の禁止を有効化。
11. 再実験、Uターン 0 監査、全評価指標の比較。

BATCH 本体大規模改修、BATCH ベース TVT-MP、全 World 仮想 BATCH は**同時実装しない**。

### 32.41.15 状態と次作業（確定）

| 項目 | 状態 |
|------|------|
| 影響範囲調査 | 完了 |
| 反証レビュー | 完了 |
| **実装前確定設計**（本節） | **確定** |
| production | **未変更** |
| 実装 | **未着手** |
| test 追加 | **未着手** |
| 新規 runner 作成 | **未着手** |
| 再実験 | **未着手** |
| 既存 600秒・50秒 runner／output／analysis | **変更しない** |

**次の作業.** 確定設計に基づく**実装単位 1**（Node 属性と**共通判定** helper）からの実装である。実装では Cursor を活用する。

**実装着手のゲート（確定）。** **文書の独立確認**（利用者 Terminal での diff と内容確認、Copilot による独立確認）、**コミット**、**push** を完了するまで、**コード実装へ進んではいけない**。

### 32.41.16 §32.40.10 から引き継ぐ未確定（本節で未確定のまま）

次は本節でも**確定していない**。実装時に決める。

- 設定 API の正式名と一括設定 helper の有無
- 例外メッセージの最終英文／和文テンプレート
- 新規 trial を production 変更として行うか、試験用分岐か（傾向は production 本体＋新規 runner）
- 正式監査 JSON のキー名（内部 Uターン 0 の保存形式）

**検索語:** §32.41、実装前確定設計、共通判定、fail-fast、保存済み進路、仮進路、Candidate局所計算、BATCH Level 2、route_next_link_choice、common-seed RNG、内部36 Node、外部24 OD Node、全車両、TVT取引当事者、未実装、実装単位1、§21.9.42

## 32.42 新BATCH設計再検討、到着前確定型の不採用、混合運用とフリーライダー仮説の保留（2026-12-23）

執筆日は 2026-12-23 である。本節は **§32.22**・**§32.23** の後続記録である。形成規則の最詳細正本は `ORDER_EXCHANGE_PHASE4-6_BATCH_PROCESSING_DESIGN_NOTES.md` **§1H.28** のままである。今回の設計判断と未採用構想の詳細は同メモ **§1H.30** である。進捗は `ORDER_EXCHANGE_PROGRESS_5.md` **§14** である。

本節は、今回明示的に変更していない既存確定設計を再設計しない。**§32.22**・**§32.23**・**§1H.28**・**§1H.29** の本文は削除しない。旧方針が当時の記録である箇所には、最新参照先を追記した。

本節の追記では production、runner、test、研究 output を変更していない。新 BATCH は未実装である。Git 操作、branch 作成・切替は行っていない。今回は新しい研究メモファイルを作成しない。将来の新 BATCH 実装段階では、専用実装メモを作成する選択肢を残す。

### 32.42.1 位置づけと研究目的

主要比較対象は FCFS・BATCH・TVT-MP である。TVT-MP の 3,000台正式評価と追加分析は第6巻 **§22**・**§23** まで進んだ。BATCH 本格改修は未着手であった。本研究で BATCH を比較対象に戻す理由は、単に平均 AWT を競うためだけではない。

- FCFS は先着順の基準である。
- 新 BATCH は、到着順位と通過見込みに基づき、ネットワーク相互作用を見て形成する交通効率側の方式である。
- TVT-MP は VOT に基づく順位交換と金銭補償を行う。

長期構想として、新 BATCH で全体効率を改善し、TVT-MP で価値交換を行う混合運用がある。しかし初期実装で混合を同時に入れると、§1H.28 の新 BATCH 自体の正確性が未確認のまま、相互依存する将来制御の問題まで抱え込む。そのため今回は、全対象 Node を新 BATCH とする単独実装を先に置く。

3,000台・即時 Uターン禁止・DUO 50秒の最新 AWT は、FCFS 453.105秒、TVT-MP 373.4413333333333秒である（第6巻 §22）。TVT-MP は FCFS より短い。これは現行 FCFS ベース TVT-MP の観測であり、BATCH 導入後の追加改善幅ではない。§23 は、高 VOT が Buyer 優勢、低 VOT が Seller 優勢であること、および参加車両便益を時間短縮だけで評価しないことを記録している。混合運用のフリーライダー評価では、この区別を維持する。

### 32.42.2 今回確定した実装方針

1. 現行 BATCH は変更せず保存する。現行 BATCH も研究上成立し得る独立した形成方式である。
2. 新 BATCH は **§1H.28** の全 World 仮想計算型 BATCH を基本設計として実装する。
3. 最初の新 BATCH 評価では、全対象 Node を新 BATCH 方式とする。TVT-MP との交差点別混合は初期実装の対象外とする。
4. 新 BATCH の Trigger は、実時刻 T に到着済み・未割当の先頭 Vehicle とする。
5. 全 World 仮想計算は実時刻 T の snapshot から開始する。**§1H.28** の horizon 30、早期終了、Level 1 fallback、既存 assignment 維持、T 以後の仮想 World 内新規 BATCH 形成禁止等を維持する。
6. `max_batch_size=1` の新 BATCH と FCFS の完全一致性を要求する。これは新 BATCH 実装の重要な正確性検証契約である。
7. 現行 BATCH と新 BATCH を、同一 commit、同一 network、同一需要、同一 seed 等で選択実行して比較できる構造を基本とする。
8. 新 BATCH の正確性、交通効率、計算負荷を評価してから正式採用を判断する。
9. 新 BATCH が優れていれば、将来的に現行 BATCH の runtime 経路を不要と判断する可能性がある。比較評価前には削除しない。
10. Git ブランチを分離するかどうかは実装開始直前に判断する。今回は branch 作成・切替を行わない。

**§32.23** の「seed／RNG 受入れ commit から BATCH branch を派生させる」「branch 作成は未実施」は 2026-11-22 時点の記録である。seed／RNG 改修はその後完了した。現行 BATCH 保全、`order_control_type="batch"` を黙って置換しないこと、採否3分類、比較評価前に旧経路を削除しないことは維持する。

### 32.42.3 維持する §1H.28 契約

次を維持する。詳細は **§1H.28** および本巻 **§32.22.3**・**§32.22.5** を参照する。本節で再定義しない。

- 全 World 仮想計算、Node 間交通相互作用、実 World 時刻 T の snapshot
- T-1 までの確定済み BATCH assignment と service queue 維持
- T 以後の仮想 World 内新規 BATCH 形成禁止
- 既存 service queue の条件付き優先、未割当 Vehicle の一時 FCFS
- 各 Node の到着済み・未割当 1 位 Trigger、各 Node につき 1 つの t、同時到着 2 位以下の個別 t を導入しない
- horizon 30、全 Trigger 解決後の早期終了、未解決 Node の Level 1 fallback、Level 0 fallback 不使用
- clearance=0 の新 Level 1 t=1、clearance=1 の新 Level 1 t=1 または 2
- 形成範囲は時刻 T の実 World 位置、対象距離 = (t-1)×DELTAT×u、`earliest_arrival_timestep` を新形成範囲に使わない
- 全 World 仮想到着順位と保存済み arrival tiebreaker、max_batch_size と未割当の翌 timestep 再評価、同一 Visit の arrival tiebreaker 不変
- N=1 対 FCFS 完全一致、評価終了時点からの内部 horizon 確保
- 仮想対実績を予測精度評価しない、BATCH 形成手順の監査
- seed／RNG 改修後の正式状態を利用する

### 32.42.4 到着前確定型 BATCH を採用しない理由

従来設計は、Trigger が実時刻 T にすでに到着済みであるときに、T の snapshot から全 World 仮想計算を始める。代替案は、T 時点では未到着でも、T+3 または T+6 以内に到着すると予測される未割当 Vehicle を Trigger 候補とし、到着前に正式 BATCH を確定する。この 2 つの T は別概念である。

検討した動機は三つある。第一に、到着後計算の wall-clock 時間が実制御遅延になり得る。第二に、到着時点で assignment が確定している方が実制御として望ましい可能性がある。第三に、TVT-MP の 6 timestep 窓と全 World 計算基盤を共通化したい。BATCH は経済取引を検討しないので、窓は 3秒程度で足りるかもしれない、という見立てもあった。

ただし、シミュレーション timestep と wall-clock time は異なる。到着後仮想計算が、シミュレーション上の停止を必ず意味するわけではない。実用上の必要性は、新 BATCH の計算時間を測ってから判断する。BATCH 窓 3秒と TVT-MP 窓 6秒でも、snapshot、World copy、前進、到着・通過収集の基盤は共通化し得る。共通化するのは基盤であり、意思決定規則ではない。

不採用の理由は、予測順位と実到着順位の相違、予測進路変更、到着前正式 assignment の拘束、N=1 対 FCFS 完全一致性の喪失可能性、対象距離式の再検討、未到着 Trigger の Level 1 fallback 再設計、既存 service queue との接続、仮想計算負荷、実装と検証の複雑化である。特に N=1 一致性は §1H.28 以来の正確性契約であり、到着前確定は FCFS の到着済み先頭処理と形成時点がずれ得る。対象距離式と Level 1 は到着済み Trigger を前提に確定している。

結論: 到着前確定型は採用しない。新 BATCH の交通効率と計算負荷を確認した後に、必要性と実現可能性を再検討する。将来拡張の可能性は残すが、今回の実装に将来用の未確定分岐や設定を先取りしない。

### 32.42.5 混合運用、相互依存、フリーライダー仮説

交差点別混合の例は、Node A 新 BATCH、Node B TVT-MP、Node C 新 BATCH、Node D TVT-MP である。同一 Node で両方式を同時実行する構想ではない。目的は、新 BATCH で全体効率を改善し、TVT-MP で VOT 交換と補償を行い、FCFS ベース TVT-MP の追加的効率改善を BATCH 導入で限定できれば、非参加車両のフリーライディング便益を抑えられるかもしれない、という仮説である。この仮説は未検証である。

フリーライダー評価では、非参加車両が取引対価を負担せずに得る追加的便益を重視する。参加車両の便益を時間短縮量だけで評価しない。Buyer は短縮の対価を支払い、Seller は遅延受入れの補償を受ける。実現利益は時間価値の変化と金銭移転を合わせて評価する。BATCH により TVT-MP の追加的 AWT 改善が小さくなっても、Buyer 支払、Seller 補償、取引機会、参加車両の実現利益の変化は別評価である。ネットワーク全体の AWT 改善幅だけでは、フリーライダー緩和を判断できない。

技術的には、TVT-MP baseline は将来の追加 TVT 取引を行わない参照交通であり、新 BATCH 仮想計算は将来の追加 BATCH 形成を行わない参照交通である。混合では、TVT-MP baseline 中に BATCH Node の将来形成を許すか、新 BATCH 仮想計算中に TVT-MP Node の将来取引を許すか、が問題になる。将来の TVT 取引は下流 BATCH 到着を変え、将来の BATCH 形成は下流 TVT-MP 到着と取引価値を変え得る。相互依存は関数の再帰呼出しではなく、将来の制御判断そのものの依存である。同時再現は負荷と複雑性が大きい可能性がある。構造的不可能とは証明されていない。

候補 A（両方停止）、B（TVT 停止・BATCH 継続）、C（BATCH 停止・TVT 継続）、D（両方継続）は、いずれも開始時点までの確定済み順位と assignment／queue を取り消さない。A は単純だが相手方式の将来影響を欠く。B と C は非対称である。D は実交通に近い可能性があるが相互依存が大きい。今回 A〜D はいずれも正式採用しない。混合のために現行 TVT-MP や新 BATCH の baseline 契約を変更しない。将来必要なら相手方式の平均通過時間・順位変化等の近似を検討するが、近似方法も未設計・未採用である。

### 32.42.6 コード確認の範囲と限界

確認した原典は `uxsim/uxsim.py` の `Node.transfer()`、`transfer_batch()`、`form_order_control_batch()`、および `uxsim/order_control_baseline_driver.py` の `_prepare_baseline_fork()` である。

確認済み: `Node.transfer()` は `order_control_type` で FCFS、BATCH、TVT-MP、通常 merge を分岐する。全 World baseline は実 World snapshot から fork する。TVT-MP 確定順位を適用する baseline 設定がある。`transfer_batch()` は条件を満たすと `form_order_control_batch()` を呼ぶ。したがって fork 内で通常 BATCH transfer を行うと、新規 BATCH 形成へ進むコード経路が存在する。

未確認: TVT-MP baseline 内の BATCH Node 処理の正しさ、fork 内の assignment と service queue 維持、fork 内新規 BATCH 形成の禁止・許可条件、新 BATCH 仮想計算と TVT-MP baseline の相互依存の扱い。

コード検索だけで混合運用の正しさを証明したとは書かない。

### 32.42.7 混雑度切替と BATCH ベース TVT-MP

混雑度切替は、低混雑で全対象 Node を TVT-MP、高混雑で全対象 Node を新 BATCH とする代替構想である。交差点別混合より全 World 計算の方式を統一しやすい可能性がある。しかし混雑度指標、閾値、頻繁切替の抑制、確定済み順位と queue の引継ぎ、切替前後の Vehicle、参加誘因、フリーライダー効果は未確定・未設計・未検証である。緩和できないと断定しないが、交差点別混合とは参加誘因への作用が異なり得る。今回の実装対象外とする。

BATCH の効率的順位を baseline とし、その上に VOT 取引を重ねる構想は理想形だが、アルゴリズム未設計である。中間案として交差点別混合を検討したが、相互依存の難題がある。BATCH ベース TVT-MP は未採用・未実装・未検証の長期構想として保持する。

### 32.42.8 未確定事項と再開

未実装・未確定として維持する。

- 新 BATCH production 実装、N=1 対 FCFS 回帰、交通効率、計算負荷
- 新 BATCH の正式採用
- 到着前確定型の再評価（新 BATCH 評価後）
- 混合運用の仮想計算条件 A〜D、近似方法
- 混雑度切替、BATCH ベース TVT-MP
- branch 分離の要否（実装開始直前）
- 専用実装メモを作るか否か（実装開始時の選択肢）

次の作業は、§1H.28 の全 World 仮想計算型新 BATCH を全対象 Node 新 BATCH 条件で実装・検証することである。現行 BATCH 維持、N=1 一致性、既存 seed／RNG、新旧比較可能性、計算時間測定、既存契約の不用意な変更禁止を守る。その後に採否、到着前確定型、混合・切替・BATCH ベース TVT-MP を再検討する。

参照:

- 形成規則: BATCH メモ **§1H.28**
- 保全と比較: BATCH メモ **§1H.29**
- 今回の詳細判断: BATCH メモ **§1H.30**
- 本節: **§32.42**
- 進捗: `ORDER_EXCHANGE_PROGRESS_5.md` **§14**
- TVT-MP／FCFS 最新評価: 第6巻 **§22**・**§23**

**検索語:** 新BATCH、全World仮想計算型BATCH、§32.42、§1H.30、現行BATCH保全、全対象Node新BATCH、到着前確定型、N=1対FCFS、交差点別混合、フリーライダー、Buyer支払、Seller補償、実現利益、baseline相互依存、仮想計算条件A-D、混雑度切替、BATCHベースTVT-MP、専用実装メモ、branch分離は実装直前、未実装、未採用

## 第6巻への参照（2026-12-14）

本巻は歴史的記録として維持する。本文は削除しない。§32.41.15 の「production 未変更」「実装未着手」は 2026-12-09 時点の状態である。

即時Uターン禁止改修の実装単位1〜9の最新実装・検証状態は `ORDER_EXCHANGE_TIME_VALUE_TRANSACTION_DESIGN_NOTES_6.md` を参照する。進捗は `ORDER_EXCHANGE_PROGRESS_5.md` を参照する。**追記（2026-12-23）:** 新 BATCH 設計再検討は本巻 **§32.42**。第6巻は即時Uターン禁止と 3,000台正式評価の記録であり、BATCH 形成契約の正本ではない。
