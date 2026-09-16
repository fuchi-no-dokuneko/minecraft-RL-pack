# Actor replay / 角色重放 / 角色重放

EN: Native replay exposed two independent causes. MobEntity alternates goal discovery by age plus the transient network entity ID; recreating an Actor could change its decisions. ActorAiPhase uses stable logical identity for that parity, retaining the vanilla cadence. Untracked mobs keep the vanilla ID rule.

繁體：原生重放找到兩項原因。MobEntity按年齡加網絡實體ID的奇偶搜尋目標，角色重建會改變決策。ActorAiPhase改以邏輯身份決定奇偶，保留原版頻率；未登記生物不受影響。

简体：原版目标搜索依赖年龄与网络实体ID奇偶，重建会改变决策。ActorAiPhase采用稳定逻辑身份，保留频率；未登记生物不变。

EN: The second drift began after an arrow hit. Actor projectiles now initialize their native RNG once when an owner is assigned, from a separate episode-seeded stream per actor and life. Native scatter, damage and physics remain active; the stream resets with the episode. This does not qualify restart persistence or every vanilla random source.

繁體：另一項差異始於箭矢命中。角色投射物首次設定擁有者時，從回合種子及角色生命所屬獨立亂數序列初始化原版RNG。散布、傷害與物理仍由原版處理，Reset清空序列；未宣稱重啟持久化或全部原版亂數已覆蓋。

简体：箭矢命中后的漂移通过按回合、角色及生命初始化投射物RNG修正。原版散布、伤害及物理保留，Reset重置序列；重启持久化及全部原版随机源未验收。

EN: `live_builtin_replay.py` compares three 100-tick native runs, including actor positions, velocities, health, potion stock, throw/impact ticks and summons. An intervening public CloneHuman changes allocation parity before Reset. The comparison uses 0.000001-block tolerance. Raw traces and failures are retained under `fan-out/builtin-replay*`. Native IDs 85/94/103 passed: normal 20 TPS stepping and SPRINT matched. This is a bounded replay check; full C4 and 1,000-tick whole-system equivalence remain open.

繁體：腳本比較三次100tick角色狀態與事件，以公開CloneHuman改變下一次實體ID奇偶，再Reset重放，位置容差0.000001格。實體85/94/103在普通步進及SPRINT一致；原失敗保留；完整C4及全系統千tick對照仍待完成。

简体：三次100tick比较角色状态与事件，CloneHuman改变分配奇偶，位置容差0.000001格，普通步进与SPRINT一致；完整C4及全系统千tick对照仍待完成。
