# Transition identity / 轉移身份 / 转移身份

EN: Gym `info` contains repeatable game facts. `last_transition` retains the full server response, including the new episode UUID and snapshot identity. The training callback attaches this provenance before replay insertion; `TaggedReplayBuffer` stores it alongside each transition. This keeps Gym's seeded determinism check enabled without treating a new episode UUID as a physics difference.

繁體：Gym 的 `info` 包含可重放的遊戲事實；`last_transition` 保留完整伺服器回覆及新回合、快照身份。訓練 callback 在寫入經驗池前附加來源，`TaggedReplayBuffer` 為每筆轉移保存來源。Gym 的種子確定性檢查保持啟用，新回合 UUID 不會被當成物理差異。

简体：Gym 的 `info` 包含可重放的游戏事实；`last_transition` 保留完整服务器回复及新回合、快照身份。训练 callback 在写入经验池前附加来源，`TaggedReplayBuffer` 为每笔转移保存来源。Gym 的种子确定性检查保持启用，新回合 UUID 不会被当成物理差异。
