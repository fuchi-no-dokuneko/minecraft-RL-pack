# Two RGB worlds / 雙服圖片 / 双服图片

EN: MC180 PASS: two full-composition game JVMs, two training RenderWorkers
and visible UAT on B. Each world runs CPU DQN/StridePolicy,2048 raw replay
entries and batch64 every4 transitions after1000. External RGB remains
256×256×3 uint8; model preprocessing samples64×64 internally.
Warm-up300s plus1800s measurement, Step10, seed11, automatic Reset included.
Host: Intel Core i7-1255U. This is local capacity, not LAN or RGB policy success.

繁體：MC180通過：兩個完整JVM、兩個訓練渲染端及B的可見UAT。每服CPU DQN、2048筆回放，
1000筆後每四筆更新64筆；外部圖片保持256×256，模型內部取樣64×64。
暖機300秒、量測1800秒，Step10、種子11，含Reset；此為本機容量，非LAN或圖片策略成功率。

简体：MC180通过：两个完整JVM、两个训练渲染端及B的可见UAT。每服CPU DQN、2048条回放，
1000条后每四条更新64条；外部图片保持256×256，模型内部采样64×64。
预热300秒、量测1800秒，Step10、种子11，含Reset；此为本机容量，并非LAN或图片策略成功率。

| Metric / 指標 / 指标 | A | B |
|---|---:|---:|
| Valid frames / 有效影格 / 有效帧 |10859|9862|
| Samples/s / 每秒 / 每秒 |6.0318|5.4788|
| Step p50 ms |107.75|112.67|
| Step p95 ms |164.44|171.87|
| Reset count / 次數 / 次数 |55|49|
| Reset p95 ms |358.37|774.13|
| Capture p95 ms / 擷取 / 采集 |43.87|44.23|
| Updates / 更新 / 更新 |2955|2695|
| Last loss / 最後loss / 最后loss |7.808e-6|3.809e-6|
| Replay array bytes / 經驗陣列 / 经验数组 |805363712|805363712|
| Frame identity errors / 身份錯誤 / 身份错误 |0|0|

EN: RAM peak82.78%, tracked RSS last/first10-minute ratio1.00498,
CPU p9541.96%, swap writes4251648bytes, OOM0, missing processes0.
Sampler RSS peak2156781568bytes; GPU shared resident peak179073024bytes.
Step latency excludes learning; throughput includes learning and Reset.
No diagnostic API traffic ran during measurement. Reproduce with the command
in `strided-rgb.md`. Evidence: `fan-out/mc180-two-rgb/` contains configuration,
world metadata, transition/resource JSONL and the completed result.

繁體：RAM峰值82.78%，首尾十分鐘RSS比1.00498，CPU p95為41.96%，swap寫入4251648bytes，
OOM及程序缺失均零。Step不含學習，吞吐包含學習及Reset。量測期間沒有診斷API流量；
上述目錄保留設定、世界資料、逐筆軌跡、資源量測及完成結果。

简体：RAM峰值82.78%，首尾十分钟RSS比1.00498，CPU p95为41.96%，swap写入4251648bytes，
OOM及进程缺失均零。Step不含学习，吞吐包含学习及Reset。量测期间没有诊断API流量；
上述目录保留设置、世界资料、逐条轨迹、资源量测及完成结果。
