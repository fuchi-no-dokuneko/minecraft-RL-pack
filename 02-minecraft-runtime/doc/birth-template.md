# Birth templates / 出生模板 / 出生模板

EN: Requirement 19.1–19.3 passed. MC092 samples 100 births: 50 human R and 50 human S, each costing 10. Every sampled body value belongs to its configured pool. Native survival abilities, movement speeds, inventory layout, hunger and life index match the common initial player template. Two additional same-episode births have separate identities.

繁體：19.1–19.3通過。MC092抽樣100次出生，R／S各50、每次成本10；身體值皆屬候選池。原生生存能力、速度、背包配置、飢餓與生命次數符合共同初始玩家模板；另兩次同回合出生的身份獨立。

简体：100次出生中R／S各50，每次成本10；身材值、原生能力及初始状态符合模板，同回合出生身份独立。

EN: BIRTH now records `initial_advancements` from the native tracker before the newborn's first simulation update. All 102 records are empty. Subsequent plains-exploration and crafting-table recipe progress matches the reference player. A parent's acquired crafting-table advancement and inventory do not transfer to either newborn type.

繁體：BIRTH事件在新生角色首次更新前讀取原生成就，102筆初值皆空白。後續平原探索及工作台配方進度等於原生對照；父代背包與已取得成就不轉移。

简体：出生事件保存首次更新前的原生成就，102笔初值为空。后续原版自动进度与对照相等，父代背包及成就不转移。

EN: Three retries commit one birth; insufficient balance leaves tick, actors and transactions unchanged. Shared-position batch reservation and blocked-position rollback also pass. The native GUI birth flow is recorded in camera/economy.md. This qualifies birth/template semantics; the complete vanilla capability matrix remains requirement 27.

繁體：三次重送只提交一次；餘額不足時tick、角色與交易不變。批次位置保留、受阻拒絕及原生GUI另有證據；完整原版能力矩陣仍屬第27項。

简体：重送、资源不足、位置受阻及原生GUI案例通过；完整原版能力矩阵仍由第27项验收。

EN / 繁 / 简: Run / 執行 / 执行:
`03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_birth_templates.py`

EN / 繁 / 简: Evidence / 證據 / 证据: `fan-out/birth-template-result.json`, `birth-template-trace.jsonl`, `birth-transaction-result.json`, `economy-atomic.json`, `native-economy-result.json`. Earlier post-tick empty-progress assumption / 先前tick後空進度假設 / 先前tick后空进度假设: `birth-template-post-tick-progress/`.
