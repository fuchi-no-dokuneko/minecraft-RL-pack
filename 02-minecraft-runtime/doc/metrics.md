# Snapshot metrics / 快照計分 / 快照计分

EN: `DistanceBetween`, `NearestSpeciesToPoint` and `GetOccupancy` read one completed snapshot. Supply `snapshot_id` to retain its tick; omit it for a fresh snapshot. Eight snapshots are retained, and Reset expires previous episode snapshots. Errors include EMPTY_SET, ACTOR_DEAD, DIMENSION_MISMATCH and SNAPSHOT_EXPIRED.

繁體：三個接口以同一完成快照計算距離、最近物種與佔領。提供 `snapshot_id` 保留該 tick，省略則建立新快照。保留八份快照，Reset 清除上一回合快照。空集合、死亡、維度不符及快照過期均回傳錯誤。

简体：三个接口以同一完成快照计算距离、最近物种与占领。提供 `snapshot_id` 保留该 tick，省略则创建新快照。保留八份快照，Reset 清除上一回合快照。空集合、死亡、维度不符及快照过期均返回错误。

```json
{"operation":"DistanceBetween","args":{"snapshot_id":"ID","actor_a_uuid":"A","actor_b_uuid":"B"}}
{"operation":"NearestSpeciesToPoint","args":{"species":"witch_r","point":[0.5,64,0.5]}}
{"operation":"GetOccupancy","args":{"region":{"dimension_id":"minecraft:overworld","xmin":0,"ymin":64,"zmin":0,"xmax":10,"ymax":96,"zmax":10}}}
```

EN: Regions are half-open. The denominator is XZ area; height filters positions. Per-species cells are unions. Historical cells survive death and reset to initial positions; `new_cells` compares against the beginning of the latest Step. Evidence: root `fan-out/metrics-native.json` and `metrics-native.log`. Full region block/light/scheduled-update snapshots remain pending.

繁體：區域最小值含入、最大值排除。分母為 XZ 面積，高度篩選位置；同種格取聯集。死亡保留歷史格，Reset 回到初始站位；新增格相對最近 Step 開始計算。證據位於根目錄 `fan-out/metrics-native.*`。完整方塊、光照及排程快照仍待實作。

简体：区域最小值包含、最大值排除。分母为 XZ 面积，高度筛选位置；同种格取并集。死亡保留历史格，Reset 回到初始站位；新增格相对最近 Step 开始计算。证据位于根目录 `fan-out/metrics-native.*`。完整方块、光照及排程快照仍待实现。
