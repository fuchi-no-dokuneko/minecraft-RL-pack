# Measured monitoring / 監察實測 / 监测实测

EN: The headful browser matched both world JVM PIDs, episodes and ticks to `/api/resources`. World selection filtered training jobs correctly. Three delivered reports from a real 2,048-transition DQN run matched the loss chart and transition count. Parameter delta was 45.4474; the saved model completed 100 actions. This run tested model updates and monitoring; policy success was not evaluated.

繁體：真實瀏覽器核對兩世界JVM、回合及tick，世界選擇正確篩選任務。DQN實跑2,048筆，三次回報對應loss曲線及轉移數；參數差值45.4474，載入模型完成100次動作。本次驗證更新與監察，未評估策略成功率。

简体：真实浏览器核对两世界JVM、回合及tick，世界选择正确筛选任务。DQN实跑2,048笔，三次报告对应曲线及转移数；参数差值45.4474，载入后完成100次动作。此次未评估策略成功率。

EN: Evidence: `fan-out/metrics-monitor-uat.json`, `metrics-monitor-uat.png`, `telemetry-training-20260917/` and `monitor-unit.log` (24 cases). Run `src/test/run_gui.py` with `src/test/metrics_gui.mjs` from the repository root after a job named `telemetry-uat*` publishes metrics. GPU counters show UNAVAILABLE when no local renderer runs; this is not a zero-use measurement. Metric history does not survive platform restart.

繁體：證據位於根目錄fan-out上述檔案；先執行telemetry-uat開頭的訓練，再由run_gui.py執行metrics_gui.mjs。無觀察端時GPU顯示UNAVAILABLE，並非零使用量。監察歷史不跨平台重啟保存。

简体：证据位于根目录fan-out上述文件；先运行telemetry-uat开头的训练，再执行浏览器测试。无观察端时GPU显示UNAVAILABLE，不表示零使用量。历史不跨平台重启保存。
