# Potion activation / 藥水激活 / 药水激活

EN: `SetFeature(training_potions, enabled)` updates
`training_potions_enabled` at the management boundary. Disabled worlds omit
`actor.cast_potion` from capabilities and reject new training throws with
FEATURE_DISABLED. Built-in witches use their vanilla outward potion attack.
Inventory, refill clocks and already launched projectiles retain their normal
world rules. Reactivation restores training throws.

繁體：訓練藥水開關在管理邊界生效；停用時移除投藥能力登記，新投藥回傳
FEATURE_DISABLED，內建女巫使用原版對外投藥。庫存、補給時計及已發射投射物
依既有世界規則保留；重新啟用後恢復訓練投藥。

简体：训练药水开关在管理边界生效；停用时移除投药能力，新投药返回
FEATURE_DISABLED，内置女巫采用原版对外投药。库存、补给时钟和已发射投射物
依原有规则保留；重新启用后恢复训练投药。

```bash
03-control-platform/.local-tool-app/venv/bin/python \
  03-control-platform/src/test/live_potion_switch_reference.py
03-control-platform/.local-tool-app/venv/bin/python \
  03-control-platform/src/test/live_potion_feature.py
```

EN: Native reference PASS: disabled Witch R and vanilla witch both produced a
vanilla poison splash potion without spending training inventory. Native API PASS:
disabled throw changed no actor state/tick, reenabled SUMMON consumed one bottle
and created three monsters, world B retained its settings. The eight/ten-module
matrix also passed with 39 setting fields. Evidence:
`fan-out/potion-switch-reference/`, `fan-out/potion-feature-result.json`.

繁體：原生對照通過：兩女巫均投擲原版劇毒藥水，不扣訓練庫存。API停用拒絕
不改角色或tick；重啟後召喚耗一瓶、生成三怪，B設定不變。八／十模組及39設定
矩陣通過。舊存檔新增欄位從當前基準補齊，既有已存值保留。

简体：原生对照与API开关通过：停用不改角色或tick，重启召唤耗一瓶、生成三怪，
B设置不变。八／十模块及39设置矩阵通过。旧存档新增字段从当前基准补齐，
已有保存值保留。

EN: Newly introduced checkpoint fields use current baseline defaults; existing
saved settings keep their values. This does not establish complete monster parity.
