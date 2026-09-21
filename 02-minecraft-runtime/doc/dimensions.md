# Dimensions / 維度 / 维度

EN: MC112 passes native human travel through an obsidian Nether portal, checkpoint reload, and return travel. Actor snapshots now carry `dimension_id`. Logical identity, entity UUID, life index and control session survive travel. The in-process player acknowledges teleport completion; it does not wait for a nonexistent client movement packet.

繁體：MC112通過原生人類地獄門、存檔重載及返回測試。快照新增維度，傳送保留角色、實體、生命次數及控制會話。程序內玩家確認抵達，不等待不存在的客戶端移動封包。

简体：MC112通过原生人类地狱门、存档重载及返回测试。快照新增维度，传送保留角色、实体、生命次数及控制会话。程序内玩家确认抵达，不等待不存在的客户端移动封包。

EN: Distance queries compare dimensions from the same snapshot. Cross-dimension pairs and attacks return DIMENSION_MISMATCH; distances are null. Nearest-species queries filter the requested dimension and half-open region. A valid dimension with no matching actors returns EMPTY_SET. Retained Overworld snapshots keep their original distance after travel.

繁體：距離採同一快照的維度；跨維度角色與攻擊拒絕，距離為空。最近物種按維度及半開區域篩選，空候選回EMPTY_SET。傳送後舊快照距離不變。

简体：距离采用同一快照的维度；跨维度角色与攻击拒绝，距离为空。最近物种按维度及半开区域筛选，空候选返回EMPTY_SET。传送后旧快照距离不变。

EN: Run the following in order with A/B ready, using the platform venv and `PYTHONPATH=03-control-platform/src/test`: `live_portal.py`, `live_portal_reload.py`, `live_portal_return.py`, `live_distance_matrix.py a`. All reside in that test directory. Evidence: `fan-out/portal-{result,reload-result,return-result}.json`, `distance-matrix-result.json`, `mc112-*.log`. Original missing-dimension failure remains in `mc112-portal-before/`.

EN: Observed entry tick82, return tick200; reload preserved inventory/location and B completed ten Steps. Requirement35 passes. MC113 adds region snapshots/history in `dimension-regions.md`; full camera tracking, monster transfers and player parity remain separate.

繁體：實測82進入、200返回；重載保存背包位置，B完成十步。需求35通過；MC113補區域快照與歷史，鏡頭、怪物轉移及完整玩家矩陣另列。

简体：实测82进入、200返回；重载保存背包位置，B完成十步。需求35通过；MC113补区域快照与历史，镜头、怪物转移及完整玩家矩阵另列。
