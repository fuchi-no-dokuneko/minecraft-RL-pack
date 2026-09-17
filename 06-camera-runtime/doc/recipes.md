# Native recipe controls / 原生配方操作 / 原生配方操作

EN: Acquire Human R with F6, then E opens the Actor inventory. The recipe
panel uses native item icons and the server Actor's unlocked recipe list.
Green icons have ingredients. Click fills one recipe; Shift-click fills all
available ingredients. In FROZEN, F7 commits the queued selection; Shift-F7
steps ten ticks. Shift-click the output slot and F7 to collect the craft.
Arrows page through recipes. E closes the inventory.

繁體：F6接管人類R，E開啟背包。配方面板使用原版物品圖示及伺服器角色已解鎖
清單。綠色表示有材料；點擊填一份，Shift點擊填全部。凍結時按F7提交；
Shift-F7推進十tick。Shift點擊成品槽再按F7收取成品。箭頭翻頁，E關閉背包。

简体：F6接管人类R，E打开背包。配方面板使用原版物品图标及服务器角色已解锁
列表。绿色表示有材料；点击填一份，Shift点击填全部。冻结时按F7提交；
Shift-F7推进十tick。Shift点击成品槽再按F7收取成品。箭头翻页，E关闭背包。

```bash
PYTHONPATH=03-control-platform/src/test 06-camera-runtime/.local-tool-app/venv/bin/python 06-camera-runtime/src/test/native_recipe_fixture.py
MC_SERVER_ADDRESS=127.0.0.1:25566 06-camera-runtime/start.sh
PYTHONPATH=03-control-platform/src/test 06-camera-runtime/.local-tool-app/venv/bin/python 06-camera-runtime/src/test/live_native_recipes.py
```

EN: These commands reset B and use its game port. Stop an existing UAT client
before choosing another server. Result: `fan-out/native-recipes-result.json`;
state trace: `native-recipes-states.json`. This is a remote Actor inventory
adapter in the Fabric GUI; vanilla book search/categories are not implemented.

繁體：指令重置B並使用其遊戲端口；轉服前先停止現有UAT客戶端。結果及狀態軌跡
如上；此為Fabric GUI的遠端角色背包適配器，未實作原版配方書搜尋及分類。

简体：命令重置B并使用其游戏端口；转服前先停止现有UAT客户端。结果及状态轨迹
如上；此为Fabric GUI的远程角色背包适配器，未实现原版配方书搜索及分类。
