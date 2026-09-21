# Enchanting / 附魔 / 附魔

EN: human_r uses player_interact screen_button with sync_id and button 0–2. Native EnchantmentScreenHandler owns offers, items, lapis and level costs. Validation rejects stale screens, invalid buttons, unsuitable items, range and resources before advancing. Snapshots expose experience and three offers; MCP and native mouse controls use the same handler.

繁體：人類R以screen_button、sync_id及0至2按鈕使用原生附魔桌。原生處理器持有選項、物品與成本；錯誤在推進前拒絕。快照提供經驗與選項，MCP及鍵鼠共用處理器。

简体：人类R使用原生附魔桌；快照含经验与选项，MCP及键鼠共用处理器，前置失败不推进。

EN: MC103 fixes a replay failure: shared world randomness yielded 57 versus 48 XP. Actor bottle amounts and post-enchantment seeds now use separate episode streams, preserving vanilla formulas. Ordinary players retain vanilla randomness. Three native SPRINT/paced/SPRINT resets now yield 55 XP, level five, then consume one level and one lapis. XP, next seed and Knockback I/Unbreaking I sword agree. Original failure: fan-out/mc102-enchant-before/.

繁體：MC103修正共用亂數令經驗重放57／48的問題；Actor經驗瓶及附魔種子使用獨立回合序列，保留原版公式。三次加速／步進／加速均55點、五級，扣一級及一粒青金石；種子及擊退I／耐久I鐵劍相等。原失敗已保留。

简体：Actor经验瓶与附魔种子改用独立回合序列；三次重放经验、成本、种子及物品相等，保留原版公式。

EN: Three retries commit once. Invalid, stale and insufficient-resource cases preserve state. Earlier clean restart retains XP/items and returns table contents to inventory. Native right-click, Shift-click, selection, frozen F7, retrieval and close were tested with inspected images. Full player requirement 27 remains partial.

繁體：重送只提交一次，拒絕不改狀態；既有重啟保留經驗物品。原生右鍵、材料移入、選項、凍結F7及取物關閉通過，圖像已檢視。第27項仍未全通過。

简体：重送、拒绝、重启及原生键鼠已有证据；第27项完整矩阵仍待验收。

EN: Reproduce module 03 live_enchanting.py/live_enchant_reload.py, module 05 live_enchant_tool.py, and module 06 native_enchant_fixture.py then live_native_enchanting.py. Use module Python/test paths. Root fan-out contains enchanting-result.json, enchant-reload-result.json, mcp-enchant-result.json, native-enchanting-result.json and mc103-validation.json.

繁體：上述模組Python及程式重現；根目錄fan-out保存結果與圖像路徑。

简体：使用上述模块Python与测试路径；根目录fan-out保存结果和图像路径。
