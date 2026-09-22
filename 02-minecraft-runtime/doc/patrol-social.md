# Native targeting / 原版選敵 / 原版选敌

EN: Human S delegates target selection to the installed version's IronGolem goals
and anger rules. The decision object is never spawned or physically ticked; the
actual actor remains a server player. It follows the player's position, attacker
and team. Patrol saves anger duration and target identity, including dimension.

繁體：人類S使用本遊戲版本鐵巨人的選敵目標與憤怒規則。決策物件不生成、不做
物理更新；角色仍是服務端玩家，決策跟隨其位置、受擊及隊伍。巡邏保存憤怒
時間、目標身份及其維度。

简体：人类S使用当前版本铁巨人的选敌和愤怒规则。决策对象不生成、不进行
物理更新；角色仍是服务端玩家，决策跟随其位置、受击和队伍。巡逻保存愤怒
时间、目标身份及维度。

```bash
03-control-platform/.local-tool-app/venv/bin/python \
  03-control-platform/src/test/live_patrol_social.py
```

EN: Eighteen native paired cases passed: four R species, distance/visibility/team,
retained targets, retaliation, animals, villager reputation -95/-100, directed and
universal anger, expiry and player-death forgiveness. The reference is a native
IronGolem. Random anger duration is recorded, not required to equal an independently
seeded reference. Evidence: `fan-out/patrol-social/patrol-reference-result.json`.
The probe temporarily replaces world B and restores it afterward.

繁體：十八項原生對照通過：四種R怪物、距離／可見性／隊伍、目標保留、反擊、
動物、村民聲望-95/-100、指定及群體憤怒、到期與玩家死亡寬恕。對照為原版
鐵巨人；記錄隨機憤怒時間，不要求獨立亂數源的時長相等。探針暫替B後恢復。

简体：十八项原生对照通过，覆盖物种、距离、可见性、队伍、反击、声望、
指定及群体愤怒、到期和死亡宽恕。随机愤怒时间保留实测值，不要求独立种子
产生相同随机时长。探针暂替B后恢复。

EN: Native route/dwell/quota, sword combat/return and player-retaliation regression
tests also passed; logs are linked in `fan-out/mc148-patrol-regression.json`.

繁體：原生路線／停留／配額、持劍戰鬥／返回及受玩家攻擊反擊回歸亦通過。

简体：原生路线／停留／配额、持剑战斗／返回及受玩家攻击反击回归也通过。
