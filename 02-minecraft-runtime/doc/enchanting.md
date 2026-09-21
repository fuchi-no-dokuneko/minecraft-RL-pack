# Enchanting / 附魔 / 附魔

EN: human_r player_interact adds screen_button with sync_id and button 0–2 for the native enchanting table. Native EnchantmentScreenHandler owns offers, randomness, item changes, lapis and level costs. Validation rejects stale screens, invalid buttons, unsuitable items, range and resource failures before advancing a tick. Player body exposes experience; player_screen.enchanting exposes the three offers and eligibility.

繁體：人類R增加原生附魔桌screen_button，參數為sync_id及0至2的button。原生處理器持有選項、抽樣、物品與成本；舊視窗、非法按鈕、物品、距離及資源錯誤在推進前拒絕。快照提供經驗、選項及資格。

简体：人类R以screen_button操作原生附魔桌；原生处理器负责抽样、物品及成本，校验失败不推进tick。快照提供经验与三组选项。

EN: Native world A tests gain 48 XP from eight thrown bottles, reach level four, then spend one level and one of three lapis. The iron sword receives Knockback I and Unbreaking I. Repeating one request three times commits once. Paced Step at 20 TPS and SPRINT reproduce XP and the item. Insufficient XP/lapis, invalid button and stale-screen cases preserve state. Clean restart while the table is open returns its items to inventory and retains XP, enchantments, episode and tick.

繁體：A世界八瓶經驗取得48點、達四級；附魔扣一級及一粒青金石，鐵劍取得擊退I與耐久I。三次重送只提交一次，20TPS步進與加速結果相等。拒絕案例不改狀態；開啟桌面時正常重啟，物品回背包並保留經驗、附魔與回合時點。

简体：原生经验、扣量、重送及两种步进结果通过；拒绝不改状态。打开桌面时重启保留物品、经验、附魔及回合时点。

EN: MCP shares schema, costs and retries. Native GUI right-click opens the table; Shift-click inserts ingredients; selection waits for F7 in FROZEN. Offers show required level and cost. Item retrieval and close pass. Full player acceptance remains requirement 27.

繁體：MCP共用schema與成本；原生GUI右鍵開桌、Shift點擊放入材料，點選附魔等待F7步進，顯示等級及成本。完整玩家矩陣仍屬27。

简体：MCP与原生键鼠共用操作，冻结时等待F7，显示等级及成本。完整玩家矩阵仍待第27项。

EN: Evidence under root fan-out: enchanting-result.json, enchant-reload-result.json, mcp-enchant-result.json and native-enchanting-result.json. Reproduce module 03 live_enchanting.py/live_enchant_reload.py; module 05 live_enchant_tool.py; module 06 native_enchant_fixture.py then live_native_enchanting.py. Use each module's Python and test import paths. The GUI result links full desktop captures.

繁體：證據、重現程式及模組Python如上；GUI結果連結完整桌面截圖。

简体：证据及复现程序如上，使用所属Python与测试路径；GUI结果链接完整截图。
