# Model interfaces / 模型介面 / 模型接口

EN: Requirement 43.1–43.3 passes using retained native evidence. This review adds no training run. Collector, export/load and independent-job criteria are separate from policy success (44) and capacity (45).

繁體：43.1–43.3依既有原生證據通過，本次為核對而非新增訓練。採樣、匯出載入及任務隔離與策略成功44、容量45分開。

简体：依据已有原生证据通过43.1–43.3，本次未新增训练；模型接口、策略与容量分别判定。

| Criterion / 條件 / 条件 | Native result / 實測 / 实测 |
|---|---|
| 43.1 | Two worlds, 448 DQN transitions, parameter delta 4.308735847; 256 retained records verified with world, episode and job tags |
| 43.2 | DQN, PPO and custom models each load and execute 100 actions; PPO delta 12.712236404, custom delta 1.199204922; loaded models continue learning with valid provenance |
| 43.3 | Job B completes 32 samples during A's eight-second worker delay; all remain tagged isolation-B; reset/crash/restart isolation also retained |

EN: Evidence under root fan-out: collector-result.json, collector-DQN.json, collector-PPO.json, dqn-smoke.json, model-adapters-collector.json, job-isolation.json and model-acceptance-review.json. The review script checks assertions against these files. Native executions can be reproduced with module 04 src/test/live_collector.py, live_model.py, live_adapters.py and live_job_isolation.py. The last case deliberately crashes and restarts world A while checking B.

繁體：證據與重現程式如上，review_model_evidence.py核對保留結果。live_job_isolation.py會故意使A崩潰並重啟，持續檢查B；使用04模組Python與兩個本機世界。

简体：review_model_evidence.py核对保留结果；原生测试使用04模块Python及两个本机世界，隔离案例包含A崩溃重启。

EN: Older status text incorrectly kept 43 partial for the broader RGB/transport matrix. Those checks belong to their own requirements; the three stated model-interface criteria already have passing results. No 20–30-world or LAN claim is made.

繁體：舊狀態因其他需求的圖片與傳輸矩陣而保持部分完成；第43項三條實際驗收已有通過證據，現修正追溯狀態。

简体：旧状态混入其他需求的图片及传输矩阵，现按43项三条实际验收修正；未宣称二十至三十服或跨机通过。
