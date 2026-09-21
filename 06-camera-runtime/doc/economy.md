# Native economy / 原生經濟操作 / 原生经济操作

EN: F6 selects human R. Right-click the birth or purchasing block to open a native Minecraft screen. Birth shows the fixed cost; purchasing accepts only the soul amount and previews the applicable bucket. Click once, then F7 in FROZEN; PLAY submits directly. Rules, balances and results come from the shared server services.

繁體：F6接管人類R，右鍵繁殖或購買方塊。原生Minecraft畫面顯示固定出生成本；購買只輸入靈魂石數量並顯示適用bucket。FROZEN點擊後按F7，PLAY直接提交；規則、餘額與結果均取自共用伺服器服務。

简体：F6接管人类R，右键繁殖或购买方块。原生画面显示出生成本；购买只输入灵魂石数量。冻结时点击后按F7，PLAY直接提交，共用服务器规则。

EN: MC090 GUI passed one birth costing 10 despite three pre-Step clicks; purchases of 15/25 selected iron/diamond and preserved damage/enchantments. NO_BUCKET and INSUFFICIENT_RESOURCE left state unchanged. Reset retained the baseline actor lease, closed the old screen and discarded its queued purchase; F7 then advanced one neutral tick.

繁體：MC090鍵鼠驗證三次點擊只出生一人、扣10粒；投入15／25選鐵／鑽石，耐久及附魔保留。無bucket及餘額不足時不扣款。Reset保留基準角色會話、關閉舊畫面並清除待購買操作，F7繼續一個neutral tick。

简体：键鼠出生、15／25粒购买、物品组件及拒绝案例通过。Reset保留有效角色会话并清除旧操作；跨程序或角色不再存在时不保留角色控制。

EN: Requirement 20.1–20.3 also use the native API's 15/20/25 thresholds, three identical request retries and full-inventory rollback. Birth's full player-template qualification remains separate. Reset failure before the control fix is preserved.

繁體：20.1–20.3另有原生API的15／20／25門檻、三次同請求重送及滿背包拒絕證據；繁殖的完整玩家模板驗收另計，修正前Reset失敗保留。

简体：20.1–20.3另有门槛、重送与背包满额拒绝证据；完整玩家模板另行验收，修正前失败已保留。

EN / 繁 / 简: Run / 執行 / 执行:
`PYTHONPATH=03-control-platform/src/test 06-camera-runtime/.local-tool-app/venv/bin/python 06-camera-runtime/src/test/live_native_economy.py`

EN / 繁 / 简: Evidence / 證據 / 证据: `fan-out/native-economy-result.json`, `native-economy-states.json`, `native-economy-birth.png`, `native-economy-purchase.png`, `purchase-native.json`, `native-economy-reset-before-fix/`.
