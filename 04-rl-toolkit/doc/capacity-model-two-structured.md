# Two-world model / 雙服模型 / 双服模型

EN: MC174 PASS. Two native game JVMs: A control composition, B full;
visible UAT on B, no training renderer. Each world has a CPU DQN/MlpPolicy
job,2048 replay entries and batch64 every4 transitions after1000.
Warm-up300s plus1800s measurement; Step10, seed11, automatic Reset included.
Host: Intel Core i7-1255U. This measures local capacity, not LAN or policy success.

繁體：MC174通過。兩個原生JVM：A控制組合、B完整組合，B有可見UAT。
各世界使用CPU DQN、2048筆經驗，1000筆後每四筆更新64筆。
暖機300秒、量測1800秒；Step10、種子11，吞吐含自動Reset。此為本機容量，非LAN或策略成功率。

简体：MC174通过。两个原生JVM：A控制组合、B完整组合，B有可见UAT。
各世界使用CPU DQN、2048条经验，1000条后每四条更新64条。
预热300秒、量测1800秒；Step10、种子11，吞吐含自动Reset。此为本机容量，并非LAN或策略成功率。

| Metric / 指標 / 指标 | A | B |
|---|---:|---:|
| Valid / 有效轉移 / 有效转移 |48745|40841|
| Per second / 每秒 / 每秒 |27.0804|22.6894|
| Step p50 ms |16.47|20.55|
| Step p95 ms |29.74|37.21|
| Reset count / 次數 / 次数 |243|211|
| Reset p95 ms |740.24|479.54|
| Inference p95 ms / 推論 / 推断 |2.31|2.47|
| Learning p95 ms / 學習 / 学习 |9.07|9.54|
| Updates / 更新 / 更新 |14137|11860|
| Last loss / 最後loss / 最后loss |2.802e-11|3.618e-7|
| Replay array bytes / 經驗陣列 / 经验数组 |204800|204800|
| Parameter / optimizer bytes |41000 /41024|41000 /41024|
| Errors / 錯誤 / 错误 |0|0|

EN: Host RAM peak48.40%, tracked RSS last/first10-minute ratio1.00355,
CPU p9534.8%, swap writes0, OOM0, missing processes0. GPU shared resident
peak159961088bytes; UAT render p9516.44%. Sampler peak RSS373223424bytes.
No diagnostic API traffic ran during measurement; one project-window screenshot
was captured. Step excludes learning; throughput includes it and Reset.
Raw evidence: `fan-out/mc174-two-structured/` contains configuration, result,
world metadata, a/b transition JSONL and resource JSONL.

繁體：RAM峰值48.40%，首尾十分鐘RSS比1.00355，CPU p95為34.8%，swap寫入及OOM均零。
GPU共享記憶體峰值159961088bytes，UAT繪製p95為16.44%。量測期間沒有診斷API流量，
曾擷取一次專案視窗。Step不含學習，吞吐含學習及Reset；完整證據見上述目錄。

简体：RAM峰值48.40%，首尾十分钟RSS比1.00355，CPU p95为34.8%，swap写入及OOM均零。
GPU共享内存峰值159961088bytes，UAT绘制p95为16.44%。量测期间没有诊断API流量，
曾采集一次项目窗口。Step不含学习，吞吐含学习及Reset；完整证据见上述目录。
