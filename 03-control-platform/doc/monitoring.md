# Metrics / 監察指標 / 监测指标

EN: `GET /api/resources` returns host CPU, RAM and swap, local world JVM PID/RSS/CPU, and RenderWorker DRM counters. Every world entry includes its registry episode/tick. Resource time is wall time and does not represent a frozen game snapshot. Initial process CPU is unavailable until the next sample. Integrated GPU resident memory uses shared RAM.

繁體：資源接口回傳主機CPU、RAM、swap、世界JVM與觀察端DRM用量。每世界附登記回合及tick；資源採牆鐘量測，並非凍結遊戲快照。首次CPU值待下一次量測；整合GPU使用共享RAM。

简体：资源接口回传主机、世界JVM和观察端DRM用量，附回合及tick。资源使用墙钟时间，首次CPU值待下次量测；整合GPU使用共享RAM。

EN: `POST /api/training/metrics` accepts a validated job sequence, world/incarnation/episode/tick identities, transition count/rate, elapsed time, successes and finite loss. Duplicate reports are idempotent; older/conflicting sequences are rejected. `GET /api/training` returns at most 128 jobs with 256 samples each. These are model-reported metrics; game facts remain Driver observations. Metric history is memory-only and resets with the platform.

繁體：訓練接口驗證任務序號、世界回合身份、轉移數與速度、耗時、成功次數及有限loss。相同回報不重複，舊序號或衝突遭拒；最多128任務，各256筆。數值由模型回報，遊戲事實仍取Driver。歷史只在記憶體，平台重啟後清空。

简体：训练接口验证任务序号、世界回合、转移、耗时、成功次数及有限loss；重复不新增，旧序号拒绝。最多128任务，各256笔。指标由模型报告，历史在平台重启后清空。

EN: DQN callbacks publish every 1,000 transitions and at completion. A separate bounded publisher prevents monitor delays from blocking simulation. Delivery results remain in the training output directory. WebUI filters jobs by selected world and draws loss, throughput and CPU histories. A completed training update does not imply a policy passed evaluation.

繁體：DQN每千筆及結束時回報，獨立有界執行緒避免監察拖慢模擬，傳送結果寫入訓練目錄。WebUI依世界篩選任務，繪製loss、吞吐及CPU；訓練完成不等於策略達標。

简体：DQN每千笔及结束时异步报告，传送结果写入训练目录。WebUI按世界筛选任务与曲线；训练完成不等于策略达标。
