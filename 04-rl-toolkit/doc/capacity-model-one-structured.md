# One-world model / 單世界模型 / 单世界模型

EN: MC168 passed 300s warmup plus 1800s measurement on one native full-profile
world. DQN MlpPolicy, CPU inference and learning, a 2048-entry tagged replay
buffer, Step10, SPRINT and automatic Reset were active. UAT remained visible.

繁體：MC168單一原生完整組合通過300秒暖機與1800秒量測。啟用DQN MlpPolicy、
CPU推論及學習、2048筆身份經驗池、Step10、SPRINT及自動Reset，UAT保持可見。

简体：MC168单一原生完整组合通过300秒预热及1800秒量测。启用DQN MlpPolicy、
CPU推断和学习、2048条身份经验池、Step10、SPRINT及自动Reset，UAT保持可见。

| Metric / 指標 / 指标 | Measured / 實測 / 实测 |
|---|---:|
| Valid transitions / 有效轉移 / 有效转移 | 63023 |
| Transitions per second / 每秒轉移 / 每秒转移 | 35.0123 |
| Step p50 / p95 ms | 18.111 / 61.500 |
| Cycle p95 ms / 循環 / 循环 | 63.840 |
| Inference p95 ms / 推論 / 推断 | 0.861 |
| Learning p95 ms / 學習 / 学习 | 5.220 |
| Updates / 更新 | 18139 |
| Last loss / 最後損失 / 最后损失 | 0.000740289 |
| Reset count / p95 ms / 重置 | 331 / 149.031 |
| RAM peak / 峰值 | 45.5373% |
| Last/first RSS mean / 後前均值比 / 后前均值比 | 1.003614 |
| Swap writes / OOM / missing processes / 缺失程序 / 缺失进程 | 0 / 0 / 0 |
| Host CPU p95 / 主機 / 主机 | 22.5% |

EN: Hardware: Intel i7-1255U; local workstation. Replay arrays used204800bytes,
model parameters41000bytes and optimizer tensors41024bytes. Python metadata
is included in sampler RSS. GPU resident peak160210944bytes belongs to UAT;
this is structured sampling. These results qualify this workload, not LAN,
20–30 worlds or learned policy success.

繁體：硬件為本機Intel i7-1255U。經驗池陣列204800bytes、模型41000bytes、
優化器41024bytes；Python附加資料列入採樣器RSS。GPU峰值160210944bytes屬UAT。
結果僅涵蓋此結構化負載，未代表LAN、20–30服或策略達標。

简体：本机Intel i7-1255U；经验池数组204800bytes、模型41000bytes、优化器
41024bytes；Python附加数据计入RSS。GPU峰值160210944bytes属于UAT。
结果仅覆盖此结构化负载，不代表LAN、20–30服或策略达标。

```bash
04-rl-toolkit/.local-tool-app/venv/bin/python -m mc_rl.capacity \
  --world b --model dqn --buffer-size 2048 --output fan-out/mc168-one-structured
```

EN / 繁 / 简: Evidence / 證據 / 证据: that directory's configuration, metadata,
per-world trace, resources and result JSON. Exit0 / 退出碼0 / 退出码0.
