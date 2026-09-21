# Advancements / 成就結果 / 成就结果

EN: Requirement 31.1–31.3 passed native cases. Player A earns minecraft:story/root; B earns mc:soul_trade. Queries and reward events remain actor-specific. Human R/S queries work, and witch R receives ACTOR_KIND_UNSUPPORTED.

繁體：31.1–31.3原生案例通過。人物A取得原版根成就、B取得靈魂石交易成就；查詢及獎勵歸屬各自角色。人類R／S可查詢，女巫回傳ACTOR_KIND_UNSUPPORTED。

简体：原版及交易成就分别归属A／B，查询和奖励对应角色；人类R／S查询通过，女巫能力受限。

EN: Controller handoff preserves progress and rejects the old lease. Death/respawn preserves the logical actor's progress and does not repeat the five-XP reward. Reset clears the configured progress baseline. A template clone starts with no obtained criteria across all 1,401 advancement definitions, while its source retains both earned advancements.

繁體：交接保留進度並拒絕舊租約；死亡重生保留進度，五點經驗獎勵只發一次；Reset回復基準。模板複製角色的1,401項成就皆無已取得條件，來源角色仍保留兩個成就。

简体：交接、死亡重生与Reset符合进度规则，奖励不重复。复制角色的1,401项成就没有已取得条件，来源角色进度保留。

EN: Both newborn kinds have empty progress at the birth event. Native first-tick recipe/biome criteria then accrue normally and match reference players. Birth-time evidence and post-tick observations are separate; see [birth templates](birth-template.md). These tests cover the specified cases, not every vanilla advancement trigger.

繁體：兩種新生角色的出生事件進度皆空；首tick原版配方及生態域條件正常累積，與對照相等。出生初值與後續觀測分開保存；本驗收不宣稱測遍全部原版觸發器。

简体：出生初值为空，首tick自动进度与原生对照相等；初值及后续观察分开记录，不宣称已测试全部原版触发器。

EN / 繁 / 简: Run / 執行 / 执行:
`03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_advancements.py`
`03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_advancement_clones.py`

EN / 繁 / 简: Evidence / 證據 / 证据: `fan-out/advancements-native.json`, `mc092-advancements.log`, `advancement-clones-result.json`, `birth-template-result.json`.
