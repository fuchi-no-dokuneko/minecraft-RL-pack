# Native inventory / 原生背包 / 原生背包

EN: Acquire a human with F6, then press E. The Minecraft screen displays the Actor's server slot layout, item components, cursor and crafting output. Left/right click moves or splits stacks; Shift-click uses the vanilla quick-move handler. In FROZEN, a click queues one operation and F7 submits one tick; Shift-F7 submits ten. In PLAY it applies at a game boundary. The observer's inventory is separate.

繁體：F6接管人類後按E，Minecraft畫面顯示Actor的伺服器槽位、資料元件、游標物品與合成結果。左右鍵移動或拆分，Shift使用原版快速轉移。凍結時先排一項操作，F7一步、Shift-F7十步；PLAY於遊戲邊界執行。觀察玩家背包另存。

简体：F6接管人类后按E，显示Actor的服务器槽位、数据元件、光标及合成结果。左右键移动拆分，Shift快速转移。冻结时排队，F7一步、Shift-F7十步；PLAY于游戏边界执行。观察玩家背包独立。

EN: Slot requests include the active container sync ID. A stale container returns STALE_SCREEN before simulation changes. Server receipts keep the screen waiting until the submitted operation is rejected or its applied tick is observed. Closing queues the native close-container operation, also subject to the next legal tick. Drag distribution, recipe-book controls and special container widgets remain incomplete.

繁體：槽位請求附容器身份，舊容器回傳STALE_SCREEN且不改模擬。畫面等待伺服器拒絕結果或生效tick，關閉容器亦等待合法步進。拖曳分配、配方書及特殊容器控制尚未完成。

简体：槽位请求附容器身份，旧容器拒绝且不改变模拟。界面等待拒绝结果或生效tick，关闭同样等待合法步进。拖放分配、配方书及特殊容器控制未完成。

EN: Native mouse UAT passed TNT-cannon crafting, chestplate equip/unequip with damage=4 and zero tick change before F7. Evidence: `fan-out/native-inventory-results.json`, `native-inventory-crafting.png` and `container-identity-native.json`. Reproduce using `src/test/native_inventory_fixture.py`, then `src/test/live_native_inventory.py` with the UAT client running.

繁體：原生滑鼠合成TNT炮、裝卸耐久4胸甲及F7前零tick案例通過；上述夾具與GUI腳本可重現，證據位於根目錄fan-out。

简体：原生鼠标合成TNT炮、装卸耐久4胸甲及F7前零tick案例通过；使用上述夹具及GUI脚本重现，证据位于根目录fan-out。
