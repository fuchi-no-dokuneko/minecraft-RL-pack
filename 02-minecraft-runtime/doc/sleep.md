# Sleep / 睡眠 / 睡眠

EN: Player interactions place a native bed and enter it using vanilla checks. body.sleep reports sleeping, sleep ticks, bed and respawn coordinates. wake_up invokes the native player lifecycle; an awake player receives ACTION_UNSUPPORTED before simulation advances. MCP uses the shared capability schema. Native controls use right-click to enter and Shift to wake; frozen inputs wait for F7.

繁體：原生放床與互動沿用玩家睡眠條件。body.sleep提供睡眠tick、床及重生座標；wake_up使用原生生命週期，清醒時拒絕且不推進。MCP共用能力；鍵鼠右鍵入床、Shift離床，凍結輸入等待F7。

简体：沿用原生放床、睡眠及离床，快照含床与重生位置。清醒时拒绝离床；MCP与键鼠共用能力，冻结输入等待F7。

EN: Native tests pass paced Step versus SPRINT, frozen wall waits, three retries with one wake event, daytime refusal, respawn-point retention and Reset while sleeping. A sole sleeper wakes after the native sleep threshold without skipping the configured NIGHT; the episode advances only its allocated 100 ticks. This is selected player coverage, not completion of requirement 27. Brewing and enchanting evidence is linked below.

繁體：步進及加速相等；凍結等待、三次重送只離床一次、白天拒絕、重生點保留與睡眠中Reset通過。單人睡眠達原版門檻後醒來，仍處自訂夜晚，只推進配額100tick。第27項完整矩陣尚未完成。

简体：两模式、冻结、重送、白天拒绝、重生点及睡眠中重置通过；单人睡眠不跳过自定义夜晚。完整玩家第27项仍待验收。

EN: Reproduce module 03 sleep_probe.py/live_sleep.py; module 05 live_sleep_tool.py; module 06 native_sleep_fixture.py then live_native_sleep.py, using each module's Python and test paths. Evidence in root fan-out: sleep-result.json, mcp-sleep-result.json and native-sleep-result.json. The native result links inspected desktop images.

繁體：依上述模組Python及測試路徑重現，fan-out保存結果；原生結果連結已檢視的桌面圖像。

简体：使用对应模块Python与测试路径重现；fan-out保存结果及已检查的原生截图路径。

EN: Related: [brewing](brewing.md), [enchanting](enchanting.md).

繁體：相關：[釀造](brewing.md)、[附魔](enchanting.md)。

简体：相关：[酿造](brewing.md)、[附魔](enchanting.md)。
