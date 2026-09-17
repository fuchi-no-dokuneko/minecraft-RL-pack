# Damage ledger / 傷害帳本 / 伤害账本

EN: Damage is the actual health loss, clamped at zero. Absorption loss is separate. Events capture the victim's feet and dimension before damage, logical identity/life, before/after health, death, source identity/life, attack tick and weapon components. Empty hands and environmental weapons are explicit nulls.

繁體：傷害取實際扣血，護盾減少分開記錄。事件保存受擊前腳部位置、維度、身份生命次數、前後生命、死亡、來源身份生命次數、出手tick及武器資料；空手與環境武器為null。

简体：伤害取实际扣血，护盾单独记录；保存受击前位置、维度、身份生命次数、生命、死亡、来源、出手tick及武器资料，空手或环境武器为null。

EN: Native projectile spawn captures its weapon and owner; later equipment changes cannot alter that record. The native arrow weapon accessor and thrown item stack supply item components. TNT records the cannon when fired. Projectile evidence is written to NBT, but unload/reload and process persistence still need native acceptance. Sources without available launch evidence are PENDING. Status-effect provenance is implemented; see [effect-provenance.md](effect-provenance.md). Fire attribution remains PENDING.

繁體：投射物生成時保存武器與來源，換裝不改舊紀錄；箭矢、投擲物及TNT使用出手資料。資料寫入NBT，但卸載及重啟持久化仍待原生驗收；效果來源見effect-provenance.md；缺發射紀錄與持續燃燒來源保留PENDING。

简体：投射物记录出手武器与来源，换装不影响；NBT卸载及重启仍待原生验收。效果来源见effect-provenance.md；缺发射记录与燃烧来源保留PENDING。

EN: `GetDamageLedger` accepts `snapshot_id`, `region_id` (score or a spawn region), or an explicit `region`, plus `after` and `page_size` (1–100). Return fields include events, cumulative total, count, source tick and next_cursor. Reuse snapshot_id and send next_cursor as after. `ledger_cursor` is the episode event boundary; the platform's event_cursor belongs to SSE. Retained snapshot pages exclude later damage. Reset clears the ledger and old snapshots.

繁體：查詢接受快照、區域ID或AABB、after及1–100筆頁長。next_cursor作下一頁after，沿用snapshot_id。ledger_cursor為回合事件邊界，event_cursor屬平台SSE；後續傷害不改舊頁，Reset清空帳本。

简体：查询支持快照、区域、分页及累计值；沿用snapshot_id与next_cursor翻页。ledger_cursor与平台SSE游标分开，Reset清空。

Reference / 參考 / 参考: [Fabric native projectile weapon API](https://maven.fabricmc.net/docs/yarn-1.21.1+build.3/net/minecraft/entity/projectile/PersistentProjectileEntity.html#getWeaponStack()).
