# Revival / 復活 / 复活

EN: Requirement23 uses native Minecraft and HTTPS MCP. A witch moves for ten
ticks, throws REVIVE, then steps to impact at tick14. Four dead R species
return at their death positions with full health, the same actor identity,
new entity UUIDs and life_index2. Equipment is empty, as requested.

繁體：第23項使用原生Minecraft及HTTPS MCP。女巫移動十tick，投擲REVIVE並
步進至tick14命中；四種R怪物在死亡位置滿血復活，邏輯身份保留，實體UUID
更新，life_index為2，依用戶要求沒有裝備。

简体：第23项使用原生Minecraft及HTTPS MCP。女巫移动十tick，投掷REVIVE并
步进至tick14命中；四种R怪物在死亡位置满血复活，逻辑身份保留，实体UUID
更新，life_index为2，依用户要求没有装备。

EN: Three identical throw requests commit once. The four death IDs match four
revival events; four dropped souls remain. Observation during a wall-clock
wait advances zero ticks. The old corpse is removed on successful revival;
native entity queries verify that its UUID no longer exists. This fixes the
overlapping corpse seen in the retained before-fix GUI evidence.

繁體：同一投擲重送三次只提交一次；四個死亡ID對應四次復活，四粒靈魂石
保留。牆鐘等待期間觀測不推進tick。成功復活清除舊屍體，原生查詢確認其
UUID不存在；修正前屍體重疊的GUI證據另行保留。

简体：同一投掷重发三次只提交一次；四个死亡ID对应四次复活，四粒灵魂石
保留。墙钟等待期间观测不推进tick。成功复活清除旧尸体，原生查询确认其
UUID不存在；修正前尸体重叠的GUI证据另外保留。

```bash
PYTHONPATH=03-control-platform/src/test 05-mcp-gateway/.local-tool-app/venv/bin/python 05-mcp-gateway/src/test/live_revive_tool.py
PYTHONPATH=03-control-platform/src/test 06-camera-runtime/.local-tool-app/venv/bin/python 06-camera-runtime/src/test/live_revived_views.py
```

EN: Evidence: `fan-out/mcp-revive-tool-result.json`, its request trace, and
`revived-camera-result.json`. Before-fix visual failures remain in
`revived-camera-before-cleanup/`; corrected portraits were inspected. The blocked-position and potion/schedule race
cases are in [night-revival.md](../../02-minecraft-runtime/doc/night-revival.md).
MCP calls are scripted protocol tests; no model inference is claimed.

繁體：上述結果與請求軌跡保存證據；修正後四張原生截圖已檢視；受阻與競合見連結文件。
MCP由腳本呼叫真實協定，沒有宣稱模型推論。

简体：上述结果与请求轨迹保存证据；修正后四张原生截图已检查；受阻与竞争见链接文件。
MCP由脚本调用真实协议，没有宣称模型推理。
