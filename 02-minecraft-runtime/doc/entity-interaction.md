# Entity interaction / 實體互動 / 实体交互

EN: Human R `player_interact` supports `interact_entity`, `attack_entity`
and `dismount`. Targeted operations take `entity_uuid`; interaction may include
`hit: {x,y,z}` relative to the target. The server checks the current dimension,
native interaction reach, visibility, hit bounds and attack cooldown.
Native `interactAt`, player interaction, attack and dismount methods execute
the action. `vehicle_uuid` appears in Actor state while riding.

繁體：人類R新增實體互動、物件攻擊及下乘具操作。目標使用實體UUID，互動可
提供相對命中點。伺服器檢查目前維度、原版距離、視線、命中範圍及攻擊冷卻，
再呼叫原版互動、攻擊與下乘具方法。騎乘時角色狀態提供`vehicle_uuid`。

简体：人类R新增实体交互、物件攻击及下乘具操作。目标使用实体UUID，交互可
提供相对命中点。服务器检查当前维度、原版距离、视线、命中范围及攻击冷却，
再调用原版交互、攻击与下乘具方法。骑乘时角色状态提供`vehicle_uuid`。

```bash
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_player_entities.py
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_armor_interaction.py
```

EN: Native B passed boat placement, boarding, frozen passenger/boat state,
dismounting and sword destruction with one recovered boat item. Three retries
board once. Unknown/far targets, unmounted dismount and sword cooldown reject
without advancing. Armor-stand chest equipment and removal preserve damage 4.
Existing craft/equip tests also pass after extracting slot handling.

繁體：B實機通過放船、上船、乘客與船凍結、下船及劍破船，回收一件船物品。
三次重送只上船一次；未知或過遠目標、未騎乘下船及劍冷卻拒絕且不推進。
盔甲架裝卸胸甲保留耐久損耗4；槽位抽離後既有合成裝備測試仍通過。

简体：B实机通过放船、上船、乘客与船冻结、下船及剑破船，回收一件船物品。
三次重发只上船一次；未知或过远目标、未骑乘下船及剑冷却拒绝且不推进。
盔甲架装卸胸甲保留耐久损耗4；槽位抽离后既有合成装备测试仍通过。

EN: Evidence: `fan-out/player-entities-result.json`, `armor-interaction-result.json`
and their request traces. Boat steering, other mounts, villagers and mounted
reload remain unqualified. Early test assumptions about omitted null fields
and sword cooldown are preserved in the corresponding evidence subdirectories.

繁體：證據含結果與請求軌跡；船駕駛、其他乘具、村民及騎乘重載另驗。
早期空欄位及劍冷卻的測試假設失敗已保留。

简体：证据含结果与请求轨迹；船驾驶、其他乘具、村民及骑乘重载另验。
早期空字段及剑冷却的测试假设失败已保留。
