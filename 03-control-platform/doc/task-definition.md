# Shared tasks / 共用任務 / 共用任务

EN: Reset accepts `task_definition` with finite `exploration` and `success` reward coefficients and a structured `stop_spec`. The platform calculates rewards; the Driver applies the stop conditions. Defaults remain 0.01 and 20. Unknown fields, invalid tick limits and conflicting stop definitions reject before mutation.

繁體：Reset 接受獎勵係數與結構化停止條件。平台計算獎勵，Driver 判斷停止；預設係數為 0.01 與 20。未知欄位、錯誤 tick 及衝突設定在變更前拒絕。

简体：Reset 接受奖励系数与结构化停止条件。平台计算奖励，Driver 判断停止；默认系数为 0.01 与 20。未知字段、错误 tick 及冲突设置在变更前拒绝。

EN: Seed-only and ordinary resets retain the task; selecting a scene restores defaults unless a task is supplied. Native checkpoints preserve it. Gym `reset(options=...)` accepts the same task, retaining successful options for automatic resets; `options={}` clears them. MCP `reset_world` exposes the same typed object. Observation and action spaces still use the castle adapter.

繁體：一般及只改 seed 的重置保留任務，明確選場景則恢復預設；存檔亦保存。Gym 保留成功的 options 供自動重置，空物件清除；MCP 使用同一型別。觀測與動作空間仍採城堡適配器。

简体：一般及只改 seed 的重置保留任务，明确选场景则恢复默认；存档亦保存。Gym 保留成功的 options 供自动重置，空对象清除；MCP 使用同一类型。观测与动作空间仍采用城堡适配器。

EN: Native evidence is in `fan-out/task-definition-result.json`, `task-reload-result.json`, `gym-task-options-result.json` and `mcp-task-definition-result.json`. Run the corresponding `src/test/live_task*.py` with each module's environment, on worlds A/B. Before-fix evidence records an ignored seven-tick limit producing ten ticks.

繁體：證據包含原生係數、七 tick、重置、重啟、Gym 及 MCP。修正前紀錄顯示七 tick 設定實際執行十 tick；完整環境與復原驗收另行追蹤。

简体：证据包含原生系数、七 tick、重置、重启、Gym 及 MCP。修正前记录显示七 tick 设置实际执行十 tick；完整环境与恢复验收另行跟踪。
