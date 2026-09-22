# Reset coverage / 重置覆蓋 / 重置覆盖

EN: C4 combines the dirty-state loop with independent native fixtures below.
MC165 completed 100 runtime and 100 rebuild cycles. Both modes passed;
`fan-out/mc165-c4-final-result.json` records the completed qualification.

繁體：C4結合髒狀態循環及下列獨立原生案例。MC165的100次運行期／100次重建
均已完成並通過，完成結果保存在上述證據檔。

简体：C4结合脏状态循环及下列独立原生案例。MC165的100次运行期／100次重建
均已完成并通过，完成结果保存在上述证据文件。

| State / 狀態 / 状态 | Native evidence / 原生證據 / 原生证据 |
|---|---|
| Terrain, materials / 地形材料 | [dimension journal / 維度紀錄 / 维度记录](dimension-reset.md) |
| Containers, schedules / 容器排程 | [furnace, hopper / 熔爐漏斗 / 熔炉漏斗](automation-reset.md) |
| Queued piston / 排程活塞 | [event order / 事件順序 / 事件顺序](block-event-reset.md) |
| Unloaded entities / 卸載實體 / 卸载实体 | [cleanup and retain / 清理及保留](entity-reset.md) |
| Actors, lives, economy / 角色生命經濟 / 角色生命经济 | [dirty loop / 髒狀態循環 / 脏状态循环](reset-c4.md) |
| Patrol, clocks, skills / 巡邏時鐘技能 / 巡逻时钟技能 | C4 world snapshot / C4世界快照 |
| Storage, food, advancement / 庫存飢餓成就 / 库存饥饿成就 | C4 snapshot and individual queries / 快照及個體查詢 / 快照及个体查询 |
| Damage, occupancy, RNG / 傷害佔格亂數 / 伤害占格随机数 | [replay / 重播 / 重放](system-results.md); C4 baseline |
| Control / 控制 | `fan-out/mc109-validation.json`; `mcp-gym-handoff.json` |
| Frames, particles / 影格粒子 / 画帧粒子 | [camera Reset / 鏡頭重置 / 镜头重置](../../06-camera-runtime/doc/reset-view.md) |

EN: Raw files remain local under fan-out. The loop compares the selected world
snapshot, 80 regional records and individual advancement queries. Runtime
identities, absolute native time and diagnostic cache counters are normalized;
episode tick, day/night, remaining schedules and gameplay state are compared.
The linked tests retain their original scope and any earlier failures.

繁體：原始檔案留在fan-out。循環比較選定世界快照、80筆區域資料及個人成就。
正規化運行身份、原版絕對時間及診斷快取計數；比較回合tick、日夜、剩餘排程
及玩法狀態。各連結測試保留原範圍與早期失敗紀錄。

简体：原始文件留在fan-out。循环比较选定世界快照、80条区域数据及个人成就。
正规化运行身份、原版绝对时间及诊断缓存计数；比较回合tick、日夜、剩余排程
及玩法状态。各链接测试保留原范围与早期失败记录。
