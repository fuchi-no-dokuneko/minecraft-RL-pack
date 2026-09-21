# Patrol targets / 巡邏選敵 / 巡逻选敌

EN: Twelve native comparisons passed after fixing five differences. Ordinary hostile search now uses vanilla TargetPredicate, a16-block range and a4-block vertical search expansion. Team and invisible-target rules apply; retained targets beyond16blocks are released. Human S keeps its real player physics and combat.

繁體：修正五項差異後，十二項原生對照通過。一般敵對搜尋改用原版TargetPredicate、16格距離及垂直4格搜尋，遵守隊伍與隱身條件；超過16格釋放目標。S仍使用真實玩家物理及戰鬥。

简体：修复五项差异后，十二项原生对照通过。普通敌对搜索改用原版TargetPredicate、16格距离及垂直4格搜索，遵守队伍及隐身条件；超过16格释放目标。S仍使用真实玩家物理及战斗。

EN: The opt-in probe runs an actual unspawned IronGolemEntity target selector in the same JVM. Cases: four R species, diagonal distance, vertical separation, invisibility, allied team, retained distant target, player revenge, creeper revenge and a pig. Each final selection follows100 selector cycles. This tests selection results, not exact acquisition latency. Village reputation and universal anger remain unqualified.

繁體：選配探針於同JVM執行未生成的原版鐵巨人選敵器，測四物種、斜距、高度、隱身、同隊、遠距保留、玩家反擊、苦力怕反擊及豬；每例100次後比較結果，未宣稱取得目標的延遲相等。村民聲望及全域憤怒仍未驗收。

简体：选配探针于同JVM执行未生成的原版铁傀儡选敌器，测四物种、斜距、高度、隐身、同队、远距保留、玩家反击、苦力怕反击和猪；每例100次后比较结果，未宣称取得目标的延迟相等。村民声望及全域愤怒仍未验收。

EN: Native dispensers equipped R/S with an iron chestplate in slot38, armor6. Both lost0.7800006866 health to the same unarmed player attack. The native GUI and RGB show S wearing it. Automatic armor choice is not a requirement.

繁體：原版發射器為R/S穿上38槽鐵胸甲、防禦6；相同徒手攻擊各扣0.7800006866生命。GUI及RGB可見S穿甲；自動選甲並非需求。

简体：原版发射器为R/S穿上38槽铁胸甲、防御6；相同徒手攻击各扣0.7800006866生命。GUI及RGB可见S穿甲；自动选甲并非需求。

EN / 繁 / 简: Reproduce / 重現 / 复现: build module02; stop A; run `03-control-platform/src/test/live_patrol_reference.py`. Run `live_patrol_armor.py` with B. Evidence: `fan-out/mc124-patrol-{before,after}/`, `patrol-armor-result.json`, `patrol-armor-view.json`, `mc124-armor-native.png`.
