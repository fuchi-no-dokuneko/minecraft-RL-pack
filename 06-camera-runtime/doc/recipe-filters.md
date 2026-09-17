# Recipe filters / 配方篩選 / 配方筛选

EN: The native actor inventory searches unlocked crafting recipes by recipe
ID or localized output name. Category selection uses Minecraft's building,
equipment, redstone and misc categories, plus all. Craftable-only filtering
uses the server's inventory/grid matcher. Filtering changes no game state.

繁體：原生角色背包以配方ID或本地化成品名稱搜尋已解鎖配方；分類沿用
Minecraft的建築、裝備、紅石、其他，加上全部。只顯示可合成使用伺服器
背包與格子比對結果；篩選不改變遊戲狀態。

简体：原生角色背包以配方ID或本地化成品名称搜索已解锁配方；分类沿用
Minecraft的建筑、装备、红石、其他，加上全部。只显示可合成使用服务器
背包与格子匹配结果；筛选不改变游戏状态。

EN: Click the search field to type; Ctrl+A and Backspace edit the query.
Typing E while focused enters text. Esc closes the inventory; F7 still
submits a queued crafting operation in a frozen world. Clicking a recipe
fills the actual player crafting grid, and taking its output consumes
ingredients through Minecraft's screen handler.

繁體：點搜尋欄輸入，Ctrl+A及退格編輯；欄位有焦點時E為文字，Esc關閉
背包。凍結世界仍以F7提交已排入的合成操作；點配方填入真實玩家格子，
取成品時由Minecraft容器處理器消耗材料。

简体：点搜索栏输入，Ctrl+A及退格编辑；字段有焦点时E为文字，Esc关闭
背包。冻结世界仍以F7提交已排入的合成操作；点配方填入真实玩家格子，
取成品时由Minecraft容器处理器消耗材料。

```bash
PYTHONPATH=03-control-platform/src/test 06-camera-runtime/.local-tool-app/venv/bin/python 06-camera-runtime/src/test/native_recipe_fixture.py
MC_SERVER_ADDRESS=127.0.0.1:25566 06-camera-runtime/start.sh
PYTHONPATH=03-control-platform/src/test 06-camera-runtime/.local-tool-app/venv/bin/python 06-camera-runtime/src/test/live_recipe_filters.py
```

EN: Evidence: `fan-out/recipe-filters-result.json`, native input states and
three GUI screenshots. The test searches an absent name, finds oak planks,
compares five category views with server recipes, filters craftable entries,
then crafts planks and a TNT cannon. Furnace-specific recipe interfaces and
the full vanilla recipe-book widget remain outside this adapter's coverage.

繁體：上述結果、原生輸入狀態及三張GUI截圖保存證據。測試無匹配搜尋、
木板名稱、五種分類與伺服器一致、可合成篩選，並合成木板及TNT炮。
此適配器未涵蓋熔爐專用配方介面及完整原版配方書元件。

简体：上述结果、原生输入状态及三张GUI截图保存证据。测试无匹配搜索、
木板名称、五种分类与服务器一致、可合成筛选，并合成木板及TNT炮。
此适配器未覆盖熔炉专用配方界面及完整原版配方书组件。
