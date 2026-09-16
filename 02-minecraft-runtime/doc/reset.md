# Reset / 重置 / 重置

EN: Reset freezes simulation, clears native block/fluid schedules and queued block events, rebuilds the four scene chunks through the build height, then restores scene edits and actors. Native POST_UPDATE lighting fences complete before replying. Queued lighting makes region coverage PENDING; required light then returns OBSERVATION_UNAVAILABLE. 

繁體：Reset 凍結模擬，清除原版方塊、流體排程及方塊事件，重建四個場景區塊至建築高度，再恢復配置與角色。原生光照工作完成後才回覆。尚有光照工作時，必要光照查詢回傳未就緒；重置期間其他操作回傳 BUSY。

简体：Reset 冻结模拟，清除原版方块、流体排程及方块事件，重建四个场景区块至建筑高度，再恢复配置与角色。原生光照工作完成后才回复。尚有光照工作时，必要光照查询返回未就绪；重置期间其他操作返回 BUSY。

EN: Regressions cover water scheduled at tick 5 after Step(2)/Reset, a survival-built tower reaching y84, and 100 resets after container transfers, summoning, soul drops and region effects. Comparison includes returned world facts and 197 region records, including sky/block light. Runtime IDs and absolute schedule counters are excluded. PLAY reset stays at tick 0; three retries return the original result.

繁體：原生案例涵蓋水流排程、搭至 y84 的生存石塔，以及容器、召喚、靈魂石、區域效果變更後的百次重置。比較世界回覆與197筆區域資料，包含光照；排除運行實體身份與原版絕對排程計數。PLAY 重置後維持 tick0，三次重送沿用結果。

简体：原生案例覆盖水流排程、生存石塔及百次脏状态重置；比较世界回复与197笔区域资料，包含光照，排除运行身份及绝对排程计数。PLAY 重置后维持 tick0，三次重送沿用结果。

EN: Full C4 remains PARTIAL: all vanilla internals, dimensions, persistence and process-rebuild equivalence are not qualified. Cold-start background lighting may make a regional read unavailable; the preserved first run records this separately from the 100 consecutive warmed-fixture resets.

繁體：完整 C4 仍未通過；所有原版內部狀態、維度、持久化與程序重建對照未驗完。冷啟動背景光照可能使查詢未就緒，首次紀錄與暖機後百次結果分開保存。

简体：完整 C4 仍未通过；原版内部、维度、持久化与程序重建未验完。冷启动未就绪记录与暖机后百次结果分开保存。

EN / 繁 / 简: Run / 執行 / 执行: `03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_reset_cycles.py` (world B). Evidence / 證據 / 证据: `fan-out/reset-cycles-result.json`, `reset-cycles.jsonl`, `reset-boundary-result.json`, `reset-schedule-comparison.json`, `reset-tower-result.json`, `reset-cycle-light-before-fix.json`, `reset-light-initial-pending.log`.
