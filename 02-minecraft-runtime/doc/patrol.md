# Patrol / 巡邏 / 巡逻

EN: R configures S waypoints, dwell and looping. Real player input follows an unspawned vanilla navigator; its water state mirrors the player. Blocked routes remain queryable. Combat interrupts patrol and returns to its saved waypoint. Native melee, bow and crossbow share player ammunition, durability, range and visibility rules. TNT is restricted to R.

繁體：R設定S路點、停留與循環。未生成的原版尋路器同步玩家水域狀態，實際玩家輸入移動；受阻保留路線。戰鬥後返回原路點。近戰、弓弩沿用玩家彈藥、耐久、距離與視線。TNT限R。

简体：R设置S路点、停留与循环。未生成的原版寻路器同步玩家水域状态，实际玩家输入移动；受阻保留路线。战斗后返回原路点。近战、弓弩沿用玩家弹药、耐久、距离与视线。TNT限R。

EN: Tests in `03-control-platform/src/test`: `live_patrol.py`, `live_patrol_combat.py`, `live_patrol_revenge.py`, `live_patrol_ranged.py` (SPRINT/FROZEN), `compare_patrol_ranged.py`, `live_patrol_water.py`. Results under `fan-out`: `patrol-{native,combat,revenge}.json`, `patrol-ranged-{sprint,frozen}-result.json`, `patrol-ranged-parity.json`, `patrol-water-result.json`, `system-replay/result.json`.

EN: Bow fired/hit at 246/250; crossbow 287/289; each consumed one arrow. Water route completed at 101. Three 1000-tick PLAY/SPRINT traces matched. `06-camera-runtime/src/test/live_patrol_archery_view.py` captured aiming/hits; `patrol-archery-view.json` links inspected images. Failures remain in `mc111-{ranged,water,water-planner,camera}-before`.

繁體：弓246/250、弩287/289發射命中，各耗一箭；水路101完成；三次千tick重播一致。原生GUI已檢視，原失敗保留。十二項選敵及裝甲另見patrol-targets.md；村民聲望與憤怒未驗收。

简体：弓246/250、弩287/289发射命中，各耗一箭；水路101完成；三次千tick重播一致。原生GUI已检查，原失败保留。十二项选敌及装甲另见patrol-targets.md；村民声望及愤怒未验收。

EN: Requirement 28 remains PARTIAL: village reputation and universal anger remain unqualified. Twelve target cases and native armor passed; see [targets](patrol-targets.md).
