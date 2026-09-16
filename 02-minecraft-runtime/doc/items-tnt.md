# Items and TNT / 物品與TNT / 物品与TNT

EN: Human R can craft `mc:tnt_cannon` from a crossbow and TNT using the vanilla crafting slots. `player_interact` uses operation_id: select_slot, slot_click, drop, use_item, stop_use, close_container, interact_block, break_start, break_stop or break_abort. Slot clicks go through vanilla ScreenHandler; mining uses the survival interaction manager. Block targets include integer x/y/z and optional face (default UP). Full vanilla capability acceptance and native human input remain incomplete.

繁體：人類R可在原版合成格以弩和TNT合成炮。物品操作共用原版槽位、交互及生存挖掘管理器；方塊目標提供整數座標與面向。完整玩家能力矩陣及原生人物輸入尚未完成。

简体：人类R可在原版合成格以弩和TNT合成炮。物品操作共用原版槽位、交互及生存挖掘管理器；方块目标提供整数坐标与朝向。完整玩家能力矩阵及原生人物输入尚未完成。

EN: `fire_tnt` requires the equipped cannon and tick cooldown. Each segment excludes living creatures except armor stands, checks the first block/object hit, and includes the 100-block endpoint. Gravity, drag and firing recoil are zero. Explosions use vanilla TNT damage and can hurt the shooter/friends; the damage ledger carries the firing weapon. Spawn invulnerability remains vanilla. Configuration: tnt_speed_blocks_per_tick, tnt_power, tnt_damage_scale, tnt_break_blocks, tnt_cooldown_ticks. In-flight persistence and complete object/visual parity remain unverified.

繁體：炮彈逐tick掃掠、穿越生物、碰撞物件與地形；100格端點包含在內。爆炸可自傷及傷及友方，帳本保留發射武器。出生無敵沿用原版；飛行中持久化及完整畫面一致性未驗證。

简体：炮弹逐tick扫掠、穿越生物、碰撞物件与地形；100格端点包含在内。爆炸可自伤及伤及友方，账本保留发射武器。出生无敌沿用原版；飞行中持久化及完整画面一致性未验证。

EN / 繁 / 简: Evidence / 證據 / 证据: `fan-out/player-items-native.json`, `tnt-native.json`, `tnt-boundaries.json`, `tnt-objects.json`.
