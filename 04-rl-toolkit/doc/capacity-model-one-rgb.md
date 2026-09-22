# One-world RGB model / 單服圖片模型 / 单服图片模型

EN: MC171 PASS, native world B, full composition, one game JVM,
train-b renderer and visible UAT. CPU DQN/CnnPolicy/CompactRGB,2048 replay
entries, batch64 every4 transitions after1000;256×256 RGB. Warm-up300s,
measurement1800.03s, automatic Reset included. This is capacity evidence,
not a learned-policy success test. Host: Intel Core i7-1255U; no LAN claim.

繁體：MC171通過：B世界完整組合、一個遊戲JVM、train-b及可見UAT。
CPU DQN／CompactRGB、2048筆經驗、1000筆後每四筆更新64筆，256×256RGB。
暖機300秒、量測1800.03秒，吞吐含Reset；此為容量，非策略成功率或LAN證據。

简体：MC171通过：B世界完整组合、一个游戏JVM、train-b及可见UAT。
CPU DQN／CompactRGB、2048条经验、1000条后每四条更新64条，256×256RGB。
预热300秒、量测1800.03秒，吞吐含Reset；此为容量，并非策略成功率或LAN证据。

| Metric / 指標 / 指标 | Actual / 實測 / 实测 |
|---|---:|
| Valid transitions / 有效轉移 / 有效转移 |10954|
| Per second / 每秒 / 每秒 |6.0855|
| Step p50 / p95 ms |80.85 /135.54|
| Cycle p95 ms |377.70|
| Inference p95 ms / 推論 / 推断 |3.87|
| Learning p95 ms / 學習 / 学习 |272.08|
| Capture p95 ms / 擷取 / 采集 |22.25|
| Reset count / p95 ms |54 /359.02|
| Frame identity errors / 影格身份錯誤 / 帧身份错误 |0|
| Updates / 更新 / 更新 |3044|
| Last loss / 最後loss / 最后loss |8.329e-7|
| Replay array bytes / 經驗陣列 / 经验数组 |805363712|
| Parameter / optimizer bytes |181672 /181712|
| Peak host RAM / 主機RAM峰值 / 主机RAM峰值 |67.71%|
| Last/first tracked RSS / 後前RSS比 / 后前RSS比 |1.00238|
| Swap written bytes / swap寫入 / swap写入 |36794368|
| OOM / missing processes |0 /0|
| Host CPU p95 / 主機CPU / 主机CPU |19.88%|
| GPU resident peak bytes / 共享GPU峰值 / 共享GPU峰值 |262664192|

EN: Swap is accepted by the amended guide. RSS compares the last and first
ten measured minutes. Step excludes learner work; cycle includes it and
throughput includes all work. Transport/encoding residual remains combined.
Evidence: `fan-out/mc171-one-rgb/{configuration,result}.json`, world metadata,
`b.jsonl`, `resources.jsonl`. Reproduce with the command in capacity-models.md,
using `--world b --observation rgb --rgb-encoder compact` and a new output path.

繁體：依修訂接受swap；RSS比較量測首尾十分鐘。Step不含學習，循環及吞吐含學習；
傳輸與編碼殘差未拆分。原始設定、結果、世界逐筆及資源紀錄位於上述目錄。

简体：按修订接受swap；RSS比较量测首尾十分钟。Step不含学习，循环及吞吐含学习；
传输与编码残差未拆分。原始设置、结果、世界逐条及资源记录位于上述目录。
