# Route 11 / 路線 11 / 路线 11

## English

**FAIL** against the full acceptance contract. A real Python MCP SDK stdio client launched `./run-python -m lab.mcp_server` for instance B over TLS IPv4 `127.0.0.1:19444`. It listed exactly four structured tools and no console/eval tool. GPT-5.6-sol at xhigh observed the human, moved it from z=3.75 to 3.5, attacked the monster to 15 health, and summoned two children. Every successful action's MCP-generated request ID appears in the server action ledger.

Unknown actor, wrong lease, and out-of-range calls returned `UNKNOWN_ACTOR`, `INVALID_LEASE`, and `OUT_OF_RANGE` without gameplay change. The cooldown case violates the synchronous rejection expectation: `use_ability` returned `OK` and `queued=true`; after `Step(1)`, the matching request ID appeared as `action_rejected/ABILITY_COOLDOWN` and sequence 4 was consumed. Backend errors also arrive with MCP `isError=false`.

During 34.137 seconds of real model reasoning, both MCP observations reported tick 0. Replay after reset used the same actor/action/sequence/vector/target/ability values; fresh episode, lease, request IDs, and absolute ticks were required. Outcomes matched: z=3.5, target health 15, and child offsets (-1,+2)/(0,+2). `InitScenario` does not reset the absolute tick.

## 繁體中文

**FAIL**（未完全符合驗收合約）。真實 Python MCP SDK 透過 stdio 啟動服務，四個工具完成觀察、移動、近戰與召喚；成功動作的 request_id 均可對上事件帳本。模型等待 34.137 秒期間 tick 維持 0。

未知角色、錯誤租約、超距離分別回傳 `UNKNOWN_ACTOR`、`INVALID_LEASE`、`OUT_OF_RANGE`。冷卻請求先回 `OK/queued`，下一次 Step 才產生同 request_id 的 `ABILITY_COOLDOWN`，並消耗序號 4；MCP `isError=false`。重放需更換 episode、lease、request_id 與絕對 tick，正規化後結果一致。

## 简体中文

**FAIL**（未完全满足验收契约）。真实 Python MCP SDK 经 stdio 启动服务，四个工具完成观察、移动、近战和召唤；成功动作的 request_id 均匹配事件账本。模型等待 34.137 秒期间 tick 保持 0。

未知角色、错误租约、超距离分别返回对应拒绝。冷却请求先返回 `OK/queued`，到下一次 Step 才记录 `ABILITY_COOLDOWN`，并消耗序号 4；MCP `isError=false`。重放需更新 episode、lease、request_id 和绝对 tick；归一化后的结果一致。
