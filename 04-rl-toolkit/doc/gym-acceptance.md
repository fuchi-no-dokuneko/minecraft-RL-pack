# Gym acceptance / Gym驗收 / Gym验收

EN: Requirement 42 passes native tests. Historical checks predate episode IDs in step info; current checker scope is documented in [checker-identity.md](checker-identity.md). live_env.py records 1,000 valid observations inside the declared space. live_gym_outcomes.py checks real movement into the center, lethal lava and a seven-tick limit: SUCCESS and ACTOR_DEAD terminate; TIME_LIMIT truncates. Actual ticks stop at the event, and later Step returns EPISODE_FINISHED without a reusable transition.

繁體：需求42原生測試通過；舊檢查早於step加入回合ID；本輪範圍見checker-identity.md，一千次觀測位於宣告空間。另測實際抵達中心、熔岩致死及七tick時限：成功與死亡terminated，時限truncated；於事件tick停止，後續Step拒絕且清除舊轉移。

简体：需求42原生测试通过；旧检查早于step加入回合ID；本轮范围见checker-identity.md，一千次观察位于声明空间。另测实际抵达中心、熔岩致死及七tick时限：成功与死亡terminated，时限truncated；事件tick停止，后续Step拒绝且清除旧转移。

EN: Real HTTPS MCP → Gym → loaded policy → MCP continues one episode to tick40. RGB MCP → Gym → MCP continues to tick30 on the full-composition world with its independent training renderer. Visited cells, reward terms and event cursors continue. A rejected collector step adds zero replay entries, clears stale metadata and permits training after Reset. Six interrupted-handoff retries and two expiry cases are documented in handoff-recovery.md.

繁體：真實HTTPS的MCP、Gym、載入策略再回MCP延續至tick40；完整組合世界的獨立RGB鏡頭交接至tick30，探索格、獎勵及游標接續。拒絕轉移新增經驗零筆，重置後恢復訓練；六種交接重試及兩種過期另有證據。

简体：真实HTTPS的MCP、Gym、载入策略再回MCP延续至tick40；完整组合世界的独立RGB镜头交接至tick30，探索格、奖励及游标接续。拒绝转移新增经验零条，重置后恢复训练；六种重试及两种过期另有证据。

EN / 繁 / 简: Evidence / 證據 / 证据: fan-out/mc109-validation.json, gym-collector-reset.json, gym-transitions.jsonl, gym-outcomes-result.json, collector-fault.json, mcp-gym-handoff.json, mcp-rgb-handoff.json. Run module src/test/live_env.py, live_handoff_reset.py, live_gym_outcomes.py and live_collector_fault.py with the RL venv. Run gateway live_gym_handoff.py and live_rgb_handoff.py b with the MCP venv; RGB requires camera_id=train connected to world B.
