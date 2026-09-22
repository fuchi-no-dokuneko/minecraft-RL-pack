# Timed abilities / 逐tick能力 / 逐tick能力

EN: MC164 passes bow, melee, shield and mining comparisons in SPRINT and
20-TPS stepping: eight cases, 50 ticks each, plus initial snapshots. All 408
selected snapshots match between an ordinary ServerPlayerEntity and Human R/S.
The comparison includes inventory/components, health, experience, item-use
timers, target health and the mined block.

繁體：MC164射箭、近戰、盾牌及挖掘於SPRINT與20TPS步進通過，共八組各50tick，
另含初始狀態。普通ServerPlayerEntity與人類R／S的408筆選定快照相等，
包括背包元件、生命、經驗、使用物品計時、目標生命及挖掘方塊。

简体：MC164射箭、近战、盾牌及挖掘在SPRINT与20TPS步进通过，共八组各50tick，
另含初始状态。普通ServerPlayerEntity与人类R／S的408笔选定快照相等，
包括背包组件、生命、经验、使用物品计时、目标生命及挖掘方块。

```bash
02-minecraft-runtime/build.sh remapProbeJar
03-control-platform/.local-tool-app/venv/bin/python \
  03-control-platform/src/test/live_player_timed_reference.py
```

EN: The probe isolates Human S's decision controller and sends the same
scripted player inputs. Production S control is unchanged. Projectile, block
loot and item-velocity random inputs are aligned; native damage, mining,
drop and pickup implementations execute normally. Targets have 100 health
to separate combat from random death loot. This does not compare client
packet timing; native client movement has its own paired fixture.

繁體：探針隔離S的決策器並提供相同玩家輸入，正式S控制規則未變。投射物、
方塊掉落及物品速度亂數對齊，傷害、挖掘、掉落及拾取均使用原版實作。
靶生命100，避免死亡隨機掉落混入戰鬥比較；客戶端封包時序不在此組範圍，
原版客戶端移動另有對照。

简体：探针隔离S的决策器并提供相同玩家输入，正式S控制规则未变。投射物、
方块掉落及物品速度随机数对齐，伤害、挖掘、掉落及拾取均使用原版实现。
靶生命100，避免死亡随机掉落混入战斗比较；客户端封包时序不在此组范围，
原版客户端移动另有对照。

EN: Evidence: `fan-out/player-timed-reference/` contains launch, result, trace
and events. Earlier differences remain in `mc164-first-difference`,
`mc164-second-difference`, `mc164-third-difference`, `mc164-mining-difference`.

繁體：上述目錄保存啟動、結果、逐tick軌跡及事件；原差異按階段保留。

简体：上述目录保存启动、结果、逐tick轨迹及事件；原差异按阶段保留。
