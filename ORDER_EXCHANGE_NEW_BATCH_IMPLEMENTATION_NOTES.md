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

---

## 12. コピーWorld方式の実装構造検討と小規模検証（2026-12-30）

### 12.1 本節の位置づけ

本節は、§5〜§8 の同一timestep再形成検証と A案の記録以降に進んだ、新BATCHの実装構造検討と小規模検証の中間記録である。実装設計の完成記録ではない。§1〜§11 は作成時点の記録として維持する。§10 の次作業は、本節 §12.12 で更新する。

形成規則と仮想計算契約の正本は引き続き BATCH 詳細メモ **§1H.28**、採否と再開方針は **§1H.30**、前回の要約は **§1H.31** である。本節では確定設計を変更しない。より適切な方式が判明した場合には、確定済み設計を明示的に改訂することを妨げない。

本節の記述は次のように区別する。

| 区分 | 本節での該当箇所 |
| --- | --- |
| 確定済み研究契約・採用済み方針 | §2 の契約、§8.2 の A案。本節では §12.5、§12.8、§12.9 で関係を示す |
| 原典で確認した事実 | §12.2、§12.3 の既存関数の性質、§12.8 の通常実行順序、§12.9 の現行終了条件 |
| 実動作で確認した事実 | §12.6、§12.7 の小規模 pytest 2 件 |
| 有力だが未採用の設計案 | §12.3〜§12.5 および §12.5 の補足（案A・案B、3 Node 仮定例） |
| 未解決の技術的問題 | §12.10 |

**検索語:** 新BATCH、全World仮想計算、コピーWorld、通過試行用World、形成情報収集用World、累積確定BATCH、同一timestep、再形成、service queue、Link.update、Node.update、N=1対FCFS完全一致、参照World、登録履歴、`World.copy`、`run_tvt_mp_driver`、`register_order_control_batch_service_units`、`_serve_order_control_batch_service_queue_internal`、`max_form_iterations`、horizon 30

### 12.2 TVT-MP全World baselineの呼出タイミング（原典確認）

新BATCHの全World仮想計算を実Worldのどこへ組み込むかを判断するため、既存 TVT-MP の全World baseline の呼出位置を確認した。

**呼出経路（事実）**

1. `World.exec_simulation()`（`uxsim/uxsim.py`）が、各 timestep の先頭で `run_tvt_mp_driver(W)` を呼ぶ。自動起動は `order_control_tvt_evaluation_end_timestep` が設定されている場合である。
2. `run_tvt_mp_driver()`（`uxsim/order_control_tvt_mp_driver.py`）が、対象 TVT-MP Node をまとめて収集する。
3. `run_snapshot_fixed_baseline_fork_and_align_undetermined_visits()`（`uxsim/order_control_tvt_baseline_fork_alignment.py`）を経由し、`run_snapshot_fixed_baseline_fork_with_tvt_rank_ledger_registration()`（`uxsim/order_control_baseline_driver.py`）が 1 回呼ばれる。
4. `_prepare_baseline_fork()` が実World全体を直列化して fork World を作り、fork 側の `order_control_tvt_evaluation_end_timestep` を `None` にする。
5. `_complete_baseline_fork_after_registration()` が、fork 側で `exec_simulation()` を horizon 分実行する。

**timestep 内の位置（事実）**

`run_tvt_mp_driver()` は、その T の Link.update、`Node.generate()` / Node.update、`Node.transfer()` より前に完了する。fork は同じ T の Link.update から処理を始めるため、実World側で先に Link を更新しない、という意図が `exec_simulation()` のコメントにある。

**同一Tの複数Node（事実）**

- 同一Tの全対象 TVT-MP Node は、1 つの共通全World baseline を使う。Node ごとに独立した全World baseline は実行しない。
- Node 別の処理は、共通 baseline の完了後に、その結果を Node ごとに取り出して行う。
- `_reject_same_timestep_restart()` により、同一Tの driver 再起動は禁止されている。
- 実Worldの Node 通過は baseline の後に起きる。したがって、同一Tの先行 Node の通過結果が後続 Node の baseline snapshot に入ることはない。

**snapshot 時点の状態（事実）**

snapshot は、その T の Link 容量更新や Node 通過処理より前の実World全体から作られる。Vehicle 位置、`incoming_vehicles`、容量残量、通過履歴は、前 timestep 終了時点の状態である。

**新BATCHとの関係**

TVT-MP baseline の既存関数を、そのまま新BATCHへ接続できるとは判断しない。特に、新BATCHでは同一T内に再形成が起き得るのに対し、TVT-MP baseline は 1T に 1 回の契約である。また、現行 BATCH の形成・通過は Link.update と Node.update の後の `Node.transfer()` 内で行われるため、容量状態の時点が TVT-MP snapshot と異なる。

### 12.3 コピーWorld方式を検討した理由

**当初検討した方式**

実Worldで BATCH を形成・通過試行し、通過 0 台なら全World仮想計算へ戻り、再形成後に再び実Worldで通過試行する方式である。

**問題点**

現行の Node 処理は `W.NODES` の順に進む。この方式を同一T内で繰り返すと、実Worldの一部 Node だけが先に通過済みとなり、後続の再形成時点では Node 間の物理状態が異なる。そのため、次の点が問題になった。

- 計算負荷: Node ごとの再形成のたびに全World仮想計算を呼ぶ構造になり得る。
- snapshot 時点: 再形成時の snapshot が、T 開始時点の状態と一致しない。
- 複数 Node の相互作用: 先行 Node の通過が、後続 Node の inlink 上の Vehicle 集合を変える。
- 状態整合性: 物理状態と確定 BATCH のどちらを、どの時点の値で仮想計算へ渡すかが曖昧になる。

**コピーWorld方式**

そこで、実Worldを T 時点で固定し、コピーWorld上で形成・通過試行・再形成を行う方式を検討した。実Worldを変えずに同一Tの処理を試せること、物理状態の基準を T 開始時点に保てることが選択理由である。

この方式は有力候補だが、正式採用は未確定である。

**検討の前提となった既存関数の性質（原典確認）**

- `World.copy()` は dill で World 全体を複製する。
- `register_order_control_batch_service_units()` は、外部から与えた方向別 Vehicle 群を登録できる。更新するのは current visit の `batch_assignment`、初回のみの legacy `order_control_batch_assignments`、service queue、`order_control_batch_next_id` である。`batch_id` は `next_id` から採番され、外部から指定できない。1 回の呼出しで同じ inlink を 2 回登録できないため、形成回ごとに分けて呼ぶ必要がある。
- `_serve_order_control_batch_service_queue_internal()` は形成を行わずに呼べ、通過台数、`clearance_stop`、`arrival_wait_stop`、`blocked_inlinks` を返す。公開 `serve_order_control_batch_service_queue()` は通過台数だけを返し、`blocked_inlinks` を次の呼出しへ持ち越さない。
- 通過成功時には、Vehicle の所属 Link と位置、Link・Node の残容量、clearance 履歴、Visit が更新され、通過 Vehicle は `incoming_vehicles` と service queue から除かれる。
- service queue は同じ World 内の live Vehicle / Link を参照する。別 World へは名前や ID で対応づけ直す必要がある。

### 12.4 現在の有力なWorld構成案

次の 3 種類の World を区別する。

| World | 役割 | 物理状態の扱い |
| --- | --- | --- |
| 実World | T の処理が確定するまで変更しない。確定後に結果を反映する | 確定まで T 時点のまま |
| 通過試行用World（通過試行用コピーWorld） | 実Worldの T 時点のコピー。BATCH 形成、正式登録に相当する処理、通過試行、通過 0 台時の再形成、終了条件の判定を行う。同一T内で複数回再形成し得る | 通過試行により変化する。T は進めない |
| 形成情報収集用World | 将来 horizon 30 timestep の全World仮想計算を行い、Trigger 通過時刻と仮想到着順位を収集する | T 開始時点を基準とし、仮想計算中に将来へ進む |

形成情報収集用Worldは §1H.28 の契約に従い、T 以後の新規 BATCH 形成を禁止し、全対象 Node・全 Link・全 Vehicle を含み、Node 間の物理交通相互作用を維持する。

想定する処理の流れは次のとおりである。

1. 実Worldを T 時点で固定し、通過試行用Worldを作る。
2. 形成情報収集用Worldで全World仮想計算を行い、形成に必要な情報を得る。
3. 通過試行用Worldで BATCH を形成・登録し、通過試行する。
4. 再形成が必要なら、累積確定BATCHを反映した形成情報収集用Worldで再び仮想計算を行う（§12.5）。
5. 終了条件を満たしたら、確定した結果を実Worldへ反映する。

複数 Node をどの単位でまとめるか、および 2〜4 の具体的な反復構造は未確定である。この World 構成は有力候補だが、新BATCHの正式な実装方式としては未採用である。

### 12.5 累積確定BATCHのみを反映する案

形成情報収集用Worldは、T 開始時点の物理交通状態を基準とする。通過試行用Worldで同一T内に確定した BATCH を、形成回ごとに累積反映する。通過試行用Worldで発生した Vehicle の物理通過、Link 容量消費、Visit 更新等は反映しない。

| 形成回 | 形成情報収集用Worldに反映する BATCH |
| --- | --- |
| 初回形成用 | T 開始時点までの確定 BATCH |
| 2 回目の形成用 | T 開始時点までの確定 BATCH ＋ 初回形成で確定した BATCH |
| 3 回目の形成用 | 上記 ＋ 2 回目の形成で確定した BATCH |
| 以後 | 同様に、直前までの確定 BATCH を累積する |

これは §8.2 の A案（再形成ごとに、その時点までの確定済み assignment と service queue を反映する）を具体化する一案である。A案自体は採用済みだが、本案の物理状態の扱いは未採用である。

反映対象は全 Node の確定 BATCH とする。再形成対象 Node だけの BATCH を反映する方式にはしない。隣接 Node 間の交通相互作用を維持するためである。

ただし、通過試行後の物理状態を反映しないことが Trigger 通過時刻へ与える影響は未検証である。本案は第一候補だが、正式採用は未確定である。

上記の「本案」は、次の **案A** を指す。形成情報収集用Worldへ何を載せるかについて、案B との比較を以下に補足する。

#### 形成情報収集用Worldへの反映：案Aと案B

**案A：確定BATCHのみ累積反映（第一候補、未採用）**

形成情報収集用Worldでは、実時刻 T 開始時点の物理状態を基準とする。同一 T 内の先行形成で確定した、**全 Node** の BATCH assignment と service queue を累積反映する。通過試行用Worldで発生した Vehicle の物理通過、Link 容量消費、Visit 更新、clearance 履歴更新等は反映しない。

利点:

- 全 Node 共通の T 開始時点の物理状態を維持しやすい。
- 同一 T の容量更新や通過処理の二重実行を避けやすい。
- 全 Node の確定 BATCH による将来交通への影響を、共通の全World仮想計算で評価できる。
- T 以後の新規 BATCH 形成を禁止する参照条件を維持しやすい。

弱点:

- 通過試行用Worldでは一部 Vehicle が通過済みでも、形成情報収集用Worldでは通過前位置に存在する。
- そのため、再形成用の Trigger 仮想通過時刻が、通過試行後の物理状態を反映した場合と異なる可能性がある。
- この差が BATCH 構成、交通効率、再形成回数へ与える影響は未検証である。

**案B：通過試行後の物理状態も反映（有力代替案、未採用・未棄却）**

形成情報収集用Worldへ、確定済み BATCH に加え、通過試行用Worldで発生した Vehicle 移動、容量消費、Visit 更新、clearance 履歴更新等も反映する。

利点:

- 通過試行用Worldの最新物理状態を将来仮想計算へ載せられる。
- 再形成時点の実際の通過可能性に近い初期状態を使える可能性がある。

問題点:

- 同一 T 内で一部の Node だけが通過済みとなる。
- T の Link.update や Node.update、Node 通過処理を二重実行しないための専用再開処理が必要になる。
- 既存 TVT-MP baseline は T の Link.update 前から計算を始めるため、そのまま流用できない（§12.2）。
- Node 間の処理順序に依存する物理状態の差が生じる。
- 実装と検証が複雑になる。

**比較上の記録**

- 案Aを第一候補として維持する。§1H.28 との形式的整合性だけを、案Aの採用理由としない。
- 案Aの研究上の妥当性が案Bより高いと実証されたわけではない。案Bも正式に棄却したわけではない。
- 両案について、Trigger 通過時刻、形成 BATCH、交通効率、計算負荷への影響は未検証である。
- より適切な方法が判明した場合、既存設計を明示的に改訂できる。今回、案A・案Bの正式採否は決定しない。

#### 複数Node・複数回再形成の仮定例（案A前提）

以下は、案A（確定BATCHのみ累積反映）を前提とした **アルゴリズム説明用の仮定例** である。実際の simulation や pytest で確認した結果ではない。

**設定:** BATCH 対象 Node を A、B、C の 3 つとする。いずれも同一実時刻 T で処理する。

**初回**

1. 全 Node 共通の全World仮想計算を 1 回実行する（形成情報収集用World。物理状態は T 開始時点、確定 BATCH は T 開始前まで）。
2. 得られた Trigger 通過時刻に基づき、通過試行用Worldで Node A に **A1**、Node B に **B1**、Node C に **C1** を形成・登録する。
3. 通過試行:
   - Node A: 1 台通過。
   - Node B: 0 台。再形成可能。
   - Node C: 0 台。再形成可能。

**2 回目**

1. 形成情報収集用Worldは、再び **T 開始時点の物理状態** を基準とする。累積反映する確定 BATCH は **A1、B1、C1**（全 Node）。
2. 全 Node 共通の全World仮想計算を 1 回実行する。
3. 再形成対象は Node B、C のみ。Node A は再形成対象ではないが、**Node A の確定 BATCH（A1）は仮想計算へ反映する**。
4. 通過試行用Worldで Node B に **B2**、Node C に **C2** を追加形成・登録する。
5. 通過試行:
   - Node B: 1 台通過。
   - Node C: 0 台。まだ再形成可能。

**3 回目**

1. 形成情報収集用Worldは、再び T 開始時点の物理状態を基準とする。累積反映する確定 BATCH:
   - Node A: **A1**
   - Node B: **B1、B2**
   - Node C: **C1、C2**
2. 全 Node 共通の全World仮想計算を 1 回実行する。
3. 再形成対象は Node C のみ。Node C に **C3** を追加形成・登録し、通過試行する。
4. Node C が通過するか、再形成不能になれば終了する。

**本例での区別（案A）**

| 観点 | 内容 |
| --- | --- |
| 全World仮想計算へ載せる BATCH | 再形成対象でない Node の確定 BATCH も含め、直前までに確定した全 Node 分を累積反映する |
| 全World仮想計算へ載せないもの | 通過試行用Worldでの通過結果（位置・容量・Visit・clearance 等） |
| 再形成対象の決定 | 通過試行用World側の処理状態（通過台数、停止理由、適格 Trigger の残り等）に基づく |
| 仮想計算と再形成の対象 | 全World仮想計算は全 Node を対象とし、BATCH 再形成の実行は Node ごとに必要な分だけ行う。両者は一致しない |

本例では 3 Node でも全World仮想計算は **3 回**（初回・2 回目・3 回目）である。これは説明用の数え方であり、実際の計算回数を保証するものではない。複数 Node の再形成を同じ仮想計算回へまとめる具体的な実装方法は未確定である（§12.9、§12.10）。

### 12.6 コピーWorldから実Worldへの再現検証

検証ファイル: `tests/test_batch_copy_world_replay_consistency.py`

**構成**

- 隣接する 2 つの BATCH Node。Node A から Link `a_to_b` で Node B へ接続する。
- `batch_size=3`、t_trigger Level 1、同一T=11、即時Uターン禁止。
- Node A では A1 が通過し、`a_to_b` へ入る。
- Node B では `a_to_b` 上の E1〜E4 と `west_in` 上の W1・W2 が到着済み。`east_out` の入口容量を 0 とし、初回 BATCH は通過 0 台となる。
- Node B で同一T内に W1 を Trigger とする再形成が起き、その後に通過する。

**処理順**

1. 実Worldを T=11 の通過前状態に準備する。Link.update と Node.update はコピー前に実行済みである。
2. `World.copy()` でコピーWorldを作り、初期状態の一致を確認する。
3. コピーWorldで `W.NODES` 順に `Node.transfer()` を実行し、test 側の観測 wrapper で形成・登録・通過試行の順序を記録する。
4. この間、実Worldが変化していないことを確認する。
5. 実Worldでは、記録した登録群を名前で実World側の Link・Vehicle へ対応づけ、`register_order_control_batch_service_units()` と `_serve_order_control_batch_service_queue_internal()` を同じ順序で呼ぶ。コピー側のオブジェクトは直接代入しない。`blocked_inlinks` は実World側で持ち越す。
6. 各 Node の処理後、`transfer_batch()` と同じく `incoming_vehicles` を空にする。

**結果**

pytest 1 passed。コピーWorldと実Worldで、最終的な交通状態、assignment、service queue、`batch_id`、`next_id`、Visit、通過順序等の一致を確認した。

**作成時の修正**

初回実行では、T=11 で初めて Link.update を呼んだため、空の `traveltime_instant` を参照して IndexError になった。test 側で T=0 から通過処理なしに Link.update と Node.update を進める準備へ修正した。

**範囲**

これは現行 BATCH を使った小規模条件での再現一致性検証である。新BATCHの全World仮想計算を組み込んだ実装検証ではない。

### 12.7 確定BATCHだけを参照Worldへ反映する検証

検証ファイル: `tests/test_batch_confirmed_assignments_to_reference_world.py`

**構成**

ネットワークと車両配置は §12.6 と同じである。実World、通過試行用World、形成情報収集用の参照Worldの 3 つを使い、いずれも T=11 の同一初期状態から開始する。2 つのコピーは、通過試行の前に実Worldから別々に作る。

**処理順**

1. 通過試行用Worldで、Node A の初回形成・通過と、Node B の初回形成・通過 0 台・再形成・通過を実行する。
2. 各登録の直後、通過試行の前に登録履歴を保存する。履歴には Node 名と ID、`batch_id`、inlink、Vehicle 名と ID、Visit ID、FIFO 順、登録順、登録前後の `next_id`、assignment を含める。
3. 参照Worldへは、保存した登録履歴だけを `register_order_control_batch_service_units()` で累積反映する。対応づけは名前で行い、ID と Visit ID の一致を確認する。
4. 参照Worldでは形成判断も通過処理も行わない。

通過後の残存 service queue からは、通過済み Vehicle の登録内容を復元できない。そのため、比較対象は形成時点に保存した登録履歴とした。

**結果**

pytest 1 passed。

- 参照Worldの物理状態は、T 開始時点の実Worldと一致した。
- BATCH 登録履歴、assignment、service queue、`batch_id`、`next_id` は、保存した形成時点の記録と一致した。
- 実Worldは検証中に変更されなかった。

**範囲**

累積確定BATCHだけを反映できることを小規模条件で示した。この test は、通過試行用Worldの全処理が終わった後に履歴をまとめて反映しており、形成回ごとに参照Worldを作り直す反復は行っていない。将来 30 timestep の全World仮想計算はまだ実行していない。

§12.6 と本項の pytest 結果は、本追記の作業指示に記録された確認済み結果である。本追記作業では再実行していない。

### 12.8 同一T内のVehicleとNode訪問

**通常実行の順序（事実）**

現行 UXsim の通常実行では、Node 通過処理の後に `Vehicle.carfollow()` と `Vehicle.update()` が行われ、到着判定は `Vehicle.update()` 内で行われる。したがって、同じ T に Node A を通過した Vehicle が、同じ T に Node B へ到着して通過することはない。

**形成情報収集用Worldとの区別**

形成情報収集用Worldは将来 30 timestep まで進めるため、同じ Vehicle が複数 Node を訪問し得る。この 2 つを混同しない。

**形成対象の基準**

新BATCHの形成範囲は、T 開始時点に対象 Node の inlink 上に存在した Vehicle を基準とする。同じ T に上流 Node を通過して新たに下流 Link へ進入した Vehicle を、その T の下流 Node の新規 BATCH 構成員へ追加する設計にはしない。これは、新BATCHの形成対象を T 開始時点の実World位置で決める §1H.28.15 の規則に基づく。

**実装上の注意点**

通過試行用Worldでは、上流 Node の通過により下流 inlink の Vehicle 集合が増える。現行の `get_order_control_batch_candidates_by_inlink()` は呼出時点の `inlink.vehicles` を走査する。新BATCHでは、通過試行用Worldの更新後位置だけで候補抽出しない。

§12.7 の検証では、Node A を通過した A1 は Node B の BATCH に登録されなかった。もし同一Tに上流から進入した Vehicle が下流 BATCH に登録されると、T 開始時点の参照Worldではその Vehicle がまだ上流 Link にいるため、同じ登録を再現できない。

**追記（2026-12-30、新BATCHの形成対象基準時点を正式採用）:** 上記の形成対象説明は、採用前の記録として維持する。同日、次を確定事項とした。確定設計の正本追記は BATCH 詳細メモ **§1H.28.15** である。

- T開始時点の snapshot は、実時刻 T の Link.update前、Node.generate前、Node.update前の実 World 状態である。
- 形成対象Vehicle集合と形成対象位置は、この T開始時点の対象 Node inlink 上の Vehicle とその位置とする。
- 同一timestep T の新規発生Vehicleは、その T の BATCH 構成員に含めない。T開始時点では、まだ inlink 上にいない。
- 同一timestep T の上流Node通過による新規流入 Vehicle も、その T の BATCH 構成員に含めない。
- 全World仮想計算内では、これらの Vehicle を通常どおり生成・移動させる。全 Node・全 Link の交通相互作用を維持する。
- 実Worldと通過試行用Worldの形成対象基準を一致させる。どちらも T開始時点の集合と位置を使う。
- 再形成時にも、形成対象は T開始時点の集合と位置を維持する。通過試行後の位置や、その T に増えた inlink 上 Vehicle で置き換えない。
- 採用理由は交通効率である。BATCH構成員数の最大化を目的としない。T開始時点を用いるのは、同一T内に形成対象が後から増えることを防ぎ、全対象 Node で共通の基準時点を保つためである。最適な BATCH 台数は未確定であり、交通効率の改善は未実証である。

今回確定したのは基準時点である。更新前 snapshot から全World仮想計算を開始する実装構造は、有力候補だが正式採用ではない。コピーWorld方式と、累積確定BATCHのみを反映する案も、引き続き未採用である。既存の Trigger、全World仮想計算、service queue、未割当一時 FCFS、対象距離、max_batch_size、N=1 対 FCFS、horizon 30、Level 1 fallback、Level 0 不使用の契約は変更しない。

**検索語:** 新BATCH、T開始時点、Link.update前、Node.generate前、Node.update前、形成対象Vehicle集合、形成対象位置、同一timestep、新規発生Vehicle、上流Node通過、交通効率、BATCH構成員数、全World仮想計算

### 12.9 再形成回数と終了条件

**現行BATCH（事実）**

`transfer_batch()` は、開始時点の `trigger_snapshot_keys` 数を `max_form_iterations` とする。これは固定回数ではなく、開始時点の未割当 Trigger 候補数に基づく安全上限である。処理の詳細は §5.1 と §5.5 にある。

終了条件は次のとおりである。

- 1 台以上通過
- clearance 停止
- 未到着待ち
- 適格 Trigger なし
- 形成回数上限到達（適格 Trigger が残っていれば `ValueError`）

**新BATCHでの扱い**

新BATCHでも、交通制御上の終了条件と、全World仮想計算の実行要否を区別する。再形成が不要と判明している場合には、全World仮想計算を実行しない。

複数 Node での再形成を全 Node 共通の仮想計算へまとめる方法は未確定である。形成回数上限を新BATCHでどの単位・方法で維持するかも、具体実装は未確定である。

### 12.10 実装上の主要な未解決事項

§8.3 と §9.2 の未確定事項を引き継ぎ、今回の検討で具体化した項目を含めて整理する。

**全World仮想計算との接続**

- 累積確定BATCHを反映した参照Worldから、将来 30 timestep を安全に実行できるか
- T の Link.update と Node.update の二重実行防止。§12.6・§12.7 の test は更新後の状態をコピーしており、§12.2 の TVT-MP snapshot は更新前である
- 既存 service queue の仮想処理
- 未割当 Vehicle の一時 FCFS 処理
- 仮想World内での新規 BATCH 形成禁止
- Trigger 通過時刻 collector
- 仮想到着順位 collector

**同一T内の制御**

- 複数 Node の共通仮想計算
- 同一T内の複数回再形成
- 再形成の終了条件
- コピーWorldから実Worldへの正式反映

**比較・監査・運用**

- 新旧 BATCH 切替 API
- N=1対FCFS完全一致の検証
- 監査 CSV/JSON
- 計算負荷測定
- branch 分離の要否

これらは未確定の実装手段である。新BATCHの確定研究契約を白紙へ戻す理由にはしない。ただし、より適切な方法が判明した場合には、既存設計を明示的に改訂することを妨げない。

### 12.11 今回の設計到達点

今回の到達点は、実装設計完了を山頂とした場合の概算 7 合目程度である。これは定量的な進捗率ではなく、現時点の主観的な目安である。

- 新BATCHの研究アルゴリズムは確定済みである。
- コピーWorld方式は有力候補だが未採用である。
- 小規模検証で、コピーWorldから実Worldへの再現一致性と、累積確定BATCHだけの参照World反映を確認した。
- 将来 30 timestep の全World仮想計算との接続が、最大の未解決問題である。
- 新BATCHは未実装である。

### 12.12 次の直接作業

次の直接作業は、既存 TVT-MP 全World仮想計算基盤を新BATCHへどこまで再利用できるかを確認することである。

特に、累積確定BATCHを反映した参照Worldから将来 30 timestep を安全に実行するために、次の接続条件を確認する。

- snapshot 位置
- Link.update
- Node.update
- BATCH 形成禁止
- 既存 service queue 処理
- 未割当 FCFS 処理

既存の確定設計を変更しない。production 実装にはまだ着手しない。

本節の追記では、本メモと `ORDER_EXCHANGE_PROGRESS_5.md` だけを編集した。BATCH 詳細メモ、第5巻、第6巻、先行研究文書、production、runner、test、研究 output は変更していない。Git 操作は行っていない。

**追記（2026-12-30）:** 上記の次作業は、本節初稿時点の記録として維持する。同日、形成対象Vehicle集合と形成対象位置を T開始時点とする判断を正式採用した（§12.8 追記、BATCH 詳細メモ §1H.28.15）。更新前 snapshot 方式は未採用である。次の直接作業は、更新前 snapshot 方式に残る技術的制約の確認である。新BATCHは未実装のままである。production 実装にはまだ着手しない。

今回の追記では、本メモ、BATCH 詳細メモ、`ORDER_EXCHANGE_PROGRESS_5.md` を編集した。NOTES_5、NOTES_6、先行研究文書、production、runner、test、研究 output は変更していない。Git 操作は行っていない。

**追記（2026-12-31）:** 上記の次作業は、2026-12-30 時点の記録として維持する。同日以降に合意した新BATCHの継続通過規則は、本メモ **§13** に技術詳細を記録する。確定研究契約の正本は BATCH 詳細メモ **§1H.28.30** である。新BATCHは未実装のままである。production 実装にはまだ着手しない。

---

## 13. 新BATCHの継続通過規則（2026-12-31）

### 13.1 本節の位置づけ

本節は、新BATCHの複数 timestep 継続通過規則を、後日の実装者が本チャットを読まなくても再開できるように記録する技術メモである。研究契約の正本は BATCH 詳細メモ **§1H.28.30** である。進捗要約は `ORDER_EXCHANGE_PROGRESS_5.md` **§20** である。

§1〜§12 は作成時点の記録として維持する。§12 のコピーWorld方式、案A、更新前 snapshot 方式は、本節でも正式採用前である。現行 BATCH の production は変更しない。新BATCH production は未実装である。本節の追記では、production、runner、test、研究 output を変更していない。

初学者が後から追えるよう、現行コードの事実、確定した研究判断、未確定の実装構造を分けて書く。関数配置やフィールド名を、実装済みの事実として書かない。

**検索語:** 新BATCH、BATCH継続通過、継続対象、`order_control_batch_continuing_id`、service queue、`blocked_inlinks`、clearance、未到着待ち、通常物理制約、同一timestep再評価、形成情報収集用World、通過試行用World、実World、現行BATCH保全、未実装

### 13.2 現行BATCHの通過処理（原典確認）

現行 BATCH の Node 通過は `Node.transfer()` から `transfer_batch()` へ入る。形成と通過を同一呼出し内で繰り返し得る。通過本体は `_serve_order_control_batch_service_queue_internal()` である。

**queue 評価（事実）**

- 正式 queue は `order_control_batch_service_queue` である。
- serve は `list(s.order_control_batch_service_queue)` を先頭から順に見る。
- 未完了 service unit は、残 Vehicle がある限り元の相対順で queue に戻る。queue 最後尾へ移さない。
- 次 timestep の `transfer_batch()` でも、再び queue 先頭から評価する。
- 複数 timestep にまたがって「前回通過を始めた BATCH を先に見る」状態は、現行 Node にない。

**同一 timestep 内の停止（事実）**

現行 serve は、次の場合にその呼出しを終える。

- 先頭 Vehicle が `incoming_vehicles` にいない。未到着待ち。`arrival_wait_stop=True`。後続 service unit へ進まない。
- clearance 未充足。`clearance_stop=True`。後続 service unit へ進まない。
- その呼出しで既に 1 台以上通過した後、同じ BATCH の次 Vehicle が通常物理制約で通れない。飛ばさず、別 inlink も試さず終了する。
- その呼出しで 0 台のまま通常物理制約で通れない。その inlink を `shared_blocked_inlinks` へ加え、同じ呼出し内で後続 service unit を試し得る。

`blocked_inlinks`、`active_inlink`、`transferred_vehicle_count` は、その `transfer_batch()` 呼出し内の一時情報である。次 timestep へ持ち越す継続優先状態ではない。

**clearance 履歴（事実）**

- Node は `last_order_control_inlink` と `last_order_control_entry_timestep` を持つ。
- 同じ inlink、または履歴がまだ無い場合は、方向切替 clearance を待たない。
- 別 inlink へ切り替える場合は、`W.T - last_order_control_entry_timestep > order_control_clearance_timesteps` を満たすまで待つ。
- clearance=0 でも、同一 timestep 内の方向切替は通常この判定で止まる。clearance=1 では、切替後さらに待つ。
- 通過成功時に clearance 履歴を更新する。

**到着登録の時点（事実）**

`World.exec_simulation()` の 1 timestep は、概ね次の順である。

1. 任意の TVT-MP driver
2. `Link.update()`
3. `Node.generate()` / `Node.update()`
4. `Node.transfer()`
5. `Vehicle.carfollow()`
6. `Vehicle.update()`

`incoming_vehicles` への到着登録は `Vehicle.update()` で行われる。したがって `Node.transfer()` の時点では、同じ timestep に前方 Vehicle が通過しても、直後の後続 Vehicle はまだ到着済みにならない。

現行コードの serve ループは、同一 inlink から複数台を処理できる一般形である。ただし単車線の order-control 条件では、到着登録が transfer より後であるため、通常 1 Node・1 timestep 最大 1 台である。通過ループが存在することと、実際に複数台通過できることを混同しない。

**現行の複数 timestep 動作（事実）**

優先順位 1 位の BATCH が通常物理制約で通過不能となり、2 位の BATCH が通過を開始しても、次 timestep には残存 queue の先頭から再評価する。1 位の先頭が次 timestep に通れるようになっていれば、1 位が再び先に評価される。2 位の継続優先は保証されない。この現行動作は変更しない。

### 13.3 新BATCHで採用する継続通過

新BATCHでは、BATCH を一つのまとまりとして継続処理する。目的は、方向切替による clearance 損失を減らすことである。

**開始**

- ある BATCH から 1 台以上通過した場合、その BATCH を継続対象とする。
- 継続対象は Node ごとに 1 つとする。
- 0 台通過のまま終わった BATCH は、継続対象にしない。

**次 timestep 以降の評価順**

- 継続対象がある場合、残存 service queue の元の順序より、継続対象 BATCH を先に評価する。
- service queue の元の順序は変更しない。継続は並べ替えではなく、評価開始位置の指定である。
- 他方向の BATCH が通過可能になったという理由だけでは、継続を解除しない。

**現行との違い**

現行 BATCH は毎 timestep queue 先頭から再評価する。新BATCHは、継続対象がある間、その BATCH を先に評価する。この違いは新BATCHだけの変更である。

### 13.4 継続の維持

次の場合は継続を維持する。

- 継続 BATCH の次車両が未到着。
- clearance 未充足。
- 継続 BATCH から引き続き通過が成功。

未到着待ちの場合、他方向の BATCH へ移行しない。これは現行の「未到着なら後続 service unit へ進まない」と同じ待ち方を、複数 timestep の継続対象にも適用するものである。

現段階では、未到着待ちの追加的な時間上限を設けない。待ちが長いことだけを理由に、継続を解除して他方向へ移らない。

clearance 未充足も、継続解除の理由にしない。同じ方向の継続通過では、方向切替 clearance は不要である。別方向へ切り替える場合にだけ、既存の clearance 判定を適用する。

### 13.5 継続の終了と同一timestep内の再評価

次の場合に継続を終了する。

- 継続 BATCH の全構成員が通過した。
- 継続 BATCH の先頭車両が通常物理制約で通過不能となった。

通常物理制約には、§1H.28.7 と同じく、inlink 物理先頭、inlink 流出容量、Node 流量、outlink 流入容量、outlink 入口空間等がある。未到着と clearance 未充足は、通常物理制約による解除に含めない。

**通常物理制約による解除時**

1. その timestep で継続を終了する。
2. 解除した BATCH の inlink を、その timestep の `blocked_inlinks` として扱う。
3. 同じ timestep 内で、残存 service queue を元の先頭から再評価する。
4. 同じ方向を繰り返し試さない。
5. 再評価でも通常の clearance、物理 FIFO、容量、入口空間を守る。

全構成員通過による終了では、残存 queue があれば、その後の評価は新BATCHの通常規則に従う。継続対象が無くなった Node では、次 timestep は残存 queue の元の先頭から評価する。

**現行BATCHとの区別**

現行 BATCH では、1 台以上通過した後に同じ BATCH の次 Vehicle が通常物理制約で通れなければ、その timestep の Node 処理を終了し、別 inlink を試さない。新BATCHの「通常物理制約による継続解除と同一 timestep 再評価」は、新方式の規則である。現行 production へは適用しない。

単車線では、到着登録が transfer より後であるため、1 台通過した同じ timestep に後続が新たに到着済みになることは通常ない。したがって、継続解除後の同一 timestep 再評価が、単車線で同一 timestep 複数台通過を意味するわけではない。継続通過は、複数 timestep にまたがる評価順の規則である。

### 13.6 queue順序、blocked_inlinks、clearance

**queue 順序**

- 正式 service queue の登録順は維持する。
- 継続対象を queue 先頭へ移動しない。
- 実装時は、継続対象の `batch_id` に一致する service unit を先に探し、その後に残存 queue を元の先頭から見る、という明示的な手順を第一候補とする。具体的な関数分割は未確定である。

**blocked_inlinks**

- 現行どおり、`blocked_inlinks` はその timestep の一時集合である。
- 継続解除した inlink を、その timestep の `blocked_inlinks` に入れる。
- 次 timestep へ `blocked_inlinks` を持ち越さない。次 timestep の継続有無は、継続対象の識別情報で判断する。
- 公開 `serve_order_control_batch_service_queue()` は通過台数だけを返し、`blocked_inlinks` を次呼出しへ持ち越さない。新BATCH実装でも、継続状態と `blocked_inlinks` を混同しない。

**clearance**

- 継続状態と clearance 履歴は別の情報として管理する。
- clearance 履歴は `last_order_control_inlink` と `last_order_control_entry_timestep` である。最後に通過した方向と時刻を表す。
- 継続状態は、どの BATCH を次 timestep でも優先するかを表す。
- 同じ方向の継続通過では、方向切替 clearance は不要である。
- 別方向へ切り替える場合は、既存の clearance 判定を適用する。
- clearance=0 と clearance=1 の両方に対応する。
- 継続解除時に clearance 履歴を消去しない。
- 継続状態があることを理由に、物理 FIFO、容量、入口空間、clearance を無視しない。

### 13.7 状態管理の実装第一候補

継続対象は Node ごとの `batch_id` で識別する方式を実装第一候補とする。

想定フィールド:

- `order_control_batch_continuing_id`

想定する初期値は、継続対象なしを表す `None` である。`batch_id` は現行どおり Node ごとの非負整数であり、service unit の `"batch_id"` と対応する。

このフィールド名、`Node.__init__` への追加位置、serve 関数の分割、`transfer_batch()` との接続は未確定である。production 実装済みとは書かない。現行 `uxsim/uxsim.py` に `order_control_batch_continuing_id` は無い。

実装時に確認すること。

- 継続対象の `batch_id` が残存 queue に存在しない場合、その理由を区別する。正常な全構成員通過による終了は継続状態を解除する。一方、全構成員通過が確認できない状態で継続対象が消失した場合は、状態不整合として扱う。具体的な検査・解除方法は実装設計で確定する。
- 1 Node に継続対象を 2 つ持たない。
- queue を走査するとき、同じ service unit を二重に通過処理しない。
- 初学者が追えるよう、開始・維持・解除を一つの通過関数内に詰め込みすぎず、判定を明示する。具体的な関数配置は未確定である。

### 13.8 複数Node

継続状態は Node ごとである。ある Node の継続対象は、別 Node の継続対象を決めない。

同一 timestep では、現行どおり `W.NODES` の順に各 Node が `transfer()` する。先行 Node の通過は、後続 Node の inlink 上 Vehicle 集合を変え得る。継続規則は各 Node の残存 queue と到着済み集合に対して適用する。

新BATCHの形成対象集合と形成対象位置は、引き続き T開始時点である。同一 T の上流 Node 通過で下流 inlink に入った Vehicle を、その T の下流 BATCH 構成員へ追加しない。継続通過の導入は、この形成対象規則を変えない。

### 13.9 3種類のWorldと全World仮想計算

§12.4 の 3 種類の World 区別は、検討中の構成として維持する。正式採用前である。継続通過を導入しても、次を守る。

| World | 継続通過規則 | 継続状態の扱い |
| --- | --- | --- |
| 実World | 新BATCH実装後は、確定した通過処理で本規則を適用する | 実Worldの Node 状態として残る想定。反映方法は未確定 |
| 通過試行用World | 形成・通過試行・再形成の通過処理で本規則を適用する | 試行中の通過結果に従って更新する想定。コピー方法は未確定 |
| 形成情報収集用World | 仮想計算内の通過処理でも本規則を適用する | 各仮想 timestep の通過処理で更新する。T開始時点の初期値の取り方は未確定 |

形成情報収集用Worldでは、次を維持する。

- 全対象 Node を同一の仮想 World で処理する。
- 仮想計算内で新規 BATCH 形成を行わない。
- T開始時点の物理状態を基準とする。
- 同じ T 内で累積確定した全 Node の BATCH 登録情報を反映する案Aは、引き続き第一候補とする。正式採用前である。
- 通過試行用Worldでの通過結果を、形成情報収集用Worldの T開始物理状態へそのまま反映しない。位置、容量、Visit、clearance 履歴を試行結果で置き換えない、という案Aの区別を維持する。
- 継続状態を案Aの「反映しない通過結果」に含めるか、T開始時点の継続状態を仮想計算開始時に残すかは、未確定である。

継続状態の具体的なコピー、初期化、再現方法は、実装設計上の確認事項として残す。`World.copy()` が Node 属性を複製し得ることと、新BATCHの継続状態コピー契約が確定したことを混同しない。

コピーWorld方式、案A、更新前 snapshot 方式は正式採用前である。

### 13.10 未確定の実装構造

次は未確定である。確定した継続通過規則を白紙へ戻す理由にはしない。

- `order_control_batch_continuing_id` を正式フィールド名とするか
- 継続対象の探索、先行評価、解除後再評価をどの関数へ置くか
- 現行 `_serve_order_control_batch_service_queue_internal()` を新BATCH用に分岐するか、専用関数を足すか
- 現行 BATCH 経路を完全に残したまま、新BATCHだけ継続規則を使う切替方法
- 継続状態のコピー、初期化、再現
- 形成情報収集用Worldの T開始時点で、継続状態を何から始めるか
- 通過試行用Worldから実Worldへ継続状態をどう反映するか
- 監査出力へ継続開始・維持・解除をどう残すか
- コピーWorld方式、案A、更新前 snapshot 方式の採否
- 将来 30 timestep 仮想計算との接続

未到着待ちの追加的な時間上限は、現段階では設けない。将来必要になった場合は、新しい根拠と明示的な追記で扱う。

### 13.11 実装再開時の読み順

1. BATCH 詳細メモ **§1H.28.7**（現行規則。削除しない）
2. BATCH 詳細メモ **§1H.28.30**（新BATCH継続通過の正本）
3. BATCH 詳細メモ **§1H.28.11**、**§1H.28.12**、**§1H.28.15**
4. 本メモ **§12**（コピーWorld検討。未採用）
5. 本メモ **§13**（本節）
6. `ORDER_EXCHANGE_PROGRESS_5.md` **§19**、**§20**

現行 production の `transfer_batch()` と `_serve_order_control_batch_service_queue_internal()` を読んでから、新BATCH用の差分を設計する。現行 BATCH を先に書き換えない。

### 13.12 次の作業

次の直接作業は、継続通過規則を含めた新BATCH実装構造の確認である。特に、継続状態のコピー・初期化・再現、形成情報収集用Worldの T開始時点での継続状態、更新前 snapshot 方式に残る技術的制約を確認する。production 実装にはまだ着手しない。

本節の追記では、本メモ、BATCH 詳細メモ、`ORDER_EXCHANGE_PROGRESS_5.md` を編集した。NOTES_5、NOTES_6、先行研究文書、production、runner、test、研究 output は変更していない。Git 操作は行っていない。

**追記（2027-01-02）:** 上記の次作業は、2026-12-31 時点の記録として維持する。その後、継続通過規則の test 専用試作による小規模実動作検証が成功した。詳細は本メモ **§14** である。確定研究契約の正本は引き続き BATCH 詳細メモ **§1H.28.30** である。新BATCH production は未実装のままである。production 実装にはまだ着手しない。

---

## 14. 継続通過処理の小規模試作と実動作検証（2027-01-02）

### 14.1 本節の位置づけ

本節は、新BATCHで正式確定した複数 timestep 継続通過規則について、test 専用試作による実動作検証の詳細技術記録である。研究契約の正本は BATCH 詳細メモ **§1H.28.30** である。2026-12-31 時点の継続規則の技術記録は本メモ **§13** である。進捗要約は `ORDER_EXCHANGE_PROGRESS_5.md` **§21** である。設計正本への最小追記は BATCH 詳細メモ **§1H.28.31** である。

§1〜§13 は作成時点の記録として維持する。§1H.28.30 の確定研究契約は変更しない。現行 BATCH の production は変更しない。新BATCH production は未実装である。本節の追記では、production、runner、test、研究 output を変更していない。

検証ファイル: `tests/test_new_batch_continuation_transfer_prototype.py`

最終 pytest: **12 passed in 20.85s**

この結果は利用者が Terminal で実行して確認済みである。Copilot は試作 serve、物理移動、Visit 管理、時間進行、複数 Node helper、主要 assert の原典を Terminal 出力から独立確認済みである。本追記作業では pytest を再実行していない。

この検証は test 専用試作であり、新BATCH production 実装ではない。12 passed を production 実装完了、全条件での完全同一性、交通効率改善の実証と混同しない。

関連する既存 test として、現行 BATCH の逐次形成・通過・再形成と、確定 BATCH 一括登録を比較する `tests/test_batch_final_registration_bulk_vs_sequential.py` がある。この test は現行 BATCH を使い、新BATCH継続規則を実装しない。今回の継続通過試作とは別件である。一括登録方式は正式採用前のままである。

**検索語:** 新BATCH、継続通過試作、`prototype_serve_new_batch_continuation`、`order_control_batch_continuing_id`、`_transfer_one_vehicle_between_links`、clearance履歴、Visit管理、`begin_order_control_visit_on_link_entry`、`incoming_vehicles`、`VEHICLES_RUNNING`、`x_next`、Analyzer、複数Node独立継続、12 passed、production未実装

### 14.2 新BATCH専用serveの試作構造

試作は現行 `transfer_batch()` と現行 BATCH serve `_serve_order_control_batch_service_queue_internal()` を変更しない。test 内の `prototype_serve_new_batch_continuation()` を使う。

**状態**

- Node ごとに継続 `batch_id` を保持する。試作では test 専用属性 `order_control_batch_continuing_id` を Node へ置く。production の `Node.__init__` にはこのフィールドは無い。
- 初期値は継続対象なしを表す `None` である。
- service queue の元の順序は変更しない。

**評価順**

- 継続対象が無い場合、残存 queue を元の先頭から評価する。
- 継続対象がある場合、その `batch_id` の service unit を先に評価する。その後、残存 queue を元の先頭から見る。継続対象 unit は二重に評価しない。
- 継続は並べ替えではなく、評価開始位置の指定である。

**停止と維持**

- 先頭 Vehicle が `incoming_vehicles` にいない場合、その Node の当該 timestep 通過処理を終了する。継続対象を維持する。他方向の BATCH へ進まない。
- clearance 未充足の場合も、その timestep の通過処理を終了し、継続対象を維持する。
- 同じ方向の継続通過では、方向切替 clearance を待たない。別方向へ切り替える場合は、既存 `_order_control_clearance_blocks_passage()` を適用する。

**解除と再評価**

- 継続 BATCH の先頭車両が通常物理制約で通過不能なら、継続を解除する。
- 解除した inlink を、当該 timestep の `blocked_inlinks` に入れる。
- 同じ timestep 内で、残存 queue を元の先頭から再評価する。
- 同じ方向を繰り返し試さない。
- 再評価でも通常の clearance、物理 FIFO、容量、入口空間を守る。

**終了**

- 継続 BATCH の全構成員が通過したら、継続を終了する。
- 継続対象が無くなった Node では、次 timestep は残存 queue の元の先頭から評価する。

試作は、同じ Vehicle が同一 serve 内で重複通過しないことも確認する。

### 14.3 物理移動

物理移動には、既存の `Node._transfer_one_vehicle_between_links()` を再利用する。この関数は、コメントどおり route 選択、clearance 判定、order-control clearance 履歴更新、downstream observer 呼出しを行わない。Link 間の物理移動、容量更新、`begin_order_control_visit_on_link_entry()` による Visit 開始を行う。

試作側で、通過成功後に追加する処理は次である。

- `last_order_control_inlink` と `last_order_control_entry_timestep` の更新
- service unit からの Vehicle 除去
- service unit からの visit_id 除去
- 継続 `batch_id` の更新

現行 BATCH 内部の `_transfer_vehicle()` は、物理移動のあと clearance 履歴を更新する。共通関数を使う試作は、同じ履歴更新を呼び出し側で行う。

`test_shared_transfer_matches_current_batch_physical_state` は、同じ初期状態の 2 World で、現行 BATCH 内部 serve と試作 serve の物理状態を比較する。比較対象は Vehicle の Link / 位置 / lane / state / visit_id / current visit、Link の Vehicle 順と容量残量、Node 容量、clearance 履歴、`incoming_vehicles` である。この小規模条件では一致した。

ただし、全条件で完全同一と証明されたわけではない。共通関数は、inlink 先頭 Vehicle が trip end 待ちなら `end_trip()` を呼ぶ。現行 BATCH 内部移動にはこの処理が無い。trip-end Vehicle は研究対象外とする既存方針を維持する。今回の比較ケースは、この差が出ない配置である。

### 14.4 Visit管理

通過前は、service unit 先頭 Vehicle の current visit を照合する。

- current visit が存在する
- current visit の Node が当該 Node である
- current visit の inlink が service unit の inlink である
- current visit の visit_id が登録 visit_id と一致する
- current visit の `batch_assignment` が service unit の `batch_id` と一致する

通過後は、`_transfer_one_vehicle_between_links()` が下流 Link 進入時に `begin_order_control_visit_on_link_entry()` を呼ぶ。原典では、新しい Link の `end_node` が order-control 対象なら visit_id を増やして新しい current visit を作る。対象外なら `order_control_current_visit` を `None` にし、visit_id は増やさない。

今回の試作 network では、dest Node は order-control 対象ではない。したがって、通過後に current visit が `None` になるのは正常である。通過前の Node 向け Visit と、通過後の下流 Link 進入後状態は別である。通過後も旧 Visit が current visit として残ると仮定しない。

残存 queue 上の未通過 Vehicle は、引き続き inlink 上の current visit を持つ。assignment と queue の対応は `_assert_queue_matches_assignment()` で確認する。

### 14.5 車両到着と時間進行

通常の `World.exec_simulation()` の 1 timestep は、概ね次の順である。

1. 任意の TVT-MP driver
2. `Link.update()`
3. `Node.generate()` / `Node.update()`
4. `Node.transfer()`
5. `Vehicle.carfollow()`
6. `Vehicle.update()`

`incoming_vehicles` への到着登録は `Vehicle.update()` で行う。Node.transfer 相当処理は `Vehicle.update()` より前である。したがって、同じ timestep に先頭 Vehicle が通過しても、直後の後続 Vehicle はまだ到着済みにならない。

単車線の後続 Vehicle は、先頭通過後の通常走行で到着し、次 timestep 以降に通過を試みる。継続通過は、複数 timestep にまたがる評価順の規則であり、同一 timestep 複数台通過の規則ではない。

test 用の手動配置では、次が必要である。

- `state="run"` の Vehicle を `VEHICLES_RUNNING` へ登録する。production では `Node.generate()` がリンク進入時に登録する。`VEHICLES_LIVING` との対応も確認する。
- `x`、`x_next`、`x_old` を整合させる。`Vehicle.update()` は `x = x_next` とするため、走行計算前の初期値 `x_next=0` を残してはならない。
- 同じ inlink の後続 Vehicle に leader / follower を設定する。
- `incoming_vehicles` へ入れるのは、実際に Link 終端にいる Vehicle だけとする。
- `Vehicle.update()` を実行する test では Analyzer 初期化が必要である。`Vehicle.update()` は `record_log()` を呼び、既定の logging では `W.analyzer` へ書く。通常の `finalize_scenario()` は `create_analyzer=True` で Analyzer を作る。

今回の試作では、これらの fixture 不備を test 側で修正した。production の `Vehicle.update()`、`carfollow()`、World 初期化は変更していない。

複数 timestep 検証では、後続 Vehicle が未到着の各 timestep でも対象 Node の試作 serve を実行する。到着まで World だけを進め、途中の Node 通過処理を省略しない。待機 Vehicle の到着は通常の `Vehicle.update()` に任せる。到着を待つために位置や `incoming_vehicles` を人工的に変更しない。

複数 Node では、各 timestep で対象 Node を `World.NODES` 順に serve する。一部 Node の待機車両だけが先に到着しても、その Node の通過処理を省略しない。先に完了した Node についても、他 Node の待機が続く限り、後続 timestep の Node 処理を省略しない。同じ Node の通過処理を、同じ timestep に重複実行しない。

### 14.6 検証した条件

最終 12 件の test は次である。

| test | 確認内容 |
| --- | --- |
| `test_prototype_rank1_batch_transfers_when_no_continuing_target` | 継続対象なしで第1位 BATCH が通過する |
| `test_prototype_rank2_batch_becomes_continuing_after_rank1_physical_block` | 第1位が通常物理制約で通過不能のあと、第2位が通過し継続対象になる |
| `test_prototype_next_timestep_keeps_rank2_remainder_before_rank1` | 次 timestep 以降、第1位が通過可能でも第2位の残りを先に評価する |
| `test_prototype_unarrived_continuing_vehicle_keeps_continuation` | 継続 BATCH の次車両が未到着なら、継続を維持し他方向へ進まない |
| `test_prototype_physical_block_releases_continuation_and_reevaluates_head` | 継続 BATCH の次車両が通常物理制約で通過不能なら継続を解除し、同じ timestep 内で queue 先頭から再評価する |
| `test_prototype_continuation_ends_when_all_members_have_passed` | 継続 BATCH の全構成員通過で継続を終了する |
| `test_prototype_clearance_0_allows_direction_switch_on_next_timestep` | clearance=0 で、継続終了後の次の通過機会に方向切替できる |
| `test_prototype_clearance_1_waits_before_direction_switch` | clearance=1 で、継続終了後の方向切替を待つ |
| `test_prototype_same_inlink_multiple_service_units_keep_fifo` | 同一 inlink の複数 service unit が物理 FIFO を守る |
| `test_prototype_two_nodes_keep_independent_continuing_ids` | 複数 Node が独立した継続状態を持つ |
| `test_shared_transfer_matches_current_batch_physical_state` | 共通物理移動関数を使う試作と、現行 BATCH 内部移動の物理状態が小規模条件で一致する |
| `test_current_batch_still_reevaluates_queue_head_on_next_timestep` | 現行 BATCH は次 timestep でも queue 先頭から再評価する |

検証した反証は次である。

- 同じ Vehicle が重複通過しない
- assignment と service queue が一致する
- clearance 履歴が正しく更新される
- 共通物理移動関数が、今回の比較条件では既存 BATCH 内部の移動処理と同じ物理状態を作る
- 通過 0 台の継続解除が処理される
- 未到着待ちで継続を誤解除しない
- 現行 BATCH の production 動作に、この試作 serve は接続されていない

### 14.7 複数Nodeの検証

`test_prototype_two_nodes_keep_independent_continuing_ids` の要点は次である。

- Node A と Node B が、それぞれ独立した継続 `batch_id` を保持する。
- 初期通過後、両 Node の継続対象はそれぞれ `batch_id=1` である。一方を一時的に `None` にしても、他方の継続 `batch_id` は変わらないことを確認したあと、元へ戻す。
- Node A の後続車両 AW2 は、初期位置が末端の 20 m 手前である。Node B の BW2 は 40 m 手前である。通常走行では AW2 が先に到着する。
- 各 timestep で対象 Node を `World.NODES` 順に serve する。
- Node A では AW2 到着後に AW2 を通過させる。
- Node B では BW2 未到着中、Node B 自身の通過処理を終了し、継続対象を維持する。通過 0 台、`arrival_wait_stop=True`、queue 維持、clearance 履歴維持、他方向 Vehicle の通過なしを確認する。
- 後に BW2 が到着し、Node B で通過する。
- Node A の通過が Node B の継続状態を変更しない。
- 各 Node の通過時刻と clearance 履歴を確認する。
- 後続 timestep で東側が通らないよう、時間進行のあと東側 outlink 容量を再び 0 にする。これは初期の物理閉塞を維持するためである。

**重要:** この 2 Node は交通流が直接接続されていない。Node A の outlink は Node B の inlink ではない。上流 Node の通過が下流 Node の交通状態に影響する場合の検証ではない。

### 14.8 修正経緯

初回 pytest は **12 failed** であった。主な原因は次である。

- 通過後 current visit が `None` になる正常動作を、無条件の非 `None` assert で誤って失敗扱いした。
- `Vehicle.update()` を実行する手動 timestep 更新で、Analyzer 初期化が不足していた。当時の fixture は `finalize_scenario(create_analyzer=False)` を使っていた。

次の pytest は **4 passed, 8 failed** であった。主な原因は次である。

- 手動配置 Vehicle が `VEHICLES_RUNNING` に登録されておらず、`carfollow()` が実行されない。
- `x_next` と位置が不整合で、`Vehicle.update()` が初期値 `x_next=0` を適用する。
- 後続 Vehicle の自然到着が起きない。

その後、fixture 修正により **12 passed** となった。

さらに時間進行の監査で、待機中の Node 通過処理を省略している問題を発見し修正した。複数 Node で一方だけ先に到着した場合の Node 処理省略も修正した。

最終 pytest は **12 passed in 20.85s** である。

これらは test 側の準備・時間進行に関する修正であり、production の欠陥を示すものではない。継続通過規則、物理移動条件、clearance 条件は、これらの修正で変更していない。

### 14.9 未検証事項

次は未検証である。検証済みと書かない。

- 新BATCH production への組込み
- 形成・再形成との統合
- 確定 BATCH 一括登録との統合
- 全World仮想計算との統合
- 未割当一時 FCFS との統合
- 上流 Node と下流 Node が直接接続する network
- 大規模 network での動作
- 交通効率改善の実証
- 計算負荷

コピーWorld方式、案A、更新前 snapshot 方式、一括登録方式は正式採用前である。継続状態の正式フィールド名、関数配置、コピー・初期化・再現方法も未確定のままである。試作で使った `order_control_batch_continuing_id` は test 専用属性である。

### 14.10 次の作業

次の直接作業は、今回の試作で確認した継続通過処理を、新BATCH production 実装構造へどう接続するかを確認することである。形成・再形成、一括登録、全World仮想計算、未割当一時 FCFS との統合は未着手である。production 実装にはまだ着手しない。

本節の追記では、本メモ、BATCH 詳細メモ、`ORDER_EXCHANGE_PROGRESS_5.md` を編集した。NOTES_5、NOTES_6、先行研究文書、production、runner、test、研究 output は変更していない。Git 操作は行っていない。
