# 07-webui

EN: Install local tools, then application dependencies. Runtime files belong in `data/`. Refer to root `todo.txt` for implementation gaps.

EN: Open the control platform HTTPS address, select a world and choose positions, current occupancy or historical exploration. The map uses one immutable game snapshot, actual terrain heights and shared occupancy data. Same-cell species are split in species-ID order. PNG export is 2048×2048. Map time and world state time are displayed separately. [Monitoring acceptance](acceptance.md) records completed native cases.

EN: Native-browser test: run `src/test/map_gui.mjs` from the repository root with Node, Chrome and `PLAYWRIGHT_MODULE` pointing to an installed Playwright module. It selects both fixture worlds, changes layers and checks unchanged displayed scores at 1024/2048. Evidence: `fan-out/map-web-uat.json`, `map-web-uat.png`, and `map-*.png`.

繁體：先安裝本地工具，再安裝應用依賴。運行資料放在 `data/`。實作缺口見根目錄 `todo.txt`。

繁體：從控制平台HTTPS選擇世界與三種圖層，地形和物種資料使用同一快照；同格按物種排序分色，可匯出2048圖像。兩世界有視窗操作與1024／2048分數不變已驗證。監察設定及事件復原驗收見acceptance.md。

简体：先安装本地工具，再安装应用依赖。运行数据放在 `data/`。实现缺口见根目录 `todo.txt`。

简体：从控制平台HTTPS选择世界与三种图层，地形和物种数据使用同一快照；同格按物种排序分色，可导出2048图像。两世界有窗口操作与1024／2048分数不变已验证。监控设置及事件恢复验收见acceptance.md。
