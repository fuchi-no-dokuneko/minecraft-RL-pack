# Driver events / Driver事件 / Driver事件

EN: Step emits one ACTOR_ACTION per submitted Actor frame at its first simulation tick. The payload records request_id, env_session_id, the frame's actor_session_id, applied_tick, planned input_end_tick, pre-movement position, game_thread and thread_name. PLAY uses the same trace fields. Empty action arrays produce no actor event; rejected and retried requests never add a second committed action. The Step result retains actual completed ticks when stopping early.

繁體：Step在首個模擬tick為每個Actor輸入記錄一次ACTOR_ACTION，包含請求、兩種會話、預計輸入期限、移動前位置及遊戲執行緒。PLAY使用相同欄位。空動作不產生角色事件；拒絕及重送不重複提交。提前結束的實際tick以Step結果為準。

简体：Step在首个模拟tick为每个Actor输入记录一次ACTOR_ACTION，包含请求、两种会话、预计输入期限、移动前位置及游戏线程。PLAY使用相同字段。空动作不产生角色事件；拒绝及重送不重复提交。提前结束的实际tick以Step结果为准。

EN: Requirement 09: two native JVMs remained frozen for at least five wall seconds with unchanged actors. Six interleaved move requests each completed ten ticks and matched the correct world, episode, actor, session, request and server thread. Identical retries returned the original result; invalid leases preserved state and event count. PLAY and eight ownership races are separate regressions.

繁體：需求09：兩個原生JVM凍結超過五秒，角色狀態相等。六次交錯移動各完成十tick，世界、回合、角色、會話、請求及伺服器執行緒一致；重送沿用結果，錯誤租約不改變狀態及事件數。另測PLAY及八次控制權競爭。

简体：需求09：两个原生JVM冻结超过五秒，角色状态相等。六次交错移动各完成十tick，世界、回合、角色、会话、请求及服务器线程一致；重送沿用结果，错误租约不改变状态及事件数。另测PLAY及八次控制权竞争。

EN / 繁 / 简: Reproduce / 重現 / 复现 from root:

```sh
PYTHONPATH=03-control-platform/src/test 03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_driver_trace.py
```

EN / 繁 / 简: Evidence / 證據 / 证据: `fan-out/driver-trace-result.json`, `driver-a-trace.json`, `driver-b-trace.json`, `play-actions.json`, `act-switch-results.json`, `mc107-validation.json`.

EN: Replay compares gameplay entities; observer_count remains recorded as rendering context.
繁體：重播比較遊戲實體；觀察者數量另存為渲染背景資料。
简体：重播比较游戏实体；观察者数量另存为渲染背景数据。
