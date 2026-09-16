# Spawning / 生成 / 生成

EN: `SetSpawnConfig` accepts expected_tick and config; runtime fields are global_spawn_rate, world_cap, spawn_regions and enabled_species. `GetSpawnConfig` reports effective rates, ownership counts, remaining capacity, effects and the shared NATURAL/SUMMON/REVIVE ledger. Regions use half-open AABBs; ownership sorts descending priority then ascending region_id. Existing actors survive cap reduction or species disabling.

繁體：設定入口回覆生效tick，查詢提供倍率、人口、剩餘名額、效果及自然／召喚／復活帳本。區域按優先序降序、識別升序分配；降低上限或停用物種保留既存角色。

简体：设置入口返回生效tick，查询提供倍率、人口、剩余名额、效果及自然／召唤／复活账本。区域按优先级降序、标识升序分配；降低上限或停用物种保留既存角色。

EN: Rates are attempts per region per 1,200 ticks. Decimal credits avoid fractional drift. Natural attempts use native spawn predicates, terrain and collision checks. `AddSpawnEffect` takes region_id, multiplier and duration_ticks. Overlaps use the highest active multiplier. `mc:spawn_regulator` uses the owner's region and consumes one item; optional custom_data fields spawn_multiplier and duration_ticks override fixture defaults 2/1200. Expiry uses simulation ticks.

繁體：頻率為每區域每1,200tick嘗試數，十進位額度避免累積誤差。自然生成檢查原版條件、地形及碰撞。程式與生成調節物品共用效果；重疊取最高倍率，物品每次消耗一件，可用資料元件指定倍率及tick期限。

简体：频率为每区域每1,200tick尝试数，十进制额度避免累积误差。自然生成检查原版条件、地形及碰撞。程序与生成调节物品共用效果；重叠取最高倍率，物品每次消耗一件，可用数据组件指定倍率及tick期限。

EN: Prototype limit: at most 64 regions and 1,200,000 effective attempts/minute per species/region; excess configuration is rejected. Full spawn inheritance, observer parity, persistence, overlap allocation and PLAY/SPRINT replay acceptance remain incomplete. Evidence: `fan-out/spawn-native.json`, `spawn-effects.json`.

繁體：原型限制64區域、每物種每區域每分鐘120萬次嘗試，超額設定拒絕。完整原版對照、觀察端一致性、持久化、重疊分配及加速重放仍待驗收。

简体：原型限制64区域、每物种每区域每分钟120万次尝试，超额设置拒绝。完整原版对照、观察端一致性、持久化、重叠分配及加速重放仍待验收。
