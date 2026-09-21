# Actor recipes / 角色配方 / 角色配方

EN: Human R exposes unlocked crafting recipes in `player_screen.recipes`.
Native inventory and grid matching determine `craftable`; the native recipe
book controls unlocks. The TNT cannon unlocks after acquiring its materials.
`player_interact` with `operation_id=fill_recipe`, `recipe_id`, `craft_all`
and current `sync_id` fills the real 2×2 or crafting-table grid. Taking the
output remains a native slot action. Unknown, locked, missing-material and
full-return-capacity requests fail before stepping. [Furnace recipes](furnaces.md)
also use native handlers; the complete vanilla recipe-book widget remains open.

繁體：`player_screen.recipes`列出人類R已解鎖的合成配方；原版背包與格子比對
決定材料是否足夠，解鎖由原版配方書持有。取得材料後解鎖TNT炮。
`fill_recipe`使用配方ID、全量旗標及目前容器識別填入真實2×2或工作台格子；
取出成品仍用原版槽位動作。未知、未解鎖、缺料及材料回存容量不足在步進前拒絕。
熔爐配方亦使用原生處理器；完整原版配方書元件尚未完成。

简体：`player_screen.recipes`列出人类R已解锁的合成配方；原版背包与格子匹配
决定材料是否足够，解锁由原版配方书持有。取得材料后解锁TNT炮。
`fill_recipe`使用配方ID、全量标志及当前容器标识填入真实2×2或工作台格子；
取出成品仍用原版槽位动作。未知、未解锁、缺料及材料回存容量不足在步进前拒绝。
熔炉配方亦使用原生处理器；完整原版配方书组件尚未完成。

```bash
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_recipes.py
```

EN: Evidence: `fan-out/recipes-native-result.json`, full inputs and results in
`recipes-native-trace.json`. Single/all planks, cannon, same-request retries
and unknown/locked/missing-material rejections use a live Fabric world.
Crafting-table/size/stale-screen and full-return-capacity tests also pass:
`fan-out/recipe-table-result.json`, `recipe-capacity-result.json`. Reload
and the full player ability matrix remain separate qualification.

繁體：證據為上述結果及完整請求軌跡；實機測單次與全量木板、炮、重送與三類拒絕。
工作台、尺寸、過期容器及滿背包回存通過；重載及完整玩家矩陣另驗。

简体：证据为上述结果及完整请求轨迹；实机测单次与全量木板、炮、重送与三类拒绝。
工作台、尺寸、过期容器及满背包回存通过；重载及完整玩家矩阵另验。
