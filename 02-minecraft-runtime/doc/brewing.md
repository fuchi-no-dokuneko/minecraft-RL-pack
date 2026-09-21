# Brewing / 釀造 / 酿造

EN: Clean restart at 200 ticks remaining preserves items and fuel; the cycle resumes and completes.

繁體：剩餘200tick時重啟保留材料及燃料，接續完成。

简体：剩余200tick时重启保留材料及燃料，接续完成。

EN: Player containers expose native BrewingStandScreenHandler fuel and remaining brew ticks. Existing slot actions load ingredients and retrieve results; vanilla owns recipes, costs and progress. The native camera uses Minecraft's brewing texture, fuel bar, bubbles and progress arrow. No extra recipe panel is shown.

繁體：玩家容器提供原生釀造台燃料與剩餘tick，既有槽位操作放入材料及取出成品；配方、扣量與進度由原版處理。原生鏡頭顯示遊戲貼圖、燃料、氣泡及箭頭。

简体：原生釀造台沿用槽位操作、配方及成本；快照与GUI显示燃料和进度，隐藏不适用的配方栏。

EN: Three water bottles become awkward potions, healing potions, then splash healing potions. Each cycle takes 400 ticks; one blaze powder supplies 20 cycles and three cycles leave 17. Paced Step and SPRINT match. Frozen observations, no-fuel waiting, retry-safe retrieval and Reset pass. Native mouse input opens the stand, inserts five stacks and retrieves three bottles; screenshots were inspected. Enchanting is covered in [enchanting.md](enchanting.md). Full player requirement 27 remains partial.

繁體：三瓶水依次釀成基礎、治療及飛濺治療藥水，每次400tick；一粒烈焰粉提供20次，三次後餘17。步進與加速一致，凍結、無燃料等待、重送取物及重置通過；實際鍵鼠畫面已檢視。

简体：三瓶连续釀造、400tick边界、燃料、冻结、重送与重置通过；原生键鼠流程和截图已核对。完整玩家27仍未完成。

EN: The test exposed false OUT_OF_RANGE for hollow block outlines. Targeting now raycasts actual shape boxes. Brewing stands, furnaces, enchanting tables and chests pass visible, obstructed and distance checks. Original failure: fan-out/brewing-outline-before/.

繁體：釀造台空心外框曾誤報距離錯誤；改為實際形狀方盒射線。四種容器的可見、遮擋及距離案例通過。

简体：空心外框错误已修复；四种容器可见、遮挡及距离案例通过，原始失败证据保留。

EN: Reproduce module 03 live_brewing.py, live_block_outline.py and live_brewing_reload.py; module 06 native_brewing_fixture.py then live_native_brewing.py. Use module Python and test import paths. Root fan-out stores brewing-result.json, block-outline-result.json, brewing-reload-result.json and native-brewing-result.json; the GUI record links images.

繁體：上述程式使用所屬模組Python及測試路徑，證據存根目錄fan-out，GUI紀錄連結圖像。

简体：上述程序使用所属Python及测试路径；结果保存于fan-out，GUI记录链接图像。
