# Fixed camera state / 固定鏡頭狀態 / 固定镜头状态

EN: Every camera view includes actor poses and body state in its dimension.
A fixed pose has no tracked actor, but still applies the same replica checks.
The native fishing test verifies the bobber identity, owner and position before
reeling; a missing replica fails the test. Inventory and skill payloads stay in
the shared observation API. FrameFence keeps its complete observation payload.

繁體：每種鏡頭均包含所屬維度的角色姿態及身體狀態。固定鏡頭沒有
追蹤目標，仍須通過相同同步檢查。原生釣魚測試在收竿前核對魚漂身份、
持有人及位置；缺少副本即失敗。背包與技能資料由共用觀測 API 提供。
FrameFence 保留完整觀測資料。

简体：每种镜头均包含所属维度的角色姿态及身体状态。固定镜头没有
跟踪目标，仍须通过相同同步检查。原生钓鱼测试在收竿前核对鱼漂身份、
持有人及位置；缺少副本即失败。背包与技能数据由共用观测 API 提供。
FrameFence 保留完整观测数据。
