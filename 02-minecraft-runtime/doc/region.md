# Region data / 區域資料 / 区域数据

EN: `GetRegionSnapshot` accepts `region`, optional `fields`, `required_fields`, `expected_tick`, `page_size` and `cursor`. Subsequent pages use the returned snapshot_id. Copies are captured on the game thread and remain stable during PLAY. Regions are half-open integer AABBs, at most 65,536 blocks, in loaded overworld chunks. Unavailable required fields return OBSERVATION_UNAVAILABLE; unknown fields return FIELD_UNKNOWN. Only two regional snapshots are retained.

繁體：區域快照在遊戲執行緒複製資料，分頁使用同一識別，PLAY期間內容保持不變。區域為半開座標盒、最多65,536格且區塊已載入。必要欄位未完成會拒絕交付；目前保留兩個區域快照。

简体：区域快照在游戏执行线程复制数据，分页使用同一标识，PLAY期间内容保持不变。区域为半开坐标盒、最多65,536格且区块已载入。必要字段未完成会拒绝交付；目前保留两个区域快照。

EN: Records include block properties, native block-entity/container NBT, entities, equipment, redstone output, light levels, surface height and pending block/fluid ticks. Unopened loot containers are serialized without generating their loot. Pending lighting is explicit. Complete custom-system coverage remains PENDING; existing state is still available for diagnostics. `ReplaceMaterials` accepts an ID mapping while FROZEN, validates before applying, and reports counts; Reset restores the castle template.

繁體：資料含方塊狀態、方塊實體與容器NBT、實體裝備、紅石、光照、地形及方塊／流體排程。讀取未開啟寶箱不觸發戰利品生成。完整自訂系統覆蓋仍為PENDING。凍結時可替換城堡材料，Reset恢復模板。

简体：数据含方块状态、方块实体与容器NBT、实体装备、红石、光照、地形及方块／流体排程。读取未开启宝箱不触发战利品生成。完整自定义系统覆盖仍为PENDING。冻结时可替换城堡材料，Reset恢复模板。

EN / 繁 / 简: Evidence / 證據 / 证据: `fan-out/region-native.json`, `fan-out/materials-native.json`.
