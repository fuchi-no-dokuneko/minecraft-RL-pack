# Measured capacity / 容量實測 / 容量实测

EN: The two-world structured workload passed the configured engineering thresholds on 2026-09-17: 300 s warm-up, then 1,800 s measurement. Each world ran castle_smoke, one stationary witch, seed 11, Step(10), automatic Reset and no model/replay buffer. A had one native UAT observer; B had none. This result does not qualify RGB or model-training capacity.

繁體：雙世界結構化負載完成五分鐘暖機及三十分鐘量測，通過設定門檻。每世界單一原地女巫、種子11、Step(10)及自動重置，未含模型與經驗池。A有一個原生觀察端，B無。此結果未驗證RGB或模型訓練容量。

简体：双世界结构化负载完成五分钟暖机、三十分钟量测并通过门槛。每世界一名原地女巫、Step(10)及自动重置，无模型或经验池。A有一个观察端；未验证RGB或模型训练容量。

| Measurement / 量測 / 量测 | A | B |
|---|---:|---:|
| Valid transitions / 有效轉移 / 有效转移 | 83,833 | 85,462 |
| Transitions/s | 46.57 | 47.48 |
| Step p50 / p95 ms | 18.94 / 30.94 | 18.80 / 29.84 |
| Simulation p95 ms | 6.20 | 2.94 |
| Resets / Reset p95 ms | 420 / 106.80 | 427 / 106.52 |

EN: RAM peak 72.62%; last/first ten-minute tracked RSS ratio 1.0065; swap-write/OOM deltas zero; missing processes zero. Host CPU p95 46.43%; observer GPU render p95 10.87%, shared resident peak 200,888,320 bytes. Hardware: i7-1255U, 12 logical CPUs, 16,405,434,368 bytes RAM, Intel Iris Xe. Both servers used view/simulation distance 2 and four required scene chunks, with 1,985 castle blocks. Total loaded chunks were not sampled. Existing desktop apps and brief source diagnostics were present.

繁體：RAM峰值72.62%，首末十分鐘RSS比1.0065，swap寫入及OOM增量零，無程序消失。CPU p95為46.43%；GPU使用共享記憶體。硬件i7-1255U、約15.28GiB RAM、Iris Xe。兩服距離設定2、必要場景四區塊；未採集全部載入區塊。背景保留桌面程序及短暫原始碼診斷。

简体：RAM峰值72.62%，首末RSS比1.0065，swap/OOM增量零，无程序消失。CPU p95为46.43%；整合GPU共享内存。两服距离2、必要四区块；全部加载区块未采集，存在桌面背景负载。

EN / 繁 / 简: Evidence / 證據 / 证据: `fan-out/capacity-two-structured-20260917/` contains configuration, hardware, world metadata, transition/resource JSONL and result JSON. See [single-world result / 單服 / 单服](capacity-one-result.md). Queue/network timing and RGB cases remain pending. 佇列網絡拆分與RGB待測。队列网络拆分和RGB待测。
