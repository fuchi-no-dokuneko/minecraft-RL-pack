# Identity / 身份 / 身份

EN: Requirement 03.1–03.3 passes. Four-species MCP revival retains actor_uuid, increments life_index from one to two and replaces entity_uuid. Native region queries find the living copy and no old corpse UUID. Equipment is empty under the user's amended rule. See module 05 doc/revival.md and fan-out/mcp-revive-tool-result.json; revive_tool_fixture.py checks the before/after identities.

繁體：03.1–03.3通過。四物種MCP復活保留角色身份、生命次數由一變二、實體UUID更新；原生查詢只見存活副本，舊屍體UUID不存在，裝備依修訂規則留空。

简体：四物种复活保留角色身份，生命次数加一，实体身份更新；原生查询确认旧实体移除，装备为空。

EN: MC092's birth-template-result.json records two same-episode human births for each R/S type with distinct actor UUIDs and individually queried advancement progress. The 102 native birth/template cases are described in birth-template.md; this does not claim every player ability has passed.

繁體：出生證據包含R／S各兩名同回合新生角色，UUID互異、成就分別查詢；102次出生模板詳見birth-template.md，完整玩家能力另行驗收。

简体：同回合新生R／S角色身份独立，进度按个体查询；出生模板共102次，完整玩家能力另验。

EN: A fresh native six-species test confirms skeleton, zombie, witch and creeper EntityTypes, with both humans using player. All six logical IDs and entity IDs are unique and life_index starts at one. SoulStone uses experience_orb; TNT uses tnt, verified in region-complete-result.json. Training potions reuse vanilla potion entities. The runtime registers no unrelated custom EntityTypes; species variants use attributes and tags.

繁體：新實測確認六角色原版類型映射，兩種人類皆為player，六個角色及實體身份互異、生命次數初值一。靈魂石及炮彈分別使用經驗球與TNT，藥水沿用原版投射物，沒有無關自訂實體登記。

简体：六角色原版类型与独立身份通过；灵魂石、炮弹与药水复用原版类型，变体使用属性及标签。

EN: Reproduce with module 03 Python: src/test/live_identity_types.py. New evidence: fan-out/identity-types-result.json and identity-types-trace.json. Revival and birth entries reuse verified native evidence rather than claiming new execution.

繁體：新類型測試以03模組Python重現；復活及出生引用既有原生證據，未宣稱本次重新執行。

简体：新类型测试使用03模块Python；复活和出生引用已有原生证据。
