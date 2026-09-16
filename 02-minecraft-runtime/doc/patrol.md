# Patrol / 巡邏 / 巡逻

EN: Human R submits `set_patrol` with `human_s_uuid`, Vec3 `waypoints`, `dwell_ticks` and `loop`. Human S snapshots expose PATROL/DWELL/COMBAT/RETURN, current point, source, target and path status. Ordinary hostile selection uses the 1.21.1 iron-golem monster predicate, excluding creepers; recent attackers trigger retaliation. Melee calls the same native player attack, range, sight and cooldown rules. TNT remains restricted to human R.

繁體：人類R提交巡邏動作、S身份、路點、停留tick及循環旗標。S快照提供四種狀態、路點、設定者、敵人及路徑結果。一般敵人使用原版鐵巨人怪物篩選並排除苦力怕；受擊後反擊。近戰沿用玩家攻擊、距離、視線及冷卻，TNT仍限人類R。

简体：人类R提交巡逻动作、S身份、路点、停留tick及循环标志。S快照提供四种状态、路点、设置者、敌人及路径结果。普通敌人使用原版铁傀儡怪物筛选并排除苦力怕；受击后反击。近战沿用玩家攻击、距离、视线及冷却，TNT仍限人类R。

EN: An unspawned vanilla land navigator plans paths; real player inputs perform movement. The node evaluator includes the world border. An unreachable path returns PATH_BLOCKED while preserving the route. Evidence: `fan-out/patrol-native.json`, `patrol-combat.json`, `patrol-revenge.json`. Native sword pickup, combat return, retaliation, 20-tick dwell and player tick quota passed. Village reputation/anger parity, swimming, ranged weapon AI, initial patrol baselines, persistence and automatic armor selection remain incomplete.

繁體：未加入世界的原版陸地尋路器提供路徑，移動由真實玩家輸入執行；節點計算納入世界邊界。受阻時保留路線。上述證據涵蓋拾劍、戰後返回、反擊、20tick停留及玩家更新配額。村莊聲望與憤怒對照、游泳、遠程武器AI、初始路線基準、持久化及自動選甲未完成。

简体：未加入世界的原版陆地寻路器提供路径，移动由真实玩家输入执行；节点计算纳入世界边界。受阻时保留路线。上述证据涵盖拾剑、战后返回、反击、20tick停留及玩家更新配额。村庄声望与愤怒对照、游泳、远程武器AI、初始路线基准、持久化及自动选甲未完成。
