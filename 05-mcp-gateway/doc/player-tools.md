# Native player tools / 原生玩家工具 / 原生玩家工具

EN: `actor_player_interact` exposes the shared player capability schema through
MCP Streamable HTTP. Human R uses the same actor and environment sessions as
GUI and programmatic control. Runtime additions include recipe filling,
entity interaction, native attacks and dismounting. Restart the gateway after
changing the installed capability catalog so its tool schemas are refreshed.

繁體：`actor_player_interact`經MCP Streamable HTTP提供共用玩家能力schema。
人類R沿用GUI及程式的角色與環境會話，支援配方填格、實體互動、原版攻擊及
下乘具。安裝的能力目錄變更後重新啟動Gateway，載入新的工具參數schema。

简体：`actor_player_interact`经MCP Streamable HTTP提供共用玩家能力schema。
人类R沿用GUI及程序的角色与环境会话，支持配方填格、实体交互、原版攻击及
下乘具。安装的能力目录变更后重新启动Gateway，加载新的工具参数schema。

```bash
PYTHONPATH=03-control-platform/src/test 05-mcp-gateway/.local-tool-app/venv/bin/python 05-mcp-gateway/src/test/live_player_tools.py
```

EN: Native world B passed MCP boarding, twenty-tick boat movement and dismount.
Three identical boarding requests produce one interaction event. Craft-all
turns three oak logs into twelve planks through the native grid. A repeated
fill request keeps one fill event. Unknown entities and exhausted ingredients
reject with zero ticks and unchanged Actor state. The fixture and inventory
setup use the control API; tested player operations use the HTTPS MCP endpoint.

繁體：B實機通過MCP上船、二十tick行駛及下船；三次上船重送只產生一項互動
事件。原版合成格把三原木合成十二木板，填格重送僅一項事件。未知實體及材料
用盡均拒絕且tick及角色不變。場景及材料由控制API準備，操作經HTTPS MCP執行。

简体：B实机通过MCP上船、二十tick行驶及下船；三次上船重发只产生一项交互
事件。原版合成格把三原木合成十二木板，填格重发仅一项事件。未知实体及材料
用尽均拒绝且tick及角色不变。场景及材料由控制API准备，操作经HTTPS MCP执行。

EN: `fan-out/mcp-player-tools-result.json` records schema, episodes and events;
`mcp-player-tools-trace.json` stores exact tool requests/results, and
`mcp-player-native-trace.json` stores setup observations. These are protocol
and game integration checks; full player and six-source parity remain pending.

繁體：上述結果保存schema、回合及事件，兩份軌跡保存工具與場景請求；完整玩家
與六來源對照待驗。
简体：上述结果保存schema、回合及事件，两份轨迹保存工具与场景请求；完整玩家
与六来源对照待验。
