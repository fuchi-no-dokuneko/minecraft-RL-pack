# Multiple worlds / 多世界 / 多世界

EN: `WorldVectorEnv` uses one spawned Python worker per native world. A job shares one model and replay buffer; each transition carries job, world, incarnation, episode and tick identifiers. A vector batch waits for its workers. Other jobs keep their own sessions. Transport failure raises an environment error and discards the affected batch. Closing joins or stops only owned workers.

繁體：每個原生世界使用一個 Python 工作程序；同一任務共用模型與經驗池。每筆轉移帶任務、世界、程序世代、回合及 tick。向量批次等待本組工作程序，其他任務使用獨立會話。傳輸故障產生環境錯誤並丟棄該批次；關閉只回收自有工作程序。

简体：每个原生世界使用一个 Python 工作进程；同一任务共用模型与经验池。每笔转移带任务、世界、进程世代、回合及 tick。向量批次等待本组工作进程，其他任务使用独立会话。传输故障产生环境错误并丢弃该批次；关闭只回收自有工作进程。

```bash
04-rl-toolkit/.local-tool-app/venv/bin/python -m mc_rl.train_multiworld --worlds a b --job-id demo --smoke --transitions 512 --output 04-rl-toolkit/data/train/demo
04-rl-toolkit/.local-tool-app/venv/bin/python 04-rl-toolkit/src/test/live_job_isolation.py
```

EN: The second command deliberately crashes world A. Evidence: `fan-out/multiworld-native.log`, `job-isolation.json`, `loaded-policy-after-crash.log`. Two worlds supplied 256 transitions each; DQN updated and reloaded for 200 actions. This smoke model has no policy success claim. The earlier 100,000-transition policy scored 20/20 after recovery. B continued through A's delay, ten Resets, crash and restart. Recovery took 80.55 s. The original 60 s deadline failed; its trace is retained. `config/config.yaml` now declares 180,000 ms readiness and 45,000 ms batch deadlines. Thirty-minute capacity and RGB multiworld acceptance remain pending.

繁體：第二個指令會刻意使 A 崩潰。兩世界各供應 256 筆，共用 DQN 更新及載入後 200 次動作通過；此冒煙模型未宣稱策略達標。先前十萬筆策略在恢復後為 20/20。B 在 A 延遲、十次重置、崩潰及重啟時持續採樣。恢復耗時 80.55 秒，保留原六十秒期限失敗紀錄；設定現明列就緒及批次期限。三十分鐘容量及多世界圖片驗收未完成。

简体：第二个指令会刻意使 A 崩溃。两世界各供应 256 笔，共用 DQN 更新及载入后 200 次动作通过；此冒烟模型未宣称策略达标。先前十万笔策略在恢复后为 20/20。B 在 A 延迟、十次重置、崩溃及重启时持续采样。恢复耗时 80.55 秒，保留原六十秒期限失败记录；配置现明确就绪及批次期限。三十分钟容量及多世界图像验收未完成。
