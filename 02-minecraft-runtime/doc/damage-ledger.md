# Damage ledger / 傷害帳本 / 伤害账本

EN: Damage is the actual health loss, clamped at zero. Absorption loss is separate. Events capture the victim's feet and dimension before damage, logical identity/life, before/after health, death, source identity/life, attack tick and weapon components. Empty hands and environmental weapons are explicit nulls.

繁體：傷害取實際扣血，護盾減少分開記錄。事件保存受擊前腳部位置、維度、身份生命次數、前後生命、死亡、來源身份生命次數、出手tick及武器資料；空手與環境武器為null。

简体：伤害取实际扣血，护盾单独记录；保存受击前位置、维度、身份生命次数、生命、死亡、来源、出手tick及武器资料，空手或环境武器为null。

EN: Native projectile spawn captures its weapon and owner; later equipment changes cannot alter that record. Arrow and thrown-item stacks supply components; TNT records its cannon. Evidence is written to NBT. Missing launch evidence remains PENDING. See [effect-provenance.md](effect-provenance.md) and [fire-origins.md](fire-origins.md) for delayed sources and tested burn restart.

繁體：投射物保存出手武器與來源，換裝不改舊紀錄，資料寫入NBT。效果及燃燒來源見連結，燃燒重啟已測；缺少發射證據仍為PENDING。

简体：投射物保存出手武器与来源，换装不改旧记录，数据写入NBT。效果及燃烧来源见链接，燃烧重启已测；缺少发射证据仍为PENDING。

EN: `GetDamageLedger` accepts `snapshot_id`, `region_id` (score or a spawn region), or an explicit `region`, plus `after` and `page_size` (1–100). Return fields include events, cumulative total, count, source tick and next_cursor. Reuse snapshot_id and send next_cursor as after. `ledger_cursor` is the episode event boundary; the platform's event_cursor belongs to SSE. Retained snapshot pages exclude later damage. Reset clears the ledger and old snapshots.

繁體：查詢接受快照、區域ID或AABB、after及1–100筆頁長。next_cursor作下一頁after，沿用snapshot_id。ledger_cursor為回合事件邊界，event_cursor屬平台SSE；後續傷害不改舊頁，Reset清空帳本。

简体：查询支持快照、区域、分页及累计值；沿用snapshot_id与next_cursor翻页。ledger_cursor与平台SSE游标分开，Reset清空。

Reference / 參考 / 参考: [Fabric native projectile weapon API](https://maven.fabricmc.net/docs/yarn-1.21.1+build.3/net/minecraft/entity/projectile/PersistentProjectileEntity.html#getWeaponStack()).
