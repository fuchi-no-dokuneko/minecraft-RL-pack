# Observer result / 觀察結果 / 观察结果

EN: MC059 PASS for the selected native case: observer off, on, then off again, each 600 ticks. All 61 snapshots and 174 domain events per run match, with position/velocity tolerance 0.000001. Natural generation has 30 attempts, three successes and 27 rejections in every run.

繁體：MC059指定原生案例PASS：觀察端關閉、開啟、再關閉，各600tick。每輪61快照及174領域事件相等，位置速度容差百萬分之一；每輪自然生成30次嘗試、3次成功、27次拒絕。

简体：MC059指定原生案例PASS：观察端关闭、开启、再关闭，各600tick。每轮61快照与174领域事件相等，位置速度容差百万分之一；生成30次尝试、3次成功、27次拒绝。

EN: The Fabric train client connects to B on port25566. Native OpenGL frames at ticks0/600 are 256×256 RGB and match world, episode and tick. Images were inspected. A's existing native GUI and actor state remain unchanged; the train process is stopped afterward.

繁體：Fabric訓練客戶端連至B的25566埠；tick0與600原生OpenGL圖像為256×256 RGB，世界、回合及tick符合，圖像已檢視。A既有GUI及角色狀態維持，測後停止訓練觀察程序。

简体：Fabric训练客户端连接B的25566端口；tick0与600原生OpenGL图像为256×256 RGB，世界、回合及tick一致，已检查图像。A既有GUI与角色状态保留，结束后停止训练观察进程。

EN: Reproduce via [observer-parity.md](observer-parity.md). Evidence: `fan-out/observer-parity-result.json`, `observer-*-facts.json`, `observer-parity-trace.jsonl`, `observer-start.png`, `observer-end.png`, `observer-isolation.json` and `observer-parity-run.log` (exit0). Earlier failed attempts remain in `observer-first/` and `observer-lease-failure/`.

繁體：依重現文件執行，結果、三輪事實、請求、影像及隔離紀錄保存於fan-out，最終程序退出碼0；前兩次失敗另存，未刪除。

简体：按重现文档运行，结果、三轮事实、请求、图像与隔离记录保存在fan-out，最终退出码0；前两次失败另存保留。

EN: The test's event-name assertion and lease-turnover race were corrected; [lease-turnover.md](../../03-control-platform/doc/lease-turnover.md) records the latter. Full sleep/dimension/despawn matrices, RGB capacity and the separate 1000-tick system replay remain unqualified.

繁體：已修正測試事件名稱及會話交接競態，另有交接文件。完整睡眠、維度、消失矩陣、RGB容量及獨立千tick系統重播未通過完整驗收。

简体：已修正测试事件名称及会话交接竞态，另有交接文档。完整睡眠、维度、消失矩阵、RGB容量及独立千tick系统重放未通过完整验收。
