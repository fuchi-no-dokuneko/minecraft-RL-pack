# Storage UAT / 儲物驗收 / 储物验收

EN: PASS for the native screen and the cases below. Two real Fabric worlds were running; world A supplied the GUI fixture, B the transaction regression. This does not complete all player inventory or persistence requirements.

繁體：原生畫面及下列案例PASS；兩個真實Fabric世界運行，A供GUI夾具，B供交易回歸。未宣稱完整玩家背包及持久化驗收。

简体：原生界面及下列案例PASS；真实Fabric世界A提供GUI，B运行交易回归，完整背包与持久化仍未验收。

| Case / 案例 / 案例 | Actual / 實測 / 实测 |
|---|---|
| Pages / 分頁 / 分页 | 49 distinct IDs; 45 + 4; same snapshot |
| Weapon / 武器 / 武器 | damage 7; Sharpness II; unchanged round trip |
| Stack / 堆疊 / 堆叠 | 130 planks; 1 + 64 withdrawn and returned |
| Frozen / 凍結 / 冻结 | click: 0 tick; F7 success: 1 tick |
| Competition / 競爭 / 竞争 | peer gets sword once; queued GUI request INSUFFICIENT_RESOURCE |
| Switch / 開關 / 开关 | FEATURE_DISABLED; 0 tick and inventory/stock delta |
| PLAY / 運行 / 运行 | one click, one apple transaction at tick 38; no F7 |
| Handoff / 交接 / 交接 | unsent click discarded; old lease CONTROL_CONFLICT |

EN: Evidence: `fan-out/native-storage-{result,play,handoff}.json`, `native-storage-gui-final.log`, `native-storage-api-regression.log`. The initial blurred screenshot is preserved in `fan-out/native-storage-before-blur-fix/`; Minecraft Screen.render already renders its background. Drawing it twice blurred the custom content. The corrected native screenshot was visually checked and copied to `fan-out/native-storage-final.png`.

繁體：證據如上。初次模糊圖保留於before-blur-fix；原生Screen.render已繪製背景，重複呼叫模糊了自訂內容。修正後截圖已目視確認，複本為native-storage-final.png。

简体：证据如上，保留初次模糊图；原生方法已绘制背景，重复调用模糊了自定义内容。修复后的截图已目视核对并复制到fan-out。

EN: The demo remains FROZEN with the native storage screen open on the left and btop on the right. Close with G/Esc, release control with F6. `native_storage_demo.py` reopens the current scene without resetting its stock. Search and arbitrary transfer counts are not implemented.

繁體：示範凍結，左邊保留原生儲物畫面，右邊btop。G/Esc關閉、F6釋放控制；demo腳本沿用當前庫存。搜尋及任意數量輸入未實作。

简体：示范冻结，左边原生储物界面，右边btop。G/Esc关闭、F6释放控制；demo脚本保留库存，搜索及任意数量输入未实现。
