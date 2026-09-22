# RGB diagnostics / 圖片診斷 / 图片诊断

EN: The following native runs were short diagnostics, not completed capacity
acceptance. Every workload used CPU DQN and real256×256 RGB. Rates below
describe the later learning phase; early collection must not hide its cost.
Raw evidence is in the named `fan-out` directories or files.

繁體：以下原生測試屬短期診斷，並非完整容量驗收；均使用CPU DQN及真實256×256RGB。
數值取開始學習後的階段，不能以早期較快收集掩蓋成本；證據位於fan-out同名路徑。

简体：以下原生测试属于短期诊断，并非完整容量验收；均使用CPU DQN及真实256×256RGB。
数值取开始学习后的阶段，不能以早期较快收集掩盖成本；证据位于fan-out同名路径。

| Run / 測試 / 测试 | Later samples/s / 後段每秒 / 后段每秒 | Finding / 結果 / 结果 |
|---|---:|---|
|mc169-one-rgb: NatureCNN|1.43|CPU update cost / 更新成本 / 更新成本|
|mc175-two-rgb: Compact|3.49 /2.81|Durable compression cost / 保存壓縮 / 保存压缩|
|mc176-rgb-smoke: Compact,1 thread|3.64 /3.67|Learning bottleneck / 學習瓶頸 / 学习瓶颈|
|mc176-rgb-threads2: Compact,2 threads|3.55 /3.70|No overall gain / 未改善整體 / 未改善整体|
|mc178-two-rgb: Pooled|3.18 /3.73|Float conversion precedes pooling / 轉換先於池化 / 转换先于池化|

EN: MC176 preserved native reply retry/restart identity while replacing
large reply compression with zlib stored blocks. This trades disk space for
latency; see module03 `doc/rgb-history.md`. MC179 adds optional pre-conversion
striding, preserving full RGB in transport/replay; see `strided-rgb.md`.
Architecture changes reduce model detail and require separate policy evaluation.
Neither these diagnostics nor model updates prove learned RGB strategy success.

繁體：MC176以磁碟空間換取持久化延遲，同時驗證原生重送及重啟身份；詳見平台rgb-history。
MC179另加入轉換前取樣，傳輸及回放保留完整RGB。模型細節減少，策略須獨立評估；
短測或參數更新不能當作圖片策略成功。

简体：MC176以磁盘空间换取持久化延迟，同时验证原生重送及重启身份；详见平台rgb-history。
MC179另加入转换前采样，传输及回放保留完整RGB。模型细节减少，策略须独立评估；
短测或参数更新不能当作图片策略成功。
