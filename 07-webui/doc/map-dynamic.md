# Dynamic map / 動態地圖 / 动态地图

EN: MC062 passes cases38.1–38.3. A headful browser reads native B snapshots at ticks0,22,422. Eighteen PNGs cover positions/current/visited at 2048 and1024; 116 pixel checks match configured species colors, split-cell order, ground and castle coordinates. Displayed scores remain unchanged when resolution or layer changes.

繁體：MC062通過38.1至38.3。有視窗瀏覽器讀取B的tick0、22、422原生快照；18張PNG涵蓋三圖層及2048／1024，116像素檢查符合物種色、同格分色、地面及城堡座標。切換尺寸及圖層時顯示分數不變。

简体：MC062通过38.1至38.3。有窗口浏览器读取B的tick0、22、422原生快照；18张PNG覆盖三图层及2048／1024，116像素检查匹配物种颜色、同格分色、地面及城堡坐标。切换尺寸与图层时分数不变。

EN: Two witches and one human share two cells. Witch exploration grows from two to five cells after Step22. After the moving witch dies, current occupancy falls to one while five historical cells remain. Human and witch share a cell split by species ID. API scores, canvas metadata and frame pixels use the same snapshot ID. Images were visually inspected; A remains unchanged.

繁體：兩女巫及一人類共佔兩格；Step22後女巫歷史由二格增至五格，移動女巫死亡後當前一格、歷史仍五格。人類女巫同格按物種ID分色；API、畫布中繼資料及像素使用同一快照，圖像已檢視，A維持原狀。

简体：两女巫与一人类共占两格；Step22后女巫历史从二格增至五格，死亡后当前一格、历史仍五格。同格按物种ID分色；API、画布元数据及像素使用同一快照，已检查图像，A保持原状。

EN: Palette: `config/content-config/map-colors.json`; rebuild with `npm --prefix 07-webui run build`. Background refresh preserves the last valid snapshot label. Test requires Chrome and an installed Playwright module; browser data stays under this module's `data/`.

繁體：顏色設定後重新建置；背景更新保留有效快照標示。測試需Chrome及已安裝Playwright，瀏覽器資料存於本模組data。

简体：颜色设置后重新构建；后台更新保留有效快照标示。测试需要Chrome及已安装Playwright，浏览器数据保存在本模块data。

```bash
PYTHONPATH=03-control-platform/src/test \
PLAYWRIGHT_MODULE=/path/to/playwright/index.mjs \
03-control-platform/.local-tool-app/venv/bin/python 07-webui/src/test/map_dynamic_fixture.py
```

EN / 繁 / 简: Evidence / 證據 / 证据: `fan-out/map-dynamic-result.json`, `map-dynamic-api.json`, `map-dynamic-native-trace.json`, `map-dynamic-gui.png`, `map-dynamic-*-2048.png`, `map-dynamic-*-1024.png`, `map-dynamic-isolation.json`, build/run logs (exit0).
