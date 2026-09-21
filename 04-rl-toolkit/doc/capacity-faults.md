# Fault capacity / 故障容量 / 故障容量

EN: A completed local run passed: five-minute warm-up, thirty-minute measurement.
Job B used native Step(10) while world A paused, repeatedly Reset, crashed,
restarted and resumed Step(100). B produced 71,068 valid transitions at 39.48/s;
overall Step p95 was 42.49 ms. Each fault phase passed 10/s and p95 100 ms.

繁體：本機完成五分鐘暖機及三十分鐘量測。A服暫停、反覆重置、崩潰、
重啟及恢復Step(100)期間，B服以Step(10)產生71,068筆有效轉移，
平均39.48次／秒、p95為42.49毫秒；每個故障階段均通過門檻。

简体：本机完成五分钟暖机及三十分钟量测。A服暂停、反复重置、崩溃、
重启及恢复Step(100)期间，B服产生71,068笔有效转移，平均39.48次／秒，
p95为42.49毫秒；每个故障阶段均通过门槛。

| A phase / A狀態 / A状态 | B transitions/s | B p95 ms |
|---|---:|---:|
| Paused / 暫停 / 暂停 | 47.15 | 36.94 |
| Reset / 重置 / 重置 | 43.71 | 38.07 |
| Crashed / 崩潰 / 崩溃 | 47.95 | 32.29 |
| Restart / 重啟 / 重启 | 37.25 | 44.56 |
| Active / 運行 / 运行 | 30.41 | 50.69 |

EN: RAM peak 66.92%, tracked RSS ratio 0.9979, OOM zero, swap writes
13,582,336 bytes (accepted). Two native JVMs maximum; A restarted in 62.2 s.
This qualifies structured local isolation, excluding LAN, RGB and model/replay
memory. Resource sampling tracks B, platform and UAT; host RAM includes A.

繁體：RAM峰值66.92%，追蹤RSS比0.9979，OOM零；接受13,582,336位元組
swap寫入。最多兩個JVM，A重啟62.2秒。僅驗證本機結構化隔離；不含LAN、
RGB及模型經驗池。程序量測追蹤B、平台及UAT，主機RAM包含A。

简体：RAM峰值66.92%，RSS比0.9979，OOM零；接受swap写入。最多两个JVM，
A重启62.2秒。仅验证本机结构化隔离；不含LAN、RGB及模型经验池。

EN / 繁 / 简: Reproduce / 重現 / 重现: run `src/test/capacity_faults.py`
alongside `python -m mc_rl.capacity --world b --observation structured`, using
the same empty output directory; then run `src/test/capacity_fault_report.py`.
Evidence / 證據 / 证据: `fan-out/capacity-fault-structured-20260921-2252/`.
