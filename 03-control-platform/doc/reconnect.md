# Reconnect / 重連 / 重连

EN: Before repair, restarting the control platform left native actor leases orphaned. A replacement AcquireActor returned CONTROL_CONFLICT indefinitely. The reproduction is `fan-out/reconnect-before-result.json`.

繁體：修正前，平台重啟留下原生孤立租約，新接管持續回傳 CONTROL_CONFLICT；上述檔案保存重現結果。

简体：修正前，平台重启留下原生孤立租约，新接管持续返回 CONTROL_CONFLICT；上述文件保存复现结果。

EN: WorldLink registration now reconciles native and platform ownership before READY. Matching unexpired leases survive a transport reconnect. Orphans return to EXTERNAL_WAIT; a new JVM incarnation invalidates old leases. Lower incarnations cannot register, and superseded links retire queued commands and pending results. No new game command is required.

繁體：WorldLink 核對遊戲與平台控制權後才回報 READY。有效匹配租約保留，孤立租約回到 EXTERNAL_WAIT，新程序世代清除舊租約；拒絕倒退世代並清理舊連線佇列與未完成結果。

简体：WorldLink 核对游戏与平台控制权后才报告 READY。有效匹配租约保留，孤立租约回到 EXTERNAL_WAIT，新进程世代清除旧租约；拒绝倒退世代并清理旧连接队列与未完成结果。

EN: Reconciliation waits for an in-flight Step to finish. A lost response remains OUTCOME_UNKNOWN and is discarded; repeating its ID cannot advance again. Heartbeats tolerate temporary network/BUSY failures within the five-second lease window. Reset removes platform leases for deleted actors without stranding expired native leases.

繁體：核對等待執行中的 Step 完成；遺失結果維持 OUTCOME_UNKNOWN，重送不再推進。心跳在五秒內重試暫時錯誤；Reset 清除已移除角色的租約。

简体：核对等待执行中的 Step 完成；丢失结果保持 OUTCOME_UNKNOWN，重发不再推进。心跳在五秒内重试临时错误；Reset 清除已移除角色的租约。

EN: Run `src/test/live_reconnect.py` and `live_reconnect_step.py` using the platform environment from the repository root. Results: `fan-out/reconnect-result.json`, `reconnect-step-result.json`. These tests deliberately restart the project proxy worker and platform, keeping Minecraft alive.

繁體：測試主動重啟專案代理程序及平台；Minecraft 持續運作。證據分別記錄閒置、執行中及平台重啟復原。

简体：测试主动重启项目代理进程及平台；Minecraft 持续运行。证据分别记录空闲、执行中及平台重启恢复。
