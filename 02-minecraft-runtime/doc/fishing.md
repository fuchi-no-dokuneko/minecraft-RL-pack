# Native fishing / 原生釣魚 / 原生钓鱼

EN: Human R casts and reels through `player_interact.use_item` with a fishing
rod in the selected slot. Vanilla FishingRodItem and FishingBobberEntity own
flight, water checks, waiting, bites, loot and durability. No replacement
fishing simulator is used. `body.fishing` exposes bobber identity, position,
open-water status and native wait/travel/hook counters; it disappears on reel.

繁體：人類R選中釣竿槽位後，經`player_interact.use_item`拋竿或收竿。飛行、水域、
等待、咬鉤、掉落及耐久均由原版釣竿與浮標處理。`body.fishing`提供浮標身份、
位置、開放水域及原版等待、接近、咬鉤計數，收竿後移除。

简体：人类R选中钓竿槽位后，经`player_interact.use_item`抛竿或收竿。飞行、水域、
等待、咬钩、掉落及耐久均由原版钓竿与浮标处理。`body.fishing`提供浮标身份、
位置、开放水域及原版等待、接近、咬钩计数，收竿后移除。

```bash
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_player_fishing.py
```

EN: The native case observes a bite in open water, reels once and collects one
loot item with one rod-durability loss. Three identical cast requests and three
identical reel requests each submit once. Frozen wall-clock waits preserve the
bobber and world tick. The initial smaller pool placed
the float near its far bank; the open-water assertion failed and is retained.

繁體：原生案例在開放水域咬鉤後收竿，取得一件掉落及一點釣竿損耗；三次拋竿
與三次收竿重送各只提交一次。牆鐘等待時浮標及tick不變。
初次小水池落點靠近遠岸，開放水域斷言失敗的證據已保留。

简体：原生案例在开放水域咬钩后收竿，取得一件掉落及一点钓竿损耗；三次抛竿
与三次收竿重发各只提交一次。墙钟等待时浮标及tick不变。
初次小水池落点靠近远岸，开放水域断言失败的证据已保留。

EN: Evidence: `fan-out/player-fishing-result.json`, `player-fishing-trace.json`
and `player-fishing-shore/`. Fishing replay equivalence, native client-player
comparison, enchantments, entity hooking and persistence remain pending.
Vanilla bobber motion also uses UUID/world-time seeded randomness; do not infer
replay qualification from this single functional case.

繁體：上述結果、請求及岸邊失敗證據可重現；釣魚重播、真人玩家對照、附魔、
勾實體及持久化待驗。原版浮標另使用UUID與世界時間亂數，單次成功不代表重播通過。

简体：上述结果、请求及岸边失败证据可重现；钓鱼重播、真人玩家对照、附魔、
钩实体及持久化待验。原版浮标另使用UUID与世界时间随机数，单次成功不代表重播通过。
