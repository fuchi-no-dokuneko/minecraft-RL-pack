# Night results / 夜間結果 / 夜间结果

EN: Requirement26.1–26.3 passes native sunlight/lava, stage/dawn, damage and
new-life cases. Damage tests use real mob AI, potion projectiles and Minecraft
collision. The paired runs share seed11, positions and impact ticks.

繁體：第26.1–26.3項通過原生陽光／熔岩、階數／黎明、傷害及新生命案例。
傷害測試使用真實怪物AI、藥水投射物與Minecraft碰撞；配對執行的seed11、
位置及命中tick相等。

简体：第26.1–26.3项通过原生阳光／熔岩、阶数／黎明、伤害及新生命案例。
伤害测试使用真实怪物AI、药水投射物与Minecraft碰撞；配对执行的seed11、
位置及命中tick相等。

| Source / 來源 / 来源 | Baseline / 基準 / 基准 | Bonus1 / 增量1 / 增量1 | tick |
|---|---:|---:|---:|
| Skeleton arrow / 骷髏箭矢 / 骷髅箭矢 | 2.5 | 3.5 | 18030 |
| Creeper blast / 苦力怕爆炸 / 苦力怕爆炸 | 34.31845093 | 35.31845093 | 18059 |

EN: Both paired runs are at night stage1, using damage modifiers0 and1;
health/armor modifiers are0 to isolate incoming damage. Neither measured
hit kills its target. An additional [5,1,1] case verifies a summoned skeleton
and revived creeper: health25/25, base health20, armor1 and damage bonus1;
their life indices are1 and2. Revival keeps empty equipment.

繁體：配對皆為夜間階數1，傷害增量分別0與1；生命／防禦增量設0以單獨
量測傷害，兩種命中皆未致死。另以[5,1,1]核對召喚骷髏與復活苦力怕：
生命25/25、基礎生命20、防禦1、傷害增量1，生命次數分別1與2；復活無裝備。

简体：配对皆为夜间阶数1，伤害增量分别0与1；生命／防御增量设0以单独
测量伤害，两种命中皆未致死。另以[5,1,1]核对召唤骷髅与复活苦力怕：
生命25/25、基础生命20、防御1、伤害增量1，生命次数分别1与2；复活无装备。

```bash
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_night_sources.py
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_night_life.py
```

EN: New evidence: `fan-out/night-sources-result.json`, `night-life-result.json`
and matching request traces. Earlier native evidence remains in
`night-attributes-result.json` (stages0/1/2/0 and health ratios),
`gameplay-refinement-20260917/lava-damage.log` (all four species), and
`builtin-seeded-regression-20260917/night-melee.log` (2.5→3.5).
These are game/API cases; no new GUI milestone is claimed.

繁體：上述新增結果、軌跡與先前階數、生命比例、四物種熔岩及近戰證據
共同覆蓋驗收；本次沒有新增GUI里程碑。

简体：上述新增结果、轨迹与先前阶数、生命比例、四物种熔岩及近战证据
共同覆盖验收；本次没有新增GUI里程碑。
