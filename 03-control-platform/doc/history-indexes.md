# Retention indexes / 紀錄索引 / 记录索引

EN: During concurrent native GUI and training tests, request-result retention blocked the platform event loop for 8.38 seconds. Both five-second control leases expired. The affected brewing and training attempts remain FAIL/ABORTED evidence; increasing the lease timeout is not the repair.

繁體：GUI與訓練並行時，請求紀錄整理阻塞平台8.38秒，令兩個五秒控制租約到期。失敗的釀造及訓練紀錄保留；修正不增加租約期限。

简体：GUI与训练并行时，请求记录清理阻塞平台8.38秒，两个五秒租约因此到期。保留失败记录；修复不延长租约期限。

EN: Previous queries scanned historical deduplication tombstones through the world index. Partial indexes now select full result payloads and completed incarnations directly. Retention uses these indexes explicitly and keeps its existing batch limit. Current request IDs, pending work, recent outcomes and other worlds retain their previous semantics. Existing databases add the indexes on startup.

繁體：舊查詢沿世界索引掃描大量去重記錄。新增部分索引直接選完整結果及已完成世代，保留原批次上限；當前請求身份、待完成操作、近期結果及其他世界的語義不變。舊資料庫啟動時建立索引。

简体：旧查询扫描历史去重标记。部分索引直接筛选完整结果和已完成世代，保留原批次上限、当前请求身份、待处理工作、近期结果及其他世界数据。旧库启动时增加索引。

EN: The regression fixture migrates 20,000 tombstones, checks bounded SQLite VM work, and verifies pending/current/other-world results. Run the history and retention test files under module03. Native GUI and training must also be rerun; unit checks alone do not qualify their results. Dated evidence includes the slow request timing, query plans and an untouched local database backup.

繁體：回歸測試遷移兩萬個去重標記，驗證SQLite工作量及保留語義。仍須重跑原生GUI及訓練；證據保存慢請求、查詢計劃及原資料庫備份。

简体：回归测试迁移两万个标记并验证有界查询与保留语义；仍须重跑GUI和训练，保留慢请求、计划与原库备份。
