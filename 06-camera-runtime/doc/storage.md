# Shared storage / 共享儲物櫃 / 共享储物柜

EN: In Minecraft, F6 acquires a human R and G opens shared storage. The left grid withdraws; the right deposits from the actor's main inventory. Click transfers one item, Shift-click up to one stack. Item durability and components travel with the item. FROZEN queues the click until F7; PLAY submits at the next simulation boundary. G/Esc closes without committing an unsent click.

繁體：Minecraft內以F6接管人類R，G開啟共享儲物櫃。左邊取出，右邊存入角色主背包；點擊一件，Shift點擊最多一疊，保留耐久及資料元件。凍結時等待F7，PLAY在模擬邊界執行；G/Esc關閉不提交未送出的操作。

简体：F6接管人类R，G打开共享储物柜。左取右存；单击一件，Shift最多一叠，保留耐久及数据组件。冻结等F7，PLAY在模拟边界执行；关闭不提交未发送操作。

EN: Pages show 45 item records from one server snapshot. Previous/Next preserve that snapshot; Refresh obtains current stock. A transaction result refreshes the first page. Stock may change after display; the server checks the current count and rejects a depleted item without loss. Turning the feature off retains stock. Actor/episode handoff closes the screen. Quantities above 999 have a compact badge and an exact hover count.

繁體：每頁45筆，前後頁沿用同一快照；Refresh讀取目前庫存，交易結果後更新第一頁。顯示後的競爭取物由伺服器再次核對，缺貨拒絕且不扣量；停用保留庫存，角色／回合交接關閉畫面。超過999顯示縮寫，游標顯示完整數量。

简体：每页45笔，翻页同快照；刷新和交易结果读取当前库存。竞争缺货由服务器拒绝且不扣量，停用保留库存，控制交接关闭画面；大数量悬停显示完整值。

EN: Native tests cover 49 distinct item IDs, damage=7/Sharpness II, a 130-plank round trip, stale-stock competition and disabling after queuing. Evidence: `fan-out/native-storage-result.json` and `native-storage-gui-final.log`. Reproduce using platform Python with `PYTHONPATH=03-control-platform/src/test`: run `native_storage_fixture.py`, then `live_native_storage.py` under this module's `src/test`. PLAY validation uses `live_storage_play.py`. Search, custom transfer quantities and complete inventory persistence remain open.

繁體：測試涵蓋49種ID、耐久7與鋒利II、130木板往返、競爭及排隊後停用；證據及重現指令如上。PLAY另有案例；搜尋、自訂數量及完整背包持久化未完成。

简体：测试覆盖49种ID、耐久7与锋利II、130木板往返、竞争及排队后停用，证据与重现方法如上；搜索、自定义数量及完整背包持久化未完成。
