# Native abilities / 原版能力 / 原版能力

EN: MC163 passes 13 cases comparing an ordinary ServerPlayerEntity with
Human R/S in the same native server, survival mode and permissions. Selected
inventory, components, health, attributes, experience and operation results agree.

繁體：MC163通過13組對照，在同一原生伺服器、生存模式及權限下比較普通
ServerPlayerEntity與人類R／S。選定背包、元件、生命、屬性、經驗及操作結果相等。

简体：MC163通过13组对照，在同一原生服务器、生存模式及权限下比较普通
ServerPlayerEntity与人类R／S。选定背包、组件、生命、属性、经验及操作结果相等。

| Cases / 案例 | Checked / 核對 / 核对 |
|---|---|
| Place, break, lever / 挖放拉桿 / 挖放拉杆 | block, item count / 方塊及數量 / 方块及数量 |
| Armor, effects / 防具效果 | health, durability, poison / 生命耐久中毒 |
| Boat, sleep / 乘坐睡眠 | mount, dismount, wake / 上下船及醒來 / 上下船及醒来 |
| Dimension, respawn / 維度重生 / 维度重生 | Nether, life, advancement / 地獄生命成就 / 地狱生命成就 |
| Enchant, trade / 附魔交易 | level, lapis, components, uses / 等級青金石元件次數 / 等级青金石组件次数 |
| Fishing, brewing / 釣魚釀造 / 钓鱼酿造 | cast/reel, recipe, transfer / 拋收竿配方轉移 / 抛收竿配方转移 |

```bash
02-minecraft-runtime/build.sh remapProbeJar
03-control-platform/.local-tool-app/venv/bin/python \
  03-control-platform/src/test/live_player_native_reference.py
```

EN: This fixture tests shared player services at a management boundary;
Human S receives internal scripted input. Brewing directly invokes 401 native
block updates; world-clock brewing is verified separately by live_brewing.py.
Fishing checks hook creation/removal; live_player_fishing.py checks real catches.
Initial enchant seeds are aligned. B is restored after the runner exits.

繁體：夾具在管理邊界測試共用玩家服務，S使用內部腳本輸入。釀造直接執行401次
原生方塊更新，世界時鐘另由live_brewing.py驗證；釣竿生命週期與實際捕獲分開
測試，後者見live_player_fishing.py。初始附魔種子一致；結束後恢復B。

简体：夹具在管理边界测试共用玩家服务，S使用内部脚本输入。酿造直接执行401次
原生方块更新，世界时钟另由live_brewing.py验证；钓竿生命周期与实际捕获分开
测试，后者见live_player_fishing.py。初始附魔种子一致；结束后恢复B。

EN: Evidence: fan-out/player-native-reference. Earlier fixture failures remain
in mc163-damage-fixture, mc163-sleep-fixture and mc163-remaining-fixtures.

繁體：上述證據包含實際結果；原傷害、睡眠與交易夾具失敗另存。

简体：上述证据包含实际结果；原伤害、睡眠与交易夹具失败另存。
