# Potion dimensions / 藥水維度 / 药水维度

EN: Training potions now spawn in the caster's dimension. The impact uses the
projectile's world, even if its owner moves away. COMMAND filters living targets
by dimension and expires when a commanded actor changes dimension. Death records
retain dimension; REVIVE checks collision and recreates the actor there, with
the same logical identity and empty equipment. SUMMON searches legal positions
in three dimensions near the hit, including the correct height. Spawn-attempt
events include dimension and cannot charge the Overworld score region for a
Nether summon. Clean-load construction uses the projectile's saved dimension.

繁體：藥水在施法者所在維度生成，以投射物所在世界結算。指揮只影響同維度
目標，目標換維度時效果結束。死亡紀錄保存維度，復活於該處檢查碰撞並重建
相同邏輯身份、空裝備的角色。召喚搜尋命中附近三維合法位置及高度。
生成帳本包含維度，不把地獄召喚歸入主世界評分區；重載使用投射物保存的維度。

简体：药水按施法者维度生成，以投射物所在世界结算。指挥限制同维度，换维度
后结束。死亡记录保存维度；原位置检查碰撞并以相同逻辑身份、空装备复活。
召唤按命中点寻找三维合法站位；帐本区分维度，重载读取保存的投射物维度。

```bash
03-control-platform/.local-tool-app/venv/bin/python \
  03-control-platform/src/test/live_dimension_potions.py
```

EN: Five native cases passed: COMMAND, REVIVE, SUMMON, blocked revival and seeded
summon replay. Matching Overworld coordinates were unaffected. Projectiles hit
at tick 3, and successful summons used Nether y70. The launcher temporarily
replaces B and restores it afterward; A remains available. The original
two-block test walls admitted legal rooftop spawns; scarcity fixtures now seal
the entire radius while retaining exact slot and rejection assertions.

繁體：五個原生案例通過：指揮、復活、召喚、受阻復活與種子重播。主世界同座標
未受影響；命中tick3，召喚高度y70。測試暫替B後恢復，A保持可用。
舊兩格高牆的頂部仍可合法生成，缺額案例現封閉整個半徑並保留原斷言。

简体：五个原生案例通过，同坐标主世界不受影响；tick3命中，y70召唤。
测试暂替B后恢复。缺额夹具封闭完整半径，保留原有精确名额与拒绝断言。

EN / 繁 / 简: Evidence / 證據 / 证据: `fan-out/dimension-potions/`,
`fan-out/mc145-overworld-regressions/`; initial ledger defect / 初始帳本缺口 /
初始帐本缺口: `fan-out/mc145-potion-before-ledger/`.
