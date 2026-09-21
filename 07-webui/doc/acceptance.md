# Requirement 41 / 需求41 / 需求41

EN: PASS. The native browser compared 59 displayed world/economy/actor fields per world (118 total) against API values at tick65. Both worlds had three native actors. Purchase transactions, soul-trade advancement rewards and all four damage events per world matched their native episode/event IDs. Damage totals were four health per world. No game or browser response was mocked.

繁體：PASS。原生瀏覽器在tick65核對每世界59個世界／經濟／角色欄位，共118個；兩世界各三角色。購買交易、靈魂交易成就及每世界四筆傷害對應原生回合和事件ID，傷害各合計四點。遊戲及瀏覽器回覆未模擬。

简体：PASS。原生浏览器在tick65核对每世界59个世界／经济／角色字段，共118个；两世界各三角色。购买交易、灵魂交易成就及每世界四笔伤害对应原生回合和事件ID，伤害各合计四点。游戏及浏览器回复未模拟。

EN: [Control tests](control-results.md) cover live owners, settings, camera selection, retained-cursor reconnect and expired-cursor snapshots. [Monitoring tests](monitoring-test.md) cover native process/GPU and training metrics. [Map tests](map-dynamic.md) cover snapshot-derived species pixels. These separate runs collectively cover 41.1–41.3; no single screenshot is claimed to demonstrate all behaviors.

繁體：控制測試涵蓋控制者、設定、鏡頭、游標接續及過期快照；監察測試涵蓋程序／GPU和訓練指標；地圖測試核對快照物種像素。各次實測共同覆蓋41.1至41.3。

简体：控制测试覆盖控制者、设置、镜头、游标恢复及过期快照；监测测试覆盖进程／GPU和训练指标；地图测试核对快照物种像素。各次实测共同覆盖41.1至41.3。

```bash
PYTHONPATH=03-control-platform/src/test \
03-control-platform/.local-tool-app/venv/bin/python \
07-webui/src/test/monitor_contract_fixture.py
PLAYWRIGHT_MODULE=/path/to/playwright/index.mjs \
03-control-platform/.local-tool-app/venv/bin/python \
07-webui/src/test/run_gui.py 07-webui/src/test/monitor_contract_gui.mjs
```

EN: Requires two READY full worlds, built WebUI and native UAT on B. Evidence: `fan-out/monitor-contract-{fixture,result}.json`, `monitor-contract-web.png`, `mc123-monitor-gui.log`. Runtime event retention and in-memory metric history remain bounded; historical storage across platform restarts is not claimed.

繁體：需兩READY完整世界、已建置WebUI及B的原生UAT；證據如上。事件和記憶體指標有保留上限，不宣稱監察歷史跨平台重啟保存。

简体：需两READY完整世界、已构建WebUI及B的原生UAT；证据如上。事件及内存指标有保留上限，不宣称监测历史跨平台重启保存。
