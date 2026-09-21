# Probe control / 探針控制 / 探针控制

EN: The system replay obtains real platform environment and actor sessions. Heartbeats retain them while the native fixture drives its tick inputs. Each Reset publishes its episode; a local readiness file permits the probe to start only after that episode has valid sessions. The production validator remains active. A rejected scripted action fails replay.

繁體：系統重播經正式平台取得世界及角色會話，心跳保留控制權，原生夾具執行逐tick輸入。每次Reset公布回合，本機就緒檔確認該回合會話後才啟動；正式驗證器持續生效，動作拒絕即失敗。

简体：系统重放通过正式平台取得世界及角色会话，心跳保留控制权，原生夹具执行逐tick输入。每次Reset公布回合，本地就绪文件确认该回合会话后才启动；正式验证器持续生效，动作拒绝即失败。

EN: MC107 exposed an obsolete probe: self-assigned actor leases were correctly reclaimed on WorldLink registration. The initial PLAY then rejected SUMMON while later SPRINT retained it. The repaired probe compares three 1,000-tick runs successfully. Its observer count is retained separately; only entities tagged mc_observer are excluded from gameplay entity comparison. Observer influence on gameplay still produces a difference.

繁體：MC107發現舊探針自行填入租約，WorldLink註冊時被正確回收，導致PLAY拒絕召喚而SPRINT成功。改用正式會話後三輪千tick相等。僅mc_observer標籤實體獨立記數；觀察者若改變玩法仍會造成比較失敗。

简体：MC107发现旧探针自行填写租约，被WorldLink注册正确回收，造成PLAY拒绝召唤而SPRINT成功。正式会话修正后三轮千tick相等。仅mc_observer标签实体单独计数；观察者改变玩法仍会导致比较失败。

EN: Normal Gradle build now also rebuilds the probe JAR. Evidence: fan-out/system-replay includes sessions.json, authorization, launch, console and all three traces. Preserved failures: mc107-synthetic-leases-before, mc107-stale-probe-before and mc107-observer-trace-before.

繁體：一般Gradle建置同時重建探針JAR；上述目錄保留會話、授權、啟動、日誌、三輪軌跡及修正前失敗。

简体：常规Gradle构建同时重建探针JAR；上述目录保留会话、授权、启动、日志、三轮轨迹及修正前失败。
