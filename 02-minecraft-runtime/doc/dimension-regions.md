# Dimension regions / 維度區域 / 维度区域

EN: MC113 reads blocks, entities, terrain, schedules and lighting from the requested dimension. Region height limits come from that world. Occupancy history records dimension with each cell; querying one dimension excludes the others. Damage queries filter the victim's recorded dimension. Castle success/exploration remain scoped to the Overworld castle.

繁體：MC113按維度讀方塊、實體、地形、排程及光照，高度取該世界限制。佔領歷史保存維度，查詢隔離其他維度；傷害按受傷位置維度篩選。城堡成功與探索仍限主世界城堡。

简体：MC113按维度读取方块、实体、地形、排程及光照，高度取该世界限制。占领历史保存维度，查询隔离其他维度；伤害按受伤位置维度筛选。城堡成功与探索仍限主世界城堡。

EN: Maintenance now drains native lighting work for every dimension without advancing simulation ticks. Previously Nether light stayed PENDING after a fifteen-second wait. Missing required light correctly returns OBSERVATION_UNAVAILABLE. Spawn configuration still explicitly rejects non-Overworld regions; this change does not claim dimension-aware natural spawning or camera tracking.

繁體：管理迴圈處理所有維度的原生光照，不推進模擬tick。修正前地獄光照等候十五秒仍未完成；必要光照缺失維持拒絕。自然生成配置仍明確拒絕非主世界區域，鏡頭追蹤另待完成。

简体：管理循环处理所有维度的原生光照，不推进模拟tick。修正前地狱光照等待十五秒仍未完成；必要光照缺失保持拒绝。自然生成配置仍明确拒绝非主世界区域，镜头跟踪另待完成。

EN: Native results: Nether176 / Overworld175 records, eleven pages each; human R occupancy0 / 1 respectively for Overworld / Nether. History survived JVM reload and Reset cleared Nether history. Full-region regression: 1705 records, 1401 advancements; PLAY pagination retained tick34 data through tick522. Existing occupancy, damage pages, checkpoints and 55 SDK/platform checks passed.

EN: Reproduce module03 tests `live_dimension_region.py`, `live_dimension_history_reload.py`, `live_region_complete.py`. Evidence: `fan-out/dimension-region-result.json`, `dimension-history-reload.json`, `region-complete-result.json`, `mc113-*.log`. Original failures remain in `mc113-light-stalled-before/`. A provision response timed out after starting the JVM; status lookup and `resume` attached to that same incarnation. Its evidence remains in `mc113-provision-timeout-before/`.

繁體：上述測試及證據可重現。啟動回覆逾時後查詢狀態並接回同一程序完成驗證，未重複啟動；原失敗已保留。

简体：上述测试及证据可复现。启动回复超时后查询状态并接回同一程序完成验证，未重复启动；原失败已保留。
