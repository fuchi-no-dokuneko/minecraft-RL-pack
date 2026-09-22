# Player tool arguments / 玩家工具參數 / 玩家工具参数

EN: `actor.player_interact` now advertises the native operation arguments that
were previously accepted without being described: slot selection/clicks, whole
stack drops and block coordinates/faces. Conditional requirements identify the
fields needed by each operation. Unknown fields are rejected by the MCP adapter;
the shared server still checks reach, inventory, screen identity and resources.

繁體：玩家工具現明確列出先前可接收但未描述的槽位選擇／點擊、整組丟棄、
方塊座標及面向參數。各操作具有必要欄位條件；MCP拒絕未知欄位，伺服器繼續
檢查距離、背包、容器身份與資源。

简体：玩家工具现在明确列出槽位选择／点击、整组丢弃、方块坐标与朝向参数，
按操作要求必要字段。MCP拒绝未知字段；服务器继续检查距离、背包、容器身份
和资源。

```bash
PYTHONPATH=03-control-platform/src/test \
05-mcp-gateway/.local-tool-app/venv/bin/python \
05-mcp-gateway/src/test/live_player_tools.py
PYTHONPATH=03-control-platform/src/test \
05-mcp-gateway/.local-tool-app/venv/bin/python \
05-mcp-gateway/src/test/live_sleep_tool.py
```

EN: Both real HTTPS MCP tests passed: boarding/steering/dismounting a boat,
crafting 12 planks from three logs, repeated requests without duplicate effects,
and bed interaction followed by waking. Exhausted materials and invalid wake state
preserved the world tick. Evidence: `fan-out/mcp-player-tools-result.json`,
`fan-out/mcp-sleep-result.json`, with request/result traces beside them.

繁體：兩套真實HTTPS MCP測試通過：乘船／划船／下船、三原木合成十二木板、
重送不重複生效、睡床及喚醒。材料不足與已醒狀態拒絕時，世界tick不變。
上述路徑保存結果及相鄰請求軌跡。

简体：两套真实HTTPS MCP测试通过：乘船／划船／下船、三原木合成十二木板、
重送不重复生效、睡床及唤醒。材料不足与已醒拒绝时tick不变；结果和请求轨迹
保存在上述路径。
