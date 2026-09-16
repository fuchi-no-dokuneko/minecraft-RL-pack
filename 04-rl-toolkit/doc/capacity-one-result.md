# Single-world result / 單服結果 / 单服结果

EN: The 2026-09-17 single-world structured run completed 300 seconds of warm-up and 1,800 seconds of measurement. Overall FAIL: host swap writes increased by 16,101,376 bytes, exceeding the required zero. This is a host-wide counter; the evidence does not attribute those writes to Minecraft alone. No threshold or system setting was changed.

繁體：單服完成五分鐘暖機及三十分鐘量測，整體FAIL：主機swap新增16,101,376 bytes，超出零寫入門檻。此為全主機計數，證據不能將寫入歸因於Minecraft。未改門檻或系統設定。

简体：单服完成五分钟暖机、三十分钟量测，因主机swap新增16,101,376 bytes而FAIL。全主机计数不能归因于Minecraft；未更改门槛或系统设置。

| Measurement / 量測 / 量测 | Actual / 實際 / 实际 |
|---|---:|
| Valid transitions / 有效轉移 / 有效转移 | 112,427 |
| Transitions/s | 62.46 |
| Step p50 / p95 ms | 14.84 / 19.47 |
| Resets / Reset p95 ms | 562 / 101.75 |
| RAM peak | 69.98% |
| Last/first ten-minute RSS | 1.0083 |
| OOM / missing processes | 0 / 0 |

EN: Same stationary-witch Step(10)/Reset workload as the two-world report; B was stopped, A had one native observer, and no model/replay buffer ran. Reproduce: `04-rl-toolkit/.local-tool-app/venv/bin/python -m mc_rl.capacity --world a --output fan-out/capacity-one-repeat`. Evidence is in `fan-out/capacity-one-structured-20260917/`. Next experiment: bound the task-owned renderer heap, record background process memory, then repeat the same duration and unchanged thresholds. Source baseline: MC043; gameplay refinements were not loaded during measurement.

繁體：單女巫Step(10)及重置，B已停、A有觀察端，不含模型或經驗池。證據含完整指令、配置、JSONL與結果。下一實驗限制觀察端heap並量測背景記憶體，依相同門檻重跑；量測程式基準MC043。

简体：单女巫Step及重置，B停止、A有观察端，无模型经验池。下一实验限制观察端heap并记录背景内存，按原门槛重跑；代码基准MC043。
