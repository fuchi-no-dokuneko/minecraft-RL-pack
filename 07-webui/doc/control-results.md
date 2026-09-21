# Native controls / 原生控制 / 原生控制

EN: The headful browser controlled two native worlds. Live controller IDs followed a policy-to-human handoff. Species enablement, global rate/cap and region multiplier/cap matched the applied configuration and tick. The other world stayed unchanged. Switching worlds during a delayed request preserved the original request target and cleared stale feedback.

繁體：有視窗瀏覽器操作兩原生世界。控制者識別隨策略交接至用戶；物種開關、全服頻率／上限及區域倍率／上限與生效tick相符，另一世界不變。延遲請求期間切換世界，原請求仍作用原世界，舊回覆不混入新畫面。

简体：有窗口浏览器操作两原生世界。控制者标识随策略交接至用户；物种开关、全服频率／上限及区域倍率／上限与生效tick相符，另一世界不变。延迟请求期间切换世界，原请求仍作用原世界，旧回复不混入新画面。

EN: Three actors × six camera modes matched native rendered world, episode, tick, position, orientation and FOV. UAT changes left training cameras unchanged. Four offline events resumed without duplicates. Fixed/free modes use positions; actor modes use actor UUIDs. Tracking offset/FOV were corrected to top-level fields; the first failed test remains archived.

繁體：三角色乘六鏡頭模式，原生世界、回合、tick、位置、方向與FOV相符；UAT操作不改訓練鏡頭。四筆離線事件無重複接續。固定／自由模式使用位置，其餘使用角色身份；追蹤offset／FOV欄位已修正，首輪失敗保留。

简体：三角色乘六镜头模式，原生世界、回合、tick、位置、方向与FOV相符；UAT操作不改训练镜头。四笔离线事件无重复接续。固定／自由模式使用位置，其余使用角色身份；追踪字段已修正，首轮失败保留。

```bash
PYTHONPATH=03-control-platform/src/test \
03-control-platform/.local-tool-app/venv/bin/python \
07-webui/src/test/controls_fixture.py
PLAYWRIGHT_MODULE=/path/to/playwright/index.mjs \
03-control-platform/.local-tool-app/venv/bin/python \
07-webui/src/test/run_gui.py 07-webui/src/test/controls_gui.mjs
```

EN: Requires the built WebUI, two READY full worlds and UAT connected to B. Evidence: `fan-out/monitor-controls-result.json`, `monitor-controls-web.png`, `mc122-native-screen.png`, `mc122-controls-gui.log`. Native full-screen actor view inspected; requirement 41's remaining coverage is tracked separately.

繁體：需已建置WebUI、兩完整READY世界及連接B的UAT；上述證據已檢視，需求41剩餘覆蓋另列。

简体：需已构建WebUI、两完整READY世界及连接B的UAT；上述证据已检查，需求41剩余覆盖另列。
