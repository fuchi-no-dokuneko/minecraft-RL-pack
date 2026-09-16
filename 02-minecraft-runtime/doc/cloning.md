# Human cloning / 人類複製 / 人类复制

EN: `CloneHuman` takes `source_actor_uuid` and a finite `position` (x/y/z), under the world's environment session. A human R or S source selects the same species. The shared `ActorFactory` creates a fresh survival player template, identity, inventory and advancement tracker; it does not copy the source's current inventory, health, achievements or birth attributes. The initial template currently uses vanilla defaults.

繁體：世界會話內呼叫CloneHuman，輸入來源角色及有限座標。人類R／S來源決定種類，由共用ActorFactory建立全新的生存玩家模板、身份、背包及成就；不複製來源現有物品、生命、成就或出生抽樣值。目前初始模板使用原版預設值。

简体：CloneHuman输入来源角色与有限坐标，在世界会话内建立同种类的新生存玩家。身份、背包与成就独立，不复制来源当前状态或出生抽样值；初始模板目前使用原版默认值。

EN: Shared standing-position validation runs before actor creation. Successful requests emit HUMAN_CLONED with CLONE_TEMPLATE provenance and request identity, separately from resource-paid births. Request retries use the existing operation result. The `clone` random stream is separate from economy, summon and drop streams and resets with the episode. `actor_clone_human` is generated from the shared capability catalog for MCP.

繁體：先檢查共用站立位置，再建立角色；事件帶CLONE_TEMPLATE來源及請求身份，與付費繁殖分開。重送使用原結果；clone亂數流與經濟、召喚、掉落分開，隨回合重置。MCP工具由共用能力表產生。

简体：先验证站立位置，事件标记模板复制来源与请求，和付费出生分开。重送复用结果，独立随机流随回合重置；MCP工具由共用能力表生成。

EN: Native R/S template isolation, changed source inventory/health/advancement, retries, blocked positions and Reset passed. HTTPS MCP schema, retries and environment-session rejection also passed. Evidence: `fan-out/clone-human-native.json`, `fan-out/mcp-clone-tool.json`.

繁體：R／S模板隔離、來源狀態改變、重送、受阻及Reset通過；MCP能力schema、重送與世界會話拒絕亦通過。

简体：R／S模板隔离、来源状态改变、重送、受阻及Reset通过；MCP能力schema与会话案例通过。
