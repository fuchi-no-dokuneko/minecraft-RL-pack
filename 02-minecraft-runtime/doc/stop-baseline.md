# Stop baseline / 終止基準 / 终止基准

EN: Reset without `stop_spec` retains the episode baseline, including custom time limits, castle success and the death target. Changing seed or runtime configuration also retains it. An explicit `scene` starts that scene's default baseline; `stop_spec: {}` clears overrides. Initial-terminal validation uses the same effective specification before any mutation.

繁體：Reset 未傳 `stop_spec` 時沿用回合的時限、城堡成功與死亡目標；僅改種子或設定亦保留。明確指定 `scene` 採新場景預設，空 `stop_spec` 清除覆寫。初始終止檢查使用相同有效規則，先驗證再修改。

简体：Reset 未传 `stop_spec` 时保留回合时限、城堡成功及死亡目标；修改种子或配置亦保留。明确指定 `scene` 使用新场景默认值，空 `stop_spec` 清除覆盖。初始终止条件在修改前检查。

EN: Native MC089 cases preserve 7/13-tick limits across resets, reject invalid limits without advancing tick, retain disabled castle success and reject an initially dead death target. Clean JVM reload preserves a running episode at tick 2; subsequent Reset again terminates at tick 7. Checkpoints store the reset specification separately from the current completion reason.

繁體：MC089 原生案例保留7及13 tick時限；錯誤時限與初始死亡目標遭拒絕，停用城堡成功條件亦保留。JVM重啟接續 tick2，再 Reset 後於 tick7終止；基準與已完成原因分開保存。

简体：原生案例保留7及13 tick时限，拒绝无效时限与初始死亡目标。重启保留 tick2 回合，随后 Reset 在 tick7终止；终止基准单独持久化。

EN / 繁 / 简: Run / 執行 / 执行:
`03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_stop_baseline.py`

EN / 繁 / 简: Evidence / 證據 / 证据: `fan-out/stop-baseline-result.json`, `stop-baseline-trace.json`, `stop-baseline-reload-trace.json`; original failure / 原失敗 / 原失败: `stop-baseline-before-result.json`. Full TaskDefinition and C4 qualification remain separate / 完整任務與C4驗收另計 / 完整任务与C4验收另计。
