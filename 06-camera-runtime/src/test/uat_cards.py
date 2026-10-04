def cards():
    return [
      ('lifecycle',12,'原生後端測試｜03、04、11\n\n03：故障重啟後，回合仍在 tick 500 停止\n11：舊程序的回合標為 ABORTED\n04：A 暫停期間，B 成功釋放及重取租約\n\n證據：mc186-restart-result / mc186-expiry-result'),
      ('network',12,'原生連線測試｜08、10\n\n08：Driver、HTTPS、MCP 使用設定的地址與端口\n測試入口 127.0.0.2:18443；MCP 18444\n10：HTTP 逾時後查回原 Step40，重送仍為 tick40\n\n此項使用同機替代地址，沒有宣稱跨主機 LAN 驗收'),
      ('rl-map',12,'Gym 與監察｜12、13、14、15\n\n12：直接 step 的 info 包含世界／回合識別\n13：Reset 換角色後取得新控制會話，移動成功\n14：沒有 Observe 的 PLAY 測試，清單 tick 0 →13\n15：TypeScript 測試確認 Nether 角色不畫入主世界'),
      ('result',7,'驗證結果\n\n十五項修正：通過對應回歸案例\n第05點排除，復活無裝備行為保留\n85 項 Python ＋ 2 項 RL 測試通過\n\n詳見 doc/bugfix-1005.md；完整請求與狀態留在本機')]
