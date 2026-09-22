# Jev results / Jev結果 / Jev结果

EN: MC157 passed real HTTPS MCP and native Minecraft control. Human JSON
state used `jev_decide` followed by its proposed MCP Step; Witch text state
used `jev_step`. Both chose north and moved north over10ticks. Provider
reported `jev-1.13.0`; measured requests were693ms and274ms. These are two
functional samples, not a latency benchmark or policy success-rate claim.

繁體：MC157通過真實HTTPS MCP與Minecraft控制。人類JSON先取得建議再
提交MCP Step；女巫文字直接決策步進，皆向北移動10tick。提供者回報
jev-1.13.0，兩次693／274毫秒；此為功能樣本，不代表效能或策略成功率。

简体：MC157真实MCP控制人类JSON及女巫文字，两者向北移动10tick。
提供者报告jev-1.13.0，请求693／274毫秒；这是功能样本，不是性能结论。

EN: Waiting advanced zero ticks. Repeating each request twice reused its
result, without extra provider calls or movement. Native ACTOR_ACTION events
match both request/session IDs at ticks1 and11. Four endpoint tools expose
all five enum tags; text/JSON queries make zero provider calls. Original MCP
five-tag control also passed after sharing the tag implementation.

繁體：等待增量0tick，每筆重送兩次未多呼叫API或移動。原生事件於tick1／11
對應請求與會話；四工具具五標籤，文字／JSON查詢不呼叫API，原MCP回歸通過。

简体：等待0tick，重送无额外API或动作。原生事件对应请求及会话；四工具五标签，
观察不调用API，原MCP回归通过。

```bash
08-jev-adapter/.local-tool-app/venv/bin/python 08-jev-adapter/src/test/live_endpoint.py
PYTHONPATH=03-control-platform/src/test 08-jev-adapter/.local-tool-app/venv/bin/python 08-jev-adapter/src/test/live_decision.py
08-jev-adapter/.local-tool-app/venv/bin/python 08-jev-adapter/src/test/test_provider_stop.py
```

EN: Live decision replay calls the external API. Evidence:
`fan-out/jev-endpoint-result.json`, `jev-decision-result.json`,
`mc157-validation.json`. Stop tests use a mocked HTTP transport: connection
failure blocks after1attempt; HTTP503 blocks after3; persisted stop survives
reload. No deliberate failing requests were sent to the provider.

繁體：重跑決策測試會呼叫外部API。證據如上；停止測試使用HTTP替身，連線
失敗1次／503三次後停止，重載保留；未向提供者故意送失敗請求。

简体：重跑决策测试调用外部API。停止测试用HTTP替身，连接失败1次／503三次
后停止并持久化；没有向提供者故意发送失败请求。

EN: Initial client-lifespan and fixture Vec3 errors were fixed and preserved.
Including that fixture run:3 actual provider calls,0 API failures.

繁體：客戶端生命週期及測試座標錯誤已修正並保留證據；API共3次、失敗0次。

简体：保留已修正的客户端生命周期及测试坐标读取错误；真实API共3次、失败0次。
