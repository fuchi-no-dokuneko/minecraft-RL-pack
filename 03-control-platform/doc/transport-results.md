# Transport / 傳輸 / 传输

EN: Same-host native acceptance passed. The control and MCP processes listen only on8443 and8444; the two game JVMs listen on25565 and25566. Each JVM keeps one established connection to the existing WorldLink on8443. Managed game children are counted as game processes, separately from platform listeners.

繁體：本機原生驗收通過。控制與MCP平台只監聽8443及8444；兩個遊戲JVM監聽25565及25566，各有一條已建立的8443 WorldLink。平台管理的遊戲子程序另歸遊戲端口，不混入平台端口數。

简体：本机原生验收通过。控制与MCP平台只监听8443及8444；两个游戏JVM监听25565及25566，各有一条已建立的8443 WorldLink。平台管理的游戏子进程另归游戏端口，不混入平台端口数。

EN: Both IPv4 TLS endpoints negotiated TLS1.3 and ALPN h2 using project self-signed certificates. Twelve interleaved HTTPS/MCP movement requests reached native actors through the existing Java gRPC links. Results preserved request/world/episode identifiers and exact tick ranges. Twelve SSE events matched request, world, episode, actor, environment session and game-thread execution. Both worlds completed15 ticks.

繁體：兩個IPv4入口以專案自簽憑證協商TLS1.3及h2。十二個交錯HTTPS／MCP移動請求經既有Java gRPC連線到達原生角色；回覆識別及tick範圍相符。十二筆SSE事件對應請求、世界、回合、角色、環境會話及遊戲執行緒；兩世界各完成15tick。

简体：两个IPv4入口以项目自签证书协商TLS1.3及h2。十二个交错HTTPS／MCP移动请求经既有Java gRPC连接到达原生角色；回复标识及tick范围相符。十二笔SSE事件对应请求、世界、回合、角色、环境会话及游戏线程；两世界各完成15tick。

```bash
PYTHONPATH=03-control-platform/src/test:05-mcp-gateway/src/test \
05-mcp-gateway/.local-tool-app/venv/bin/python \
05-mcp-gateway/src/test/live_transport_routing.py
```

EN: Evidence: `fan-out/transport-routing-result.json`, `mc116-transport.log`, and `transport-a.json`/`transport-b.json`. Requires running A/B and both platforms. Requirement06.1 and06.3 passed;06.2 is verified locally only. LAN remains unmeasured: a second configured host and IPv4 endpoint are needed. Next experiment repeats the routing/SSE sequence across that link and records host identity, RTT and event correspondence.

繁體：證據為上述結果與請求紀錄，須先啟動A／B及兩平台。06.1、06.3通過；06.2僅本機通過。LAN缺第二台已配置主機及IPv4端點，下一實驗為跨機重跑並記錄主機、RTT及事件對照。

简体：证据为上述结果与请求记录，须先启动A／B及两平台。06.1、06.3通过；06.2仅本机通过。LAN缺第二台已配置主机及IPv4端点，下一实验为跨机重跑并记录主机、RTT及事件对照。
