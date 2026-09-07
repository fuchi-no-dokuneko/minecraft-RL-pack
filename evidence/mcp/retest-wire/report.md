# Route 11 Final Retest / 路線 11 最終重測 / 路线 11 最终重测

## English

**PASS.** A real Python MCP SDK stdio client launched the current Actor MCP service against TLS IPv4 instance B. It listed exactly `observe_actor`, `move_actor`, `attack_target`, and `use_ability`, with structured input schemas and no console/eval tool.

All four rejection paths are now direct wire results: `UNKNOWN_ACTOR`, `INVALID_LEASE`, `OUT_OF_RANGE`, and `ABILITY_COOLDOWN` each set the SDK-visible outer `result.isError=true`. `structuredContent` is the backend dictionary, with no nested `CallToolResult`.

Rejected requests left actor state unchanged. Cooldown was rejected synchronously at tick 17; the complete actor object remained equal, sequence stayed 3, and the next Step contained no cooldown request event or queued effect. During 17.888 seconds of model reasoning, tick stayed 14.

The valid flow moved the human to z=3.5, reduced monster health to 15, and summoned two children. Each MCP request ID matched an action ledger event. Replay matched positions, health, children, and action kinds after normalizing fresh episode, lease, request IDs, UUIDs, and absolute ticks.

## 繁體中文

**PASS。** 真實 Python MCP SDK 經 stdio 操作 TLS IPv4 的 B 實例。四個工具皆有結構化輸入，且沒有控制台或程式求值入口。

四種拒絕均為直接線路結果，SDK 外層 `result.isError=true`，`structuredContent` 是後端字典，沒有雙重包裝。拒絕前後角色狀態相同；冷卻不消耗序號，也沒有排隊效果。模型等待 17.888 秒期間 tick 維持 14。合法流程與正規化重放結果一致。

## 简体中文

**PASS。** 真实 Python MCP SDK 经 stdio 操作 TLS IPv4 的 B 实例。四个工具均有结构化输入，且没有控制台或程序求值入口。

四种拒绝均为直接线路结果，SDK 外层 `result.isError=true`，`structuredContent` 是后端字典，没有双重包装。拒绝前后角色状态相同；冷却不消耗序号，也没有排队效果。模型等待 17.888 秒期间 tick 保持 14。合法流程和归一化重放结果一致。
