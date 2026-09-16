# Broadcasts / 設定廣播 / 设置广播

EN: POST `/api/broadcasts` through the existing HTTPS entrance. Body: `broadcast_id`, `changes`, and `targets`, each with world_uuid, incarnation, episode_id and env_session_id. The platform submits SetConfig through each world's existing WorldLink. Target worlds are processed independently; a failed target does not roll back another world.

繁體：透過既有HTTPS入口提交廣播ID、設定變更及世界目標；每個目標帶世界、程序世代、回合與環境會話。平台沿用各世界WorldLink提交SetConfig，各世界獨立處理，失敗目標不回滾其他世界。

简体：通过现有HTTPS入口提交广播ID、设置变更及世界目标；每个目标带世界、进程世代、回合与环境会话。平台沿用各世界WorldLink提交SetConfig，各世界独立处理，失败目标不回滚其他世界。

```json
{"broadcast_id":"experiment-1","changes":{"hunger_enabled":false},"targets":[{"world_uuid":"...","incarnation":1,"episode_id":"...","env_session_id":"..."}]}
```

EN: Each result includes world_uuid, stable request_id, code, applied_tick and effective_values. Retrying the same broadcast/target uses the original per-world request. Use a new broadcast_id for a new operation. The native test applied a region multiplier to A/B at ticks 4923/130, retried three times with one CONFIG_APPLIED each, then checked one success and one CONTROL_CONFLICT. Evidence: `fan-out/broadcast-native.json`. LAN and crash-during-broadcast acceptance remain pending.

繁體：每個結果列出世界、固定請求ID、結果碼、生效tick及有效值。同廣播目標重送使用原請求；新操作應使用新廣播ID。實測雙世界各僅變更一次，另驗證部分成功及控制衝突。證據見上述JSON；跨機與廣播途中崩潰仍待驗收。

简体：每个结果列出世界、固定请求ID、结果码、生效tick及有效值。同广播目标重发使用原请求；新操作应使用新广播ID。实测双世界各仅变更一次，另验证部分成功及控制冲突。证据见上述JSON；跨机与广播途中崩溃仍待验收。
