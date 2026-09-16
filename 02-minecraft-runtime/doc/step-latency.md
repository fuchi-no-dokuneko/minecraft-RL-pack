# Step latency / 步進延遲 / 步进延迟

EN: Commands enter the game thread at a completed simulation boundary. A pending SPRINT skips the native wall-clock wait before its first tick. PLAY keeps the native tick schedule. `simulation_ms` measures submission to completed simulation; it excludes platform and image delivery.

繁體：命令在完成模擬的邊界進入遊戲執行緒。等待中的 SPRINT 省去首次 tick 前的牆鐘等待；PLAY 保留原版排程。`simulation_ms` 計量提交至模擬完成，未包含平台及影像傳輸。

简体：命令在完成模拟的边界进入游戏线程。等待中的 SPRINT 省去首次 tick 前的墙钟等待；PLAY 保留原版排程。`simulation_ms` 计量提交至模拟完成，不含平台及图像传输。

```bash
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_clock.py
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_throughput.py
```

EN: Incarnation 10, world B: 150 neutral Step(10) calls achieved 42.33 transitions/s, p95 34.6 ms. Frozen five-second checks and Step(1/10/100) state/player quota comparisons passed. This short measurement does not qualify as the specified 30-minute capacity test or complete PLAY/SPRINT system parity.

繁體：世界 B 第十次啟動，150 次 neutral Step(10) 達每秒 42.33 次，p95 34.6 毫秒。凍結五秒及 Step(1/10/100) 狀態與玩家配額對照通過。短測不代表三十分鐘容量驗收或全部系統加速一致性通過。

简体：世界 B 第十次启动，150 次 neutral Step(10) 达每秒 42.33 次，p95 34.6 毫秒。冻结五秒及 Step(1/10/100) 状态与玩家配额对照通过。短测不代表三十分钟容量验收或全部系统加速一致性通过。
