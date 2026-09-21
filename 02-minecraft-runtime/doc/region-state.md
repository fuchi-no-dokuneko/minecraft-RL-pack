# Region state / 區域狀態 / 区域状态

EN: GetRegionSnapshot copies state on the game thread. Pages retain one snapshot ID and tick during PLAY. Coverage describes record groups; missing required groups return OBSERVATION_UNAVAILABLE with missing_fields. Unknown fields return FIELD_UNKNOWN. Light stays PENDING until native lighting finishes.

繁體：GetRegionSnapshot在遊戲執行緒複製狀態，PLAY持續時分頁仍引用同一快照與tick。必要資料缺失回傳OBSERVATION_UNAVAILABLE及欄位；未知欄位回傳FIELD_UNKNOWN，光照未完成時維持PENDING。

简体：快照在游戏线程复制，运行中分页保持同一快照及时点。缺失必要字段明确报错，原生光照未完成时保持PENDING。

| Record / 紀錄 / 记录 | Content / 內容 / 内容 |
|---|---|
| module_state | World facts, seed, event cursor, random streams, spawn credit, economy counters, full occupancy, camera settings / 世界事實與時鐘、亂數及計數 / 世界事实与时钟、随机及计数 |
| shared_storage_item | Every ItemStack including components / 全部物品含元件 / 全部物品含组件 |
| actor_control | Current movement and operation input / 當前輸入 / 当前输入 |
| advancement | Every native advancement and criterion per human / 個體全部成就條件 / 个体全部成就条件 |
| entity | Native NBT, equipment, soul attraction, TNT and training-potion provenance / 原生NBT與支援實體 / 原生NBT与支持实体 |

EN: module_state has world scope: shared resources and clocks also apply outside the queried box. Spatial records use the requested AABB. The nested compact Observe coverage describes that summary; outer coverage describes the full region records. History APIs retain their own cursors. This is the implemented schema, not an export of every private vanilla engine field.

繁體：模組紀錄屬全世界範圍，空間紀錄依AABB。內嵌Observe覆蓋值描述摘要，外層描述完整區域紀錄；歷史接口保留自己的游標。此為已實作schema，不宣稱匯出所有原版私有欄位。

简体：模块记录属于全世界，空间记录依AABB；内外覆盖值分别描述摘要及区域记录，不宣称导出所有原版私有字段。

EN: PASS: 1,705 records, 1,401 advancements, all eleven groups. PLAY pages retain tick6 contents after tick240. Reproduce module 03 live_region_complete.py and live_region.py with its Python and src/test import path. Evidence: fan-out/region-complete-result.json, region-complete-trace.json and mc100-region-regression.log. Container, redstone, schedule, actor, projectile, soul and missing-field cases pass.

繁體：上述程式以模組Python及測試路徑重現，證據涵蓋十一類資料、原生場景、接口對照、運行分頁與缺失欄位。

简体：上述程序以模块Python与测试路径复现，证据覆盖十一类数据、原生场景、接口对照、运行分页与缺失字段。
