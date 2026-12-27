# ORDER_EXCHANGE_NEW_BATCH_IMPLEMENTATION_NOTES

作成日: 2026-12-27

本ファイルは、新 BATCH の実装・検証に関する詳細な技術記録の正本である。

新 BATCH の確定研究設計そのものの正本ではない。形成規則と仮想計算契約の正本は、引き続き `ORDER_EXCHANGE_PHASE4-6_BATCH_PROCESSING_DESIGN_NOTES.md` **§1H.28** である。現行 BATCH 保全と比較方針は同メモ **§1H.29**、2026-12-23 の採否と実装再開方針は同メモ **§1H.30** である。全体接続は `ORDER_EXCHANGE_TIME_VALUE_TRANSACTION_DESIGN_NOTES_5.md` **§32.22**・**§32.23**・**§32.42** である。進捗要約は `ORDER_EXCHANGE_PROGRESS_5.md` **§14** および本記録後の **§17** である。

本ファイル作成時点で、新 BATCH は未実装である。今回記録する検証は、現行 BATCH の同一 timestep 内再形成に関する production 原典確認と小規模実動作確認である。新 BATCH の実装完了、動作検証完了、正式採用とは書かない。

---

## 1. 文書の目的と正本関係

### 1.1 目的

本メモの直接目的は、現行 BATCH の同一 timestep 内再形成について、production 原典と実動作検証で確認した事実を詳細に残し、今後の全 World 仮想計算型新 BATCH 実装へ安全に引き継ぐことである。

新 BATCH の基本研究設計はすでに確定している。本メモは設計を白紙から再検討しない。既存の確定仕様を変更しない。

### 1.2 文書分担

| 文書 | 役割 | 今回の扱い |
| --- | --- | --- |
| `ORDER_EXCHANGE_PHASE4-6_BATCH_PROCESSING_DESIGN_NOTES.md` | 現行 BATCH と新 BATCH の確定研究設計、設計判断の経緯、歴史的記録の正本 | 必要最小限の参照・要約のみ追記。§1H.28〜§1H.30 本文は削除・書換えしない |
| `ORDER_EXCHANGE_TIME_VALUE_TRANSACTION_DESIGN_NOTES_5.md` | TVT-MP と BATCH 全体設計の確定記録・歴史的記録 | 今回変更しない |
| `ORDER_EXCHANGE_TIME_VALUE_TRANSACTION_DESIGN_NOTES_6.md` | TVT-MP 研究の新しい記録先 | 今回の検証は現行 BATCH 固有のため追記しない |
| 本ファイル | 新 BATCH の実装構造、コード調査、実装判断、詳細検証、未解決事項、再開に必要な技術情報の正本 | 新規作成 |
| `ORDER_EXCHANGE_PROGRESS_5.md` | 検証結果、新メモ設置、実装準備状況、次作業の進捗要約 | §14 との関係が分かる追記。§15・§16 と §1 の文献記述は変更しない |

既存 BATCH 詳細メモは約 8,650 行、TVT-MP 設計第5巻は約 20,110 行である。今後の新 BATCH 実装記録でこれらをさらに大きくしない。確定設計の全文複製は本メモへ行わない。

### 1.3 読み方

- **確定事実:** production 原典、確定設計、今回の小規模検証で確認した内容。
- **採用済み方針:** 研究上すでに採用されている方針。実装構造の詳細が未確定でも、方針自体は採用済みである。
- **未確定事項:** 実装前に確認または設計が必要な項目。本メモで勝手に確定しない。
- **推奨:** 今後の実装準備で検討すべき事項。確定仕様ではない。

古い記述と最新方針が異なる場合は、最新の確定設計を優先する。歴史的記録は削除しない。

### 1.4 検索語

BATCH再形成、同一timestep、Trigger除外、blocked_inlinks、全方向候補抽出、max_batch_size、service unit、service queue、全World仮想計算、N=1対FCFS完全一致、zero-service、Trigger候補、BATCH構成員、`transfer_batch`、`form_order_control_batch`、`get_order_control_batch_candidates_by_inlink`、A案、再形成ごとの全World仮想計算、現行BATCH保全、新BATCH未実装

---

## 2. 新BATCHの確定研究契約

以下は確定済み事項の概要である。詳細な規則は BATCH 詳細メモ **§1H.28** を参照する。本節で契約を再定義しない。

- 現行 BATCH を変更せず、比較対象として保存する。
- 新 BATCH は別方式として追加する。
- 新旧 BATCH を同じコード状態で切り替えて比較する。
- 新 BATCH は全 World 仮想計算を使用する。
- Node 別に独立した仮想 World を作らない。
- 実時刻 T の実 World snapshot を基準とする。
- 最初は全対象 Node を新 BATCH 方式とする。
- 実際に到着済みの未割当 Vehicle から Trigger を選ぶ。
- Trigger の仮想通過時間を基準に形成範囲を決める。
- 形成範囲は実 World 位置と自由流速度を使用する。
- 仮想到着順位は全 World 仮想計算から取得する。
- 方向別 BATCH は最大 N 台とする。
- N=1 対 FCFS 完全一致を要求する。
- 到着前確定型 BATCH は初期実装に含めない。
- TVT-MP との混合運用は初期実装に含めない。
- signalized UXsim との交通効率比較は維持する。

維持する §1H.28 契約の一覧は **§1H.30.3** および第5巻 **§32.42.3** にもある。horizon 30、早期終了、Level 1 fallback、Level 0 不使用、対象距離式、T 以後の仮想 World 内新規 BATCH 形成禁止、既存 assignment と service queue の維持は、本メモ作成時点でも確定契約である。

新 BATCH は現時点で未実装である。今回の現行 BATCH 検証を、新 BATCH の実装完了や動作検証と混同しない。

---

## 3. 現行BATCHと新BATCHの実装境界

### 3.1 現行 BATCH

現行 BATCH は production に実装済みである。Node の `order_control_type="batch"` は、現行 BATCH を意味する。`Node.transfer()` から `transfer_batch()` へ分岐する。t_trigger は Level 0 / 1 / 2 を持つ。Level 2 は Node 局所の mimic World である。

現行形成範囲は、保存済み `earliest_arrival_timestep <= t_trigger` を使う。新 BATCH の形成範囲は、実 World 位置と自由流速度、および Trigger の仮想通過時間を使う。両者を同一視しない。

### 3.2 新 BATCH

新 BATCH は未実装である。`order_control_type="batch"` を黙って新 BATCH へ置換しない。新方式は明示的な独立経路として追加する方針である（BATCH 詳細メモ §1H.29、§1H.30）。

現行 BATCH の Level 2 mimic が実装済みであることと、新 BATCH の全 World 仮想計算が実装済みであることを混同しない。

### 3.3 今回の検証が境界に与える意味

今回確認したのは、現行 BATCH の `transfer_batch()` が同一 timestep 内で BATCH 再形成を繰り返し得ること、および Trigger 除外と BATCH 構成員抽出が別処理であることである。これは現行方式の事実である。新 BATCH が同じ再形成制御をそのまま使うかどうかは、実装構造の未確定事項である。ただし、再形成が起きると assignment と service queue が変わるという事実は、新 BATCH の全 World 仮想計算の初期状態設計に影響する。

---

## 4. 既存コードの再利用可能性

調査対象は `uxsim/uxsim.py`、`uxsim/order_control_batch_level_2_reference.py`、`uxsim/order_control_baseline_driver.py` である。以下は読取り調査に基づく暫定判断であり、再利用可能性を確定済みとは書かない。

### 4.1 現行 BATCH 形成・通過の関数

| 関数 | 現行の役割 | 新 BATCH での暫定位置づけ |
| --- | --- | --- |
| `get_order_control_batch_trigger_candidates()` | `incoming_vehicles` から、`route_next_link` があり未割当の Vehicle を、到着順位で並べて返す | Trigger 選定の再利用を優先して検討する。新方式でも到着済み・未割当が契約である |
| `get_order_control_batch_candidates_by_inlink()` | 全 inlink を走査し、未割当 suffix から `earliest_arrival_timestep <= t_trigger` の連続範囲を抽出する | 新方式の候補抽出としてはそのまま使えない。形成範囲の規則が異なる |
| `get_ordered_order_control_batch_candidates_by_inlink()` | Trigger 方向を先頭にし、他方向を snapshot estimated arrival で並べる | 既存の候補順位付けである。新 BATCH の仮想到着順位と混同しない |
| `apply_order_control_batch_max_size()` | 方向ごとに最大 N 台。ある方向が N に達したらその形成処理を終了する | 再利用を優先して検討する。ただし入力の方向別候補順序が新規則と一致するかは実装前に確認が必要 |
| `register_order_control_batch_service_units()` | 方向別群を正式 service unit として登録し、assignment と visit_id を記録する | 再利用を優先して検討する |
| `form_order_control_batch()` | Trigger 選定、t_trigger 推定、候補抽出、順序付け、max size、登録を 1 回行う | 現行形成の統括関数である。新方式の形成契約とは入力が異なるため、専用処理が必要か実装前に確認する |
| `_build_batch_trigger_snapshot_keys()` | `transfer_batch()` 開始時点の未割当 Trigger 候補の `(vehicle.id, visit_id)` 集合を作る | 同一 timestep 内再形成制御の再利用を優先して検討する |
| `_filter_batch_trigger_candidates_for_reformation()` | snapshot 外の候補と、`blocked_inlinks` 上の候補を Trigger から除外する | Trigger 除外の現行規則である。候補抽出への除外ではない |
| `_get_reformation_eligible_trigger_candidates()` | 上記 filter を適用した Trigger 候補を返す | 再形成可否判定の再利用を優先して検討する |
| `_batch_reformation_clearance_stop()` | 既に serve した後、適格 Trigger が方向転換 clearance で止めるべきかを返す | 再利用を優先して検討する |
| `_count_snapshot_batch_assignments()` | snapshot 内 Vehicle の assignment 数を数える | 再形成が新規 assignment を増やしたかの検査に使われている |
| `_serve_order_control_batch_service_queue_internal()` | service queue を処理し、未到着待ち、clearance、通常物理制約、blocked_inlinks を区別する | service queue 処理と物理通過処理の再利用を優先して検討する |
| `serve_order_control_batch_service_queue()` | 内部 serve を空の blocked 集合で呼び、通過台数だけ返す | 公開 serve。再形成ループは `transfer_batch()` 側にある |
| `transfer_batch()` | 同一 timestep 内の形成と通過、zero-service 時の再形成を統括する | 同一 timestep 内再形成制御の中核。新方式との接続方法は未確定 |

### 4.2 全 World baseline 基盤

| 関数 | 所在 | 現行の役割 | 新 BATCH での暫定位置づけ |
| --- | --- | --- | --- |
| `serialize_baseline_real_world_snapshot()` | `order_control_baseline_driver.py` | 実 World snapshot の直列化 | 全 World snapshot/copy の再利用範囲は未確定。調査対象である |
| `build_baseline_fork_from_serialized_world()` | 同上 | 直列化 snapshot から fork World を構築する | 同上 |
| `run_snapshot_fixed_baseline_fork()` | 同上 | snapshot 固定 baseline fork を実行する | TVT-MP 用基盤である。新 BATCH の全 World 仮想計算と同一とは限らない |
| `run_snapshot_fixed_baseline_fork_with_tvt_rank_ledger_registration()` | 同上 | TVT 順位台帳登録付き baseline fork | TVT-MP 固有。新 BATCH 初期実装へ黙って接続しない |

### 4.3 Level 2 mimic

`uxsim/order_control_batch_level_2_reference.py` は、現行 BATCH の Node 局所 mimic による t_trigger 推定である。新 BATCH は全 World 仮想計算を使う。Level 2 mimic を新方式の仮想計算そのものとして再利用する、とは書かない。

### 4.4 暫定判断の要約

**新 BATCH 専用処理が必要（暫定）:**

- 全 World 仮想計算
- Trigger 通過時刻の取得
- 形成対象距離の計算
- 新方式の候補抽出
- 仮想到着順位による候補順位付け

**再利用を優先して検討:**

- Trigger 選定
- max_batch_size 適用
- service unit 登録
- service queue 処理
- 物理通過処理
- 同一 timestep 内再形成制御

特に次を混同しない。

1. 既存の候補順位付け（Trigger 方向優先 + snapshot estimated arrival）と、新 BATCH の仮想到着順位。
2. 既存の候補抽出（`earliest_arrival_timestep`）と、新 BATCH の形成対象距離。
3. `order_control_type="batch"` の現行意味と、新 BATCH の独立経路。

既存 `apply_order_control_batch_max_size()` が期待する方向別候補順序と、新 BATCH の確定形成規則との整合性は、実装前に確認が必要である。

---

## 5. 現行BATCHの同一timestep内再形成アルゴリズム

本節は、現行 production `Node.transfer_batch()` とその下位関数の処理順を記録する。新 BATCH の仕様ではない。

### 5.1 呼出し開始時

`transfer_batch()` は次を初期化する。

1. `_build_batch_trigger_snapshot_keys()` で、呼出し開始時点の到着済み・未割当・`route_next_link` あり・current visit が当該 Node の Trigger 候補キー集合を作る。
2. `blocked_inlinks = set()` とする。
3. `max_form_iterations = len(trigger_snapshot_keys)` とする。
4. `form_iterations = 0`、`transferred_vehicle_count = 0`、`served_this_call = False` とする。

以後の再形成 Trigger は、この開始時点 snapshot に含まれる Visit に限定される。形成途中で新たに到着した Vehicle を、同じ `transfer_batch()` 呼出しの再形成 Trigger に加えない。

### 5.2 Trigger 選定

到着済み・未割当 Vehicle から選定する。順位キーは current visit の `arrival_time`、保存済み `arrival_tiebreaker`、Vehicle ID である。

`form_order_control_batch()` 内では、まず `get_order_control_batch_trigger_candidates()` を呼ぶ。`blocked_inlinks` または `trigger_snapshot_keys` が渡されていれば、`_filter_batch_trigger_candidates_for_reformation()` で絞り込む。filter は次を除外する。

- snapshot に含まれない Visit
- `blocked_inlinks` に含まれる inlink 上の Vehicle

filter 後の先頭が、その形成回の Trigger である。

重要な区別: この除外は **Trigger 候補からの除外** である。BATCH 構成員からの除外ではない。

### 5.3 1回の形成

1. 1 つの Trigger から `_resolve_order_control_batch_t_trigger()` で `t_trigger` を推定する。現行 Level 1 は clearance を考慮する。Level 2 は Node 局所 mimic を使う。今回の小規模検証は Level 1 である。
2. `get_order_control_batch_candidates_by_inlink(t_trigger)` が、対象 Node の **全 inlink** から候補車両を抽出する。未割当 suffix の先頭から、`earliest_arrival_timestep <= t_trigger` を満たす連続範囲である。未到着 Vehicle も含み得る。
3. 方向別の物理 FIFO を維持する。候補リストは inlink.vehicles の順序と一致しなければならない。
4. `get_ordered_order_control_batch_candidates_by_inlink()` が、Trigger 方向を最初に処理する。その他の方向は、既存の snapshot estimated arrival 規則で並べる。
5. `apply_order_control_batch_max_size()` が、各方向で最大 N 台を選定する。ある方向の候補数が N 未満なら全台を含め、次方向へ進む。ある方向が N 台以上なら、その方向の先頭 N 台だけを含め、**その形成処理を終了する**。後続方向は、その回の形成では見ない。
6. `register_order_control_batch_service_units()` が、選定した方向別車両群を正式な service unit として登録する。各方向群に新しい `batch_id` を付け、service queue へ追加する。

`blocked_inlinks` は Trigger filter に渡される。候補抽出関数 `get_order_control_batch_candidates_by_inlink()` へは渡されない。

### 5.4 通過

`_serve_order_control_batch_service_queue_internal(shared_blocked_inlinks)` が、登録済み service queue を順番に処理する。

区別する停止理由:

- **未到着待ち (`arrival_wait_stop`):** 先頭 Vehicle が `incoming_vehicles` にいない。後続 unit へ進まない。
- **clearance 停止 (`clearance_stop`):** 方向転換 clearance 未充足。後続 unit へ進まない。clearance は通常物理制約より先に判定する。
- **通常物理制約:** inlink 物理先頭、容量、outlink 入口空間など `_can_transfer()` が偽。

通過 0 台で通常物理制約により停止した方向は、`shared_blocked_inlinks` へ追加される。同じ呼出し内では、その inlink の後続 service unit を再評価しない。通過 0 台のあいだは、別方向の後続 service unit を試す場合がある。これが **既存 service unit の別方向通過試行** である。

1 台以上通過した場合、その timestep の追加形成を終了する。同一 BATCH の後続が通れなくなっても、別方向へ通過権利を移さない。

### 5.5 再形成

`transfer_batch()` のループは、次をすべて満たすとき、同一 timestep 内で追加形成を検討する。

- 直前の serve で通過 0 台
- clearance 停止ではない
- 未到着待ちではない
- 開始時点 snapshot の未割当 Trigger 候補が、blocked でない方向に残っている
- `form_iterations < max_form_iterations`

再形成 Trigger は、処理開始時点の snapshot 候補に限定される。`blocked_inlinks` に含まれる方向の Vehicle は、再形成 Trigger として選択しない。

ただし、blocked_inlinks は候補抽出関数へ直接渡されない。したがって、Trigger から除外された方向の未割当 Vehicle も、別方向 Trigger による再形成で BATCH 構成員となる可能性がある。この点は今回の実動作検証で確認済みである。

再形成が形成したのに snapshot assignment 数が増えなければ、`ValueError` で停止する。上限に達しても適格 Trigger が残れば、同じく `ValueError` で停止する。

正常終了時、`incoming_vehicles` を空にする。例外時は空にしない。

### 5.6 重要な区別（具体例）

**区別 A: Trigger 除外と BATCH 構成員抽出は同義ではない。**

例: 東方向 E1 が Trigger になり、E1〜E3 が登録され、東が blocked になったあと、西の W1 が再形成 Trigger になる。E4 は東に残る未割当 Vehicle である。E4 の inlink は blocked なので、E4 は再形成 Trigger にはなれない。しかし候補抽出は全 inlink を見る。E4 の earliest が再形成の t_trigger 以下なら、E4 は候補として抽出され得る。今回の検証では、E4 は実際に抽出され、batch_id=2 の構成員として登録された。

**区別 B: 既存 service unit の別方向通過試行と、新 Trigger による追加 BATCH 形成は別処理である。**

例: 最初の形成で東 unit（E1〜E3）だけが登録されたとする。最初の serve は東先頭 E1 が容量不足で通れない。通過 0 台なので東を blocked にする。この時点で queue に西 unit がまだ無ければ、serve は西を通過させられない。その後の再形成が西 unit を新規登録する。次の serve で、blocked の東 unit を飛ばし、新規の西 unit を試す。

前者が「すでに登録済みの別方向 unit を同じ serve 内で試す」処理であり、後者が「通過 0 台のあと新しい Trigger で BATCH を追加形成する」処理である。今回の検証では、最初の形成が東 N=3 で打ち切られたため、最初の serve 時点の queue には西 unit が無かった。西の登録は 2 回目の形成で初めて行われた。

### 5.7 現行 Level と再形成

zero-service 追加形成の反復制御は、t_trigger Level 1 固有ではない。trigger snapshot、blocked_inlinks、clearance 停止、arrival wait 停止の意味は Level 2 でも維持する、と BATCH 詳細メモ §1H.25 に記録がある。今回の小規模検証は Level 1 で行った。Level 2 での同一条件再確認は、今回の test 範囲外である。

---

## 6. 今回の小規模実動作検証

### 6.1 検証ファイルと条件

検証ファイル: `tests/test_batch_same_timestep_reformation.py`

条件:

- 2 本の inlink を持つ BATCH Node
- `batch_size=3`
- t_trigger Level 1
- 同一 timestep T=11
- 東方向 FIFO: E1、E2、E3、E4
- 西方向 FIFO: W1、W2
- 東方向の下流 Link 入口容量は 0
- 西方向は通過可能
- 最初の Trigger は E1

test は production の `transfer_batch()` を 1 回呼び出す。`World.exec_simulation()` 全体は実行していない。車両位置、Visit、到着時刻、Link 容量は test 側で手動設定している。production への instrumentation は追加していない。test 側 wrapper で、形成、候補抽出、登録、service queue 処理を観測した。

### 6.2 最初の形成

- Trigger: E1
- 候補抽出:
  - east_in: E1、E2、E3、E4
  - west_in: W1、W2
- 正式登録:
  - batch_id=0、east_in: E1、E2、E3
- N=3 に達したため、最初の形成はここで終了する。
- E4、W1、W2 は未割当で残る。

原因: `apply_order_control_batch_max_size()` は、Trigger 方向 east_in の候補が 4 台あり N=3 以上なので、先頭 3 台だけを選び、その形成回を終了する。west_in の W1、W2 は最初の形成では登録されない。

### 6.3 最初の通過処理

- 東方向は下流容量不足により通過 0 台。
- east_in が blocked_inlinks へ追加される。

原因: serve は queue 先頭の東 unit を見る。E1 は到着済みで clearance も問題ないが、east_out の `capacity_in_remain=0` により `_can_transfer()` が偽となる。この時点の通過台数は 0 なので、east_in を blocked にし、同じ東 inlink の再評価はしない。queue にはまだ西 unit が無い。

### 6.4 2回目の形成

- 同じ T=11 で追加形成が発生する。
- 再形成の適格 Trigger 候補: W1、W2
- 実際の Trigger: W1
- blocked_inlinks: east_in
- 候補抽出:
  - east_in: E4
  - west_in: W1、W2
- 正式登録:
  - batch_id=1、west_in: W1、W2
  - batch_id=2、east_in: E4

原因:

1. 通過 0 台、clearance 停止なし、未到着待ちなし、適格 Trigger が残るため、`transfer_batch()` が再形成を行う。
2. E1〜E3 は割当済みなので Trigger 候補ではない。E4 は未割当だが east_in が blocked なので Trigger から除外される。残る適格 Trigger は W1、W2 で、順位先頭は W1。
3. 候補抽出は blocked_inlinks を見ない。E1〜E3 は割当済みなので飛ばされ、未割当の E4 が east_in 候補になる。西は W1、W2。
4. Trigger 方向は west_in。西候補は 2 台で N=3 未満なので、W1、W2 を含めて形成は続く。続く east_in の E4 は 1 台で N 未満なので登録対象になる。
5. 登録は方向ごとに新しい batch_id を振る。西が batch_id=1、東の E4 が batch_id=2。

### 6.5 通過結果

- W1 のみが実際に通過した。
- `transfer_batch()` の戻り値:
  - `formation_result`: `batch_formed`
  - `transferred_vehicle_count`: 1

原因: 2 回目の serve では、先頭の東 unit（E1〜E3）は blocked かつ通過 0 台なので飛ばす。次の西 unit の先頭 W1 は通過可能である。W1 が通過したあと、通過台数が 1 以上になる。同一 timestep では、その後の別方向 unit（E4）へ進まない。W2 は同じ西 unit の後続だが、単一車線条件では通常 1 台通過で止まり得る。観測結果は W1 のみ通過、W2 は queue に残る、である。

### 6.6 最終 service queue

- batch_id=0: east_in、E1、E2、E3
- batch_id=1: west_in、W2
- batch_id=2: east_in、E4

W1 は通過済みのため、batch_id=1 の残車両は W2 だけである。東の E1〜E3 は未通過のまま残る。E4 は登録済みだが、W1 通過後の同一 timestep では処理されない。

### 6.7 検証結果

- pytest: 1 passed
- 現行 BATCH の同一 timestep 内再形成が確認された。
- blocked_inlinks によって Trigger 選定から除外された east_in の E4 が、W1 を Trigger とする再形成では候補抽出され、正式 BATCH 構成員として登録された。

この結果のコード上の原因は、§5.3〜§5.6 および本節 §6.2〜§6.5 の処理順である。観測された帰結を、新 BATCH の採用仕様へ自動変換しない。

初回 test では、車両通過後の current Visit から過去の assignment を読み直したため、ValueError が発生した。W1 はすでに west_out へ物理通過しており、現在 Visit は merge の Visit ではない。その後、形成開始時点の Trigger 候補と assignment を保存する方式へ test を修正した。修正後の pytest は 1 passed である。

さらに独立した Terminal 観測により、2 回の形成、E4 の再抽出、E4 の正式登録、W1 の通過、最終 service queue を確認した。本メモ作成作業自体では pytest も Terminal 観測も再実行していない。上記の 1 passed と Terminal 観測結果は、本作業指示に記録された確認済み結果である。

---

## 7. testの検証範囲と限界

今回の test が確認したこと:

- 手動配置した 2 方向・N=3・Level 1・下流容量不足の条件で、同一 T の再形成が起きること
- 最初の形成が東 N=3 で終わり、西と E4 が未割当で残ること
- 東 blocked のあと、再形成 Trigger が W1 になること
- 再形成で E4 が候補抽出され、正式登録されること
- W1 が通過し、最終 queue が上記のとおりであること
- 残存 Vehicle の物理 FIFO、assignment、Visit の整合

今回の test が確認していないこと:

- `World.exec_simulation()` 全体を通した同一条件
- Level 0 または Level 2 での同一配置
- 3 方向以上、未到着 Vehicle 混在、clearance 停止、未到着待ち
- 複数 Node、複数 timestep、再訪
- 現行 BATCH の全条件での正確性保証
- 新 BATCH の実装・動作

小規模 test だけで現行 BATCH の全条件での正確性が保証されたわけではない。新 BATCH の実装・動作は未検証である。

通過後の current Visit accessor は、対象 Node の Visit でなくなっていれば ValueError を出す。再形成検証で過去の Trigger や assignment を見るときは、形成開始時点または形成終了時点の保存記録を使う必要がある。これは test 観測上の制約であり、production の Visit 契約を変更する理由にはしない。

---

## 8. 新BATCHの全World仮想計算への影響

### 8.1 今回の検証から言えること

同一 timestep 内でも BATCH 形成を繰り返すと、正式 assignment と service queue が変化する。

通過 0 台であれば、車両位置や物理容量は基本的に変わらない。一方、BATCH assignment、service queue、batch_id、再形成 Trigger の適格集合は変化する。

したがって、同じ T であっても、最初の形成前と再形成前では仮想計算の初期状態が異なる。

新 BATCH の確定研究契約（BATCH 詳細メモ **§1H.28**）は、実時刻 T の実 World snapshot を基準とし、**T-1 までに確定した** assignment と service queue を仮想 World へ引き継ぐ。これは、実時刻 T における**初回形成**の基本的な初期状態を説明するものである。初回形成では、同一 T 内の先行形成がまだ起きていないため、引き継ぐのは T 開始時点までに確定済みの assignment と service queue に限定される。

同一 T 内に追加形成が起きる場合は、初回形成とは別の段階である。実 World の時刻 T 自体は、再形成のたびに進めるわけではない。車両位置や通常の物理容量は、通過 0 台の再形成では基本的に変わらない。変わるのは、同一 T の先行形成によって新たに確定した assignment、service queue、batch_id、再形成 Trigger の適格集合である。

次の三点を区別して記録する。

1. **実時刻 T における初回形成。** T 開始時点までの確定済み assignment と service queue を仮想計算へ引き継ぐ。これは **§1H.28** の「T-1 までに確定した既存 BATCH assignment と service queue を維持する」という記述が指す、初回形成向けの基本初期状態である。

2. **同一 T 内の追加形成。** その T の先行形成で新たに確定した assignment と service queue も、次の再形成の仮想計算へ反映する必要がある。初回形成時点では存在しなかった batch_id や service unit が、同一 T 内で増える。

3. **実 World の時刻。** 同一 T 内の再形成は、実 World を次の timestep へ進めない。仮想計算の初期状態が変わり得るのは、実 World 上の時刻が進んだからではなく、同一 T 内で正式 assignment と service queue が更新されたからである。

この違いにより、同じ T であっても初回形成と再形成では仮想計算の初期状態が異なり得る。現行確定契約の「T の snapshot」という表現だけでは、同一 T 内の再形成でどの時点の assignment と service queue を引き継ぐかは実装手順として一意には書けない。ここを本メモで新しい形成規則として確定しない。T 以後の仮想 World 内新規 BATCH 形成禁止は **§1H.28** の確定契約であり、変更しない。

### 8.2 採用済み基本方針（A案）

A案: 再形成ごとに全 World 仮想計算を実行する。

各再形成時点で、その時点までの確定済み assignment と service queue を仮想 World へ反映する。

計算結果の再利用による高速化は、正確性と計算負荷を検証した後に検討する。

A案は基本方針として採用済みだが、具体的な実装構造は未確定である。

**§1H.28 の初回形成契約と A案の関係**

**§1H.28** が規定する「T-1 までに確定した assignment と service queue の維持」は、§8.1 の初回形成に対応する。初回の全 World 仮想計算では、実時刻 T の実 World snapshot に加え、この T 開始前までに確定した状態を仮想 World へ載せる。A案は、この **§1H.28** の契約を置き換えるものではない。

採用済み A案は、同一 T 内で通過 0 台となり追加形成が必要になった場合の扱いを補う。再形成のたびに全 World 仮想計算を実行する。その際には、T-1 までの確定状態だけでなく、**同一 T 内の先行形成によって新たに確定した** assignment と service queue も、次の再形成の仮想 World へ反映する。

したがって、A案下の初期状態は次のように分かれる。

- **初回形成（実時刻 T）:** 実 World snapshot + **T-1 まで**の確定済み assignment / service queue（**§1H.28** と整合）。
- **同一 T 内の各再形成:** 実 World snapshot（時刻 T は変えない）+ **T-1 まで**の確定済み状態 + **その T の、当該再形成より前に確定した** assignment / service queue。

現行 BATCH の小規模検証（§6）は、1 回の `transfer_batch()` 呼出しのなかで初回形成・東 blocked・再形成・W1 通過までが起きた。新 BATCH 実装では、同じ T 内の再形成ごとに仮想計算を走らせる場合、2 回目以降の計算では batch_id=0〜1 相当の service queue も初期条件に含め得る。これは A案の意図であり、**§1H.28** の初回形成用記述を、同一 T 内再形成の手順として読み替える必要はない。

一方、次は**未確定**である。本追記で確定しない。

- 同一 T 内の snapshot 取得位置
- Node 間の形成順序
- 全 World 仮想計算の呼出単位
- 実 World と仮想 World への状態反映の具体手順

詳細リストは §8.3 を参照する。A案は、上記が未確定でも「再形成ごとに反映する対象に、同一 T 内の新規確定分も含む」という**方針**だけを採用済みとする。

### 8.3 未確定事項

- 同一 T 内での snapshot 取得位置
- 全 World 仮想計算の呼出単位
- Node 間の形成順序
- 再形成と共通全 World 計算の関係
- 既存 `transfer_batch()` との接続方法
- 仮想計算の早期終了
- Trigger 通過時刻 collector
- 仮想到着順位 collector
- fallback 処理
- 計算負荷の監査方法

今回のメモ化によって、新しい実装仕様を勝手に確定しない。A案の採用は、上記未確定事項を解消したことを意味しない。

---

## 9. 採用済み方針と未確定事項

### 9.1 採用済み方針

研究契約として採用済み:

- §2 に列挙した新 BATCH 確定研究契約
- 現行 BATCH 保全
- 全対象 Node 新 BATCH での初期評価
- 到着前確定型の初期不採用
- TVT-MP 混合の初期不採用
- N=1 対 FCFS 完全一致
- 同一 commit での新旧選択比較

実装基本方針として採用済み:

- A案。再形成ごとに全 World 仮想計算を実行する。

### 9.2 未確定の実装手段

次は未確定の実装手段であり、既存の確定研究契約を白紙へ戻す理由にはしない。

- 新旧 BATCH の切替 API
- 全 World snapshot/copy の再利用範囲
- 仮想 World 内での新規 BATCH 形成禁止
- 未割当 Vehicle の一時 FCFS 通過
- 既存 service queue の処理
- Trigger 通過時刻の収集
- 仮想到着順位の収集
- horizon=30 timestep の inclusive/exclusive 等の具体式
- 新 Level 1 fallback
- 形成対象距離の計算
- max_batch_size 適用
- service unit 登録
- 同一 T 内再形成
- 監査 CSV/JSON
- N=1 対 FCFS 完全一致の試験手順
- 新旧 BATCH の交通効率・計算負荷比較
- branch 分離の要否

§1H.28 は、horizon の inclusive/exclusive、起点 offset、内部 run 上限の具体式を実装時に TVT-MP 契約と横並び確認して決める、としている。確認前に +30 または +31 と断定しない。この未確定は本メモでも維持する。

### 9.3 今回変更していないもの

- 形成規則の正本 §1H.28
- 保全方針 §1H.29
- 2026-12-23 の採否 §1H.30
- 現行 BATCH production
- 新 BATCH 未実装という状態

---

## 10. 次の実装準備作業

新 BATCH は未実装である。今回、production 実装には着手しない。

次の実装準備では、既存の確定設計を維持したまま、§9.2 の実装手段を整理する。最初に固定すべきなのは、新旧切替境界、全 World 仮想計算の呼出単位、同一 T 内再形成時の snapshot 位置、および A案を満たす assignment / service queue の仮想 World 反映方法である。

実装再開時に読むもの:

1. 形成規則: BATCH 詳細メモ §1H.28
2. 保全と比較: BATCH 詳細メモ §1H.29
3. 採否と再開方針: BATCH 詳細メモ §1H.30
4. 本メモ: 現行 BATCH 再形成の実装事実、再利用暫定判断、A案、未確定実装手段
5. 進捗: `ORDER_EXCHANGE_PROGRESS_5.md` §14 と §17

production 実装、専用 test の追加、計算負荷測定、branch 作成は、本メモ作成時点では未着手である。

---

## 11. 再開用チェックリスト

新しいチャットで本作業を再開する場合は、次を確認する。

- 新 BATCH は未実装である。
- 形成契約の正本は §1H.28 である。本メモはそれを置き換えない。
- 現行 `order_control_type="batch"` は現行 BATCH である。
- 現行候補抽出は earliest_arrival_timestep を使う。新方式は使わない。
- 現行の非 Trigger 方向順序は snapshot estimated arrival である。新方式の仮想到着順位ではない。
- blocked_inlinks は Trigger 除外に使う。候補抽出には渡さない。
- Trigger 除外と BATCH 構成員抽出は別である。今回の E4 登録がその実例である。
- 同一 T 再形成は assignment と service queue を変える。A案は再形成ごとに全 World 仮想計算を行う。
- A案の具体実装構造は未確定である。
- N=1 対 FCFS 完全一致は新 BATCH の正確性契約である。
- TVT-MP 混合、到着前確定型、signalized 比較方針の最新採否は §1H.30 を見る。
- 第5巻・第6巻・先行研究文書は、本メモ作成では変更していない。

本メモ作成では production、runner、test、研究 output を変更していない。Git 操作は行っていない。
