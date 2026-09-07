# Route 11 Retest / 路線 11 重測 / 路线 11 重测

## English

**FAIL** remains the full-route verdict. The server-side repair works: cooldown is rejected synchronously as `ABILITY_COOLDOWN` at tick 10, the complete human actor object is exactly equal before and after, sequence stays 3, and the following Step has no matching event or queued effect.

The remaining failure is MCP result framing. Each tool returns a `CallToolResult` that FastMCP wraps inside another `CallToolResult`. For `UNKNOWN_ACTOR`, `INVALID_LEASE`, `OUT_OF_RANGE`, and `ABILITY_COOLDOWN`, the nested result has `isError=true`, but the Python SDK-visible outer `result.isError` is false. The schemas now expose this generic nested output structure.

The valid flow still passes: four tools were present with structured inputs and no console/eval tool; move reached z=3.5, melee reduced the monster to 15 health, summon created two children, and request IDs matched action events. During 40.208 seconds of model reasoning, tick stayed 7. A normalized replay matched positions, health, summons, and action kinds. New episode, lease, request IDs, UUIDs, and absolute ticks are intentionally different; `InitScenario` retaining absolute time is not treated as a route-11 defect.

## 繁體中文

完整路線仍判定 **FAIL**。伺服器修正有效：冷卻在 tick 10 同步回傳 `ABILITY_COOLDOWN`；前後人形角色資料完全相等、序號維持 3，下一個 Step 沒有同 request_id 的事件或排隊效果。

剩餘缺陷是 MCP 結果被 FastMCP 雙重包裝。四種拒絕的內層 `isError=true`，但 Python SDK 可見的外層 `result.isError=false`。合法流程、40.208 秒凍結等待及正規化重放均符合預期。

## 简体中文

完整路线仍判定 **FAIL**。服务器修复有效：冷却在 tick 10 同步返回 `ABILITY_COOLDOWN`；前后角色数据完全相等、序号保持 3，后续 Step 没有对应事件或排队效果。

剩余缺陷是 MCP 结果被 FastMCP 双重包装。四种拒绝的内层 `isError=true`，但 Python SDK 可见的外层 `result.isError=false`。合法流程、40.208 秒冻结等待和归一化重放均符合预期。
