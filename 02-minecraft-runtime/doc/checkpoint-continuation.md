# AI continuation / AI續跑 / AI续跑

EN: Equal snapshots at reload did not guarantee equal future behavior. A witch lost its attack timer; a moving zombie lost navigation state; a lit creeper lost fuse progress. The checkpoint now saves entity RNG and its Gaussian cache, active goals, goal scalar timers and entity targets, navigation paths, movement/look/jump/body controls, and creeper fuse state. Restore resolves goal targets after all actors exist, without restarting goals.

繁體：重載快照相同不代表後續行為相同。女巫攻擊倒數、殭屍導航及苦力怕引信曾遺失。現保存原生亂數、目標與技能計時、路徑、移動控制及引信；全部角色建立後才解析目標，不重新啟動技能目標。

简体：重载快照相同不代表后续行为相同。女巫攻击倒数、僵尸导航及苦力怕引信曾丢失。现保存原生随机源、目标与计时、路径、移动控制及引信；角色全部建立后解析目标，不重新启动技能目标。

EN: The native regression compares uninterrupted 100 ticks against the same seed/actions with a clean restart at tick T. It checks the replay prefix, exact reload state, future positions within 0.000001 blocks, health, skills, death records and combat events. Separate episodes allocate different death IDs; trajectory comparison maps those IDs to actor/life/death tick. The immediate reload comparison retains exact IDs. Cases exercise witch potion hits, zombie melee, skeleton arrows and creeper explosions, including a tick80 restart while the fuse runs.

繁體：測試比較不中斷100 tick與中途重啟，包括前段、重載及後續狀態。跨回合死亡ID按角色、生命次數及死亡tick映射；重載當刻仍要求ID相同。覆蓋投藥、近戰、箭矢及點火期間續跑。

简体：测试比较连续100 tick与中途重启，核对前段、重载及后续状态。跨回合死亡ID映射到角色、生命次数和死亡tick；重载当刻要求ID相同。覆盖投药、近战、箭矢和点火期间续跑。

EN: Adapters are tied to Minecraft 1.21.1 and its locked mappings. Unknown goal/control layouts fail explicitly. These cases do not certify all vanilla internals, mounts, dimensions or checkpoint migration across versions. Reset, clean reload, process-loss recovery and full training-session recovery remain separate qualifications; see [checkpoint](checkpoint.md).

繁體：適配器綁定鎖定版本；未知欄位結構明確失敗。上述案例不證明全部原版暫態、騎乘、維度或跨版本檢查點相容。

简体：适配器绑定锁定版本；未知字段结构明确失败。上述案例不证明全部原版暂态、骑乘、维度或跨版本检查点兼容。
