# Request history / 請求歷史 / 请求历史

EN: `config/config.yaml` sets `operation_result_retention` (default 256 full replies per world). Maintenance runs every 64 durable completions in batches of 128. Current-incarnation request IDs remain stored after their reply expires, including across Reset. Their retries return STALE_REQUEST with RESULT_EXPIRED; GetOperation returns OUTCOME_UNKNOWN. The caller discards that transition instead of executing it again.

繁體：預設每世界保留最近256筆完整回覆，每64次持久操作完成後批次整理128筆。本次程序的操作ID即使跨Reset仍保留；過期重送回傳STALE_REQUEST／RESULT_EXPIRED，GetOperation為OUTCOME_UNKNOWN，採樣器須丟棄該轉移。

简体：每世界默认保留256笔完整回复，每64次完成后批次整理。本次程序的操作ID跨Reset保留，过期重送拒绝；GetOperation回传OUTCOME_UNKNOWN，采样器丢弃转移。

EN: Old-incarnation completed entries outside the reply window can be retired because the world rejects requests for that incarnation. Pending outcomes are preserved. Read queries and heartbeats use bounded memory caches without a durable reply. SetCamera and gameplay/control mutations remain durable. Request identities still grow during a long uninterrupted incarnation; this is not an unlimited-history guarantee within 1 GB.

繁體：舊程序已完成且超出保留窗的項目可移除，世界仍拒絕舊程序請求；未完成結果保留。唯讀及心跳只用有界記憶體快取，鏡頭設定與遊戲/控制變更仍持久記錄。長期不重啟的操作ID仍增長，未承諾無限歷史小於1GB。

简体：可移除窗口外旧程序的已完成项，保留未完成结果；只读及心跳用有界内存，设置及游戏变更仍持久化。长期不重启的ID仍增长，未保证无限历史低于1GB。

EN: Stop the platform before running `python -m mc_platform.compact_history --database ... --worlds ... --archive ... --report ...`. The worlds file is a recent connected `/api/worlds` response. The command archives the original database, checks integrity and current/pending identities, then compacts it. The archive remains local and consumes separate disk space. Native retry evidence: `fan-out/history-retention-native-result.json`; compaction measurements: `fan-out/history-retention/compaction.json`.

繁體：先停平台；工具以最新世界清單歸檔原庫、核對識別碼與完整性再整理。原庫副本保留於本機，另占磁碟空間；實測結果存於上述fan-out路徑。

简体：先停平台，工具归档原库并核对身份及完整性再整理；本机副本另占空间，实测结果位于上述路径。
