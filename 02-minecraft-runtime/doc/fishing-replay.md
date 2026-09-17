# Fishing replay / 釣魚重播 / 钓鱼重播

EN: Three native runs now match: one paced run and two SPRINT runs. Each
casts, waits for an open-water bite, reels and collects loot. Bobber position,
rotation, age, counters and item components match; position tolerance is
0.000001 blocks. Entity IDs and episode IDs are excluded from game-state
comparison and retained in the request trace. This is a bounded fishing case.

繁體：一次定速與兩次SPRINT原生測試相等，涵蓋拋竿、開放水域咬鉤、收竿及
拾取。浮標位置、朝向、年齡、計數及物品資料相等，位置容差為0.000001格。
實體與回合識別不作遊戲狀態比較，保留於請求軌跡；這是限定釣魚案例。

简体：一次定速与两次SPRINT原生测试相等，涵盖抛竿、开放水域咬钩、收竿及
拾取。浮标位置、朝向、年龄、计数及物品数据相等，位置容差为0.000001格。
实体与回合标识不作游戏状态比较，保留于请求轨迹；这是限定钓鱼案例。

EN: Before the fix, bite tick 302 had different bobber heights and different
loot across resets. Native velocity randomness used entity UUID/world time;
fishing loot used a world sequence. Registered Actors now use separate seeded
motion and loot streams per actor/life. Native physics, loot tables and rod
rules remain in use. Ordinary players keep the original random sources.

繁體：修正前tick302咬鉤時的浮標高度及重置後掉落不同；原版速度亂數使用
實體UUID與世界時間，掉落使用世界序列。已登記Actor改用各角色生命次數的
獨立位移與掉落種子流；保留原版物理、掉落表及釣竿規則。普通玩家使用原來源。

简体：修正前tick302咬钩时的浮标高度及重置后掉落不同；原版速度随机数使用
实体UUID与世界时间，掉落使用世界序列。已登记Actor改用各角色生命次数的
独立位移与掉落种子流；保留原版物理、掉落表及钓竿规则。普通玩家使用原来源。

```bash
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_fishing_replay.py
```

EN: Evidence: `fan-out/fishing-replay-result.json`, request trace and
`fishing-replay-unseeded/`. Enchantments, entity hooking, persistence and full
ordinary-player comparison remain pending.
繁體：上述結果、請求軌跡及修正前資料保存證據；附魔、勾實體、持久化及完整
真人玩家對照待驗。
简体：上述结果、请求轨迹及修正前数据保存证据；附魔、钩实体、持久化及完整
真人玩家对照待验。
