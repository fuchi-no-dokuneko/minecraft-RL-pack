# Gliding / 滑翔 / 滑翔

EN: Human R player_interact start_gliding validates the native eligibility conditions and calls PlayerEntity.checkFallFlying. Vanilla handles flight, collisions, landing and durability. body.can_glide reports eligibility without changing state. A second Space press while eligible queues the same action in native controls; FROZEN waits for F7. No creative flight or elevated permissions are granted.

繁體：人類R的start_gliding檢查原版條件並呼叫玩家滑翔入口；飛行、碰撞、落地及耐久由原版處理。body.can_glide只讀取資格，原生空中再按Space提交同一動作，凍結等待F7，不授予創造飛行或權限。

简体：start_gliding使用原生资格及玩家入口；物理、落地和耐久沿用原版。can_glide只读，空中再次按Space提交，冻结等待F7。

EN: Native paced Step and two SPRINT replays match all 39 sampled states within 0.000001 blocks, including pose, motion, health and inventory. The player lands at [0.5,64,-9.984873370738006], retains 20 health and consumes one elytra durability. Frozen waits, three retries with one event, grounded/already-flying/missing/broken-equipment rejection and Reset while gliding pass.

繁體：一般步進與兩次加速的39個狀態在0.000001格內相等，含姿態、速度、生命及背包。落地生命20，鞘翅耐久耗一；凍結、重送一次、地面及裝備拒絕、滑翔中重置通過。

简体：三次39状态重放一致，落地生命20且耐久耗一；冻结、重送、资格拒绝及滑翔中重置通过。

EN: MCP schema, action, retry and frozen-state checks pass. Native keyboard tests jump, glide and land. An elevated fixed camera shows the wings without intervening geometry; both jump and flight screenshots were inspected. Full player requirement 27 remains partial. Related: [sleep](sleep.md), [trading](trading.md).

繁體：MCP與實際鍵盤起跳、滑翔及落地通過；斜上方固定鏡頭清楚顯示展翼，兩張圖已檢視。完整玩家第27項仍未完成。

简体：MCP及原生键盘通过；斜上方固定镜头显示展翼，两图已检查。完整第27项仍待验收。

EN: Reproduce module 03 live_gliding.py, module 05 live_glide_tool.py, and module 06 native_flight_fixture.py then live_native_gliding.py. Use module Python/test paths. Root fan-out contains gliding-result.json, mcp-glide-result.json and native-gliding-result.json; GUI results link the images.

繁體：上述程式與模組Python重現，fan-out保存結果及圖像路徑。

简体：使用上述程序及模块Python重现；fan-out保存结果和图像路径。
