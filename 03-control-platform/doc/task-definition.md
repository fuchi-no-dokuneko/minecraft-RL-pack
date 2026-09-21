# Shared tasks / 共用任務 / 共用任务

EN: Reset accepts `task_definition` with finite `exploration` and `success` reward coefficients and a structured `stop_spec`. The platform calculates rewards; the Driver applies the stop conditions. Defaults remain 0.01 and 20. Unknown fields, invalid tick limits and conflicting stop definitions reject before mutation.

繁體：Reset 接受獎勵係數與結構化停止條件。平台計算獎勵，Driver 判斷停止；預設係數為 0.01 與 20。未知欄位、錯誤 tick 及衝突設定在變更前拒絕。

简体：Reset 接受奖励系数与结构化停止条件。平台计算奖励，Driver 判断停止；默认系数为 0.01 与 20。未知字段、错误 tick 及冲突设置在变更前拒绝。

EN: Ordinary resets retain the task; selecting a scene restores defaults unless a task is supplied. Checkpoints preserve it. CastleEnv retains successful reset options; `options={}` clears them. MCP exposes the same typed object. Optional `environment` declares actor kind, scene, ticks, observation fields and ActionFrame templates for ActorEnv.

繁體：一般重置保留任務，明確選場景則恢復預設；存檔亦保存。城堡環境保留成功的options，空物件清除。MCP共用型別；environment另宣告角色、場景、tick、觀測及動作模板。

简体：一般重置保留任务，明确选场景则恢复默认；存档亦保存。城堡环境保留成功的options，空对象清除。MCP共用类型；environment另声明角色、场景、tick、观测及动作模板。

EN: Native evidence is in `fan-out/task-definition-result.json`, `task-reload-result.json`, `gym-task-options-result.json` and `mcp-task-definition-result.json`. Run the corresponding `src/test/live_task*.py` with each module's environment, on worlds A/B. Before-fix evidence records an ignored seven-tick limit producing ten ticks.

繁體：證據包含原生係數、七 tick、重置、重啟、Gym 及 MCP。修正前紀錄顯示七 tick 設定實際執行十 tick；完整環境與復原驗收另行追蹤。

简体：证据包含原生系数、七 tick、重置、重启、Gym 及 MCP。修正前记录显示七 tick 设置实际执行十 tick；完整环境与恢复验收另行跟踪。
