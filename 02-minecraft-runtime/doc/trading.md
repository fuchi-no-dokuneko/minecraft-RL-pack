# Trading / 交易 / 交易

EN: player_interact select_trade accepts sync_id and trade_index. The native MerchantScreenHandler selects and autofills a recipe; ordinary slot actions take its output. Minecraft owns costs, uses, item components and merchant XP. Snapshots expose offers, prices, stock and server merchant level. Selection and slot actions enforce merchant reach and visibility. Close returns remaining inputs through vanilla handling.

繁體：select_trade使用sync_id及trade_index，由原生商人處理器選配方及填料，槽位操作取貨。成本、次数、元件與經驗由原版持有；快照提供價格、庫存與伺服器等級。選項與取貨均檢查距離及視線。

简体：原生商人处理器负责配方、扣料、库存、元件及经验；选项和取货检查距离视线，关闭沿用原生退料。

EN: A native villager spawn egg supplies a stationary two-offer fixture. Six emeralds/eight wheat become six bread and one enchanted, damaged iron sword, leaving one emerald/four wheat. Paced Step and SPRINT match these costs and uses. Tests cover empty resources, sold-out output, stale/invalid screens, retries, frozen waits, Reset and saved restart with continued trading. Autonomous villager restocking is outside this fixture.

繁體：原生生成蛋建立固定兩配方村民；六綠寶石及八小麥，換六麵包與一把附魔受損鐵劍，餘一綠寶石四小麥。步進加速的成本次数相等；資源不足、售罄、錯誤、重送、凍結、重置與重啟接續通過。本夾具不驗證自主補貨。

简体：两配方成本、售罄、物品元件、重送、冻结、重置及重启接续已测；自主村民补货另计。

EN: MCP uses the same schema. Native GUI right-click, offer selection and Shift-click trade through frozen F7. The final screenshot uses Minecraft's verified villager texture. Earlier missing texture and remote output collection failures are retained in fan-out/mc104-trade-gui-before/ and mc104-trade-range-before/. Merchant levels come from server entities, not client-only menu fields.

繁體：MCP共用schema；原生GUI右鍵、選項及Shift取貨等待F7。貼圖、遠端取貨與等級資料問題已修正，原失敗保留。

简体：MCP及原生键鼠共用操作；贴图、距离和服务器等级已修正，保留原失败。

EN: Reproduce module 03 live_trading.py, live_trade_limits.py and live_trade_reload.py; module 05 live_trade_tool.py; module 06 native_trade_fixture.py then live_native_trading.py. Use module Python/test paths. Root fan-out holds trading-result.json, trade-limits-result.json, trade-reload-result.json, mcp-trade-result.json and native-trading-result.json. Requirement 27 remains partial.

繁體：使用所屬Python及測試路徑重現；結果存fan-out。第27項尚未完整通過。

简体：使用所属Python与测试路径重现；结果存fan-out。第27项仍未完整通过。
