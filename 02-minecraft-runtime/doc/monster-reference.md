# Native reference / 原版對照 / 原版对照

EN: MC158 passes eight native cases: Skeleton, Zombie, Witch and Creeper each
have movement/equipment/effects and attack traces. Each pair contains 100
ticks, with zero differences in selected health, armor, equipment, effects,
position, velocity, projectiles and target health. Positions use 0.000001-block
precision. Both sides use actual Minecraft entities; no simulation is mocked.

繁體：MC158八組原生案例通過：骷髏、殭屍、女巫、苦力怕各測移動／裝備／效果
與攻擊。每對100 tick，選定生命、防禦、裝備、效果、位置、速度、投射物及
目標生命全部相等；位置精度為0.000001格。兩邊均使用真實Minecraft實體。

简体：MC158八组原生案例通过：骷髅、僵尸、女巫、苦力怕各测移动／装备／效果
与攻击。每对100 tick，选定生命、防御、装备、效果、位置、速度、投射物及
目标生命全部相等；位置精度为0.000001格。两边均使用真实Minecraft实体。

```bash
02-minecraft-runtime/build.sh build
03-control-platform/.local-tool-app/venv/bin/python \
  03-control-platform/src/test/live_monster_reference.py
```

EN: The runner replaces B temporarily, then restores it; A stays independent.
Reference entities are absent from the Actor index. Initial NBT, head rotation,
AI phase and entity/projectile random seeds are aligned. Midnight excludes the
intentional R sunlight difference; training potions, drops and night bonuses
are disabled. Persistent fixture entities do not qualify natural despawning.

繁體：執行器暫時替換B並於結束恢復；A獨立運行。參考實體不在Actor索引。
初始NBT、頭部朝向、AI階段及實體／投射物種子一致。午夜排除R陽光免傷差異，
訓練藥水、掉落、夜間增益關閉；持久化測試實體不代表自然消失已驗證。

简体：执行器暂时替换B并于结束恢复；A独立运行。参考实体不在Actor索引。
初始NBT、头部朝向、AI阶段及实体／投射物种子一致。午夜排除R阳光免伤差异，
训练药水、掉落、夜间增益关闭；持久化测试实体不代表自然消失已验证。

EN: Local evidence: `fan-out/monster-reference/` includes commands, initial
states, paired JSONL traces and results. Earlier fixture failures remain under
`fan-out/mc158-*`; they are not counted as successful executions.

繁體：本機證據含指令、初始狀態、逐tick JSONL及結果；早期失敗條件另存，未計通過。

简体：本机证据含指令、初始状态、逐tick JSONL及结果；早期失败条件另存，未计通过。
