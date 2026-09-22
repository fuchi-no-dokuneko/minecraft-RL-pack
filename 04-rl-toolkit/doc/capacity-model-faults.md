# Model isolation / 模型隔離 / 模型隔离

EN: MC181 PASS. Two local full-composition game JVMs; B runs CPU DQN with
2048 replay entries, batch64 every4 transitions after1000. A is paused,
reset every5s, crashed, restarted, then actively stepped. Visible UAT follows B;
training renderers are stopped. Warm-up300s, measurement1800s, Step10, seed11.
This case measures structured observations, not RGB fault capacity or LAN.

繁體：MC181通過。兩個本機完整JVM，B執行CPU DQN、2048筆回放及持續更新；
A依次暫停、每五秒Reset、崩潰、重啟及步進。B保留可見UAT，訓練渲染端停止。
暖機300秒、量測1800秒，Step10、種子11；此案例為結構化故障容量，非RGB或LAN。

简体：MC181通过。两个本机完整JVM，B执行CPU DQN、2048条回放及持续更新；
A依次暂停、每五秒Reset、崩溃、重启及步进。B保留可见UAT，训练渲染端停止。
预热300秒、量测1800秒，Step10、种子11；此案例为结构化故障容量，并非RGB或LAN。

| A phase / 階段 / 阶段 | B samples/s / 每秒 / 每秒 | Step p95 ms |
|---|---:|---:|
| Paused / 暫停 / 暂停 |32.1273|22.48|
| Reset / 重置 / 重置 |30.8978|21.46|
| Crashed / 崩潰 / 崩溃 |33.5872|19.48|
| Restarting / 重啟 / 重启 |27.2852|38.31|
| Active / 活動 / 活动 |23.3754|29.92|

EN: Every phase meets10 samples/s and100ms p95. B completed51214 valid
transitions,256 Resets and15010 updates; last loss5.403e-7, errors0.
A regained READY after57.99s. RAM peak48.12%, tracked RSS ratio1.00709,
CPU p9534.98%, swap writes0, OOM0. RSS tracks B, sampler, platform and UAT;
deliberately replaced A is outside that stable PID set, but host RAM includes A.
Platform RSS alone rose8.71%; total tracked RSS passes the declared5% gate.
Evidence: `fan-out/mc181-model-fault/` configuration, result, transition/resource
JSONL, fault-events and fault-result. Reproduction uses `capacity_faults.py`
alongside `python -m mc_rl.capacity --world b --model dqn --output DIR`, then
`capacity_fault_report.py DIR`; see `capacity-faults.md` for sequencing.

繁體：五階段均符合每秒十筆及p95一百毫秒。B完成51214筆、256次Reset及15010次更新，錯誤零。
A於57.99秒後READY；RAM峰值48.12%，總RSS比1.00709，swap及OOM零。
RSS穩定集合不含故意更換的A程序，主機RAM仍包含A。平台個別RSS增加8.71%，
總追蹤RSS符合既定5%門檻；完整事件及量測見上述目錄。

简体：五阶段均符合每秒十条及p95一百毫秒。B完成51214条、256次Reset及15010次更新，错误零。
A于57.99秒后READY；RAM峰值48.12%，总RSS比1.00709，swap及OOM零。
RSS稳定集合不含故意更换的A进程，主机RAM仍包含A。平台单独RSS增加8.71%，
总跟踪RSS符合既定5%门槛；完整事件及量测见上述目录。
