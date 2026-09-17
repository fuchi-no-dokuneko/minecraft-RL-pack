# Episode handoff / 回合交接 / 回合交接

EN: The outgoing controller transfers the actor and releases the environment as FROZEN. Create CastleEnv, then call `resume_episode(actor_uuid, actor_session_id, episode_id=..., seed=...)`. It verifies the current episode, living witch and both sessions without Reset. Unknown seed metadata stays null. `handoff(controller_id)` transfers the actor, releases the environment and returns a ticket; close is idempotent.

繁體：原控制者轉移角色並以FROZEN釋放環境；建立CastleEnv後呼叫resume_episode。接口核對回合、存活女巫及會話，不執行Reset；未知種子為null。handoff轉移角色、釋放環境並回傳交接資料，close可重複呼叫。

简体：原控制者转移角色并冻结释放环境；CastleEnv通过resume_episode接续，不Reset。核对回合及会话，未知种子为null；handoff返回交接信息，close可重复调用。

EN: This interface currently covers structured castle observations. RGB resume is explicitly unqualified. Actor and environment transfer are separate operations; transport failure after the actor transfer leaves `pending_handoff` for inspection, not a success result. Automatic recovery remains open.

繁體：目前支援城堡結構化觀測；RGB接續尚未驗收。角色與環境交接為分開操作；中途傳輸失敗保留pending_handoff供核對，不回傳成功，未實作自動復原。

简体：目前支持结构化城堡观测；RGB与中断自动恢复未验收，中途失败保留pending_handoff，不冒充成功。

EN: Native MCP → Gym → loaded DQN → MCP passed in one episode: ticks 0→10→20→30→40. Reward increments were 0.01, 0.01, 0.02, 0.01. Visited cells persisted, event cursors increased, and stale actor/environment sessions were rejected. Evidence: `fan-out/mcp-gym-handoff.json`, `gym-handoff-worker.json` and `mcp-gym-handoff-final.log`.

繁體：原生交接全程同一回合，tick至40；探索格及事件游標接續，舊角色與世界會話拒絕。各段獎勵為0.01、0.01、0.02、0.01，證據見上述路徑。

简体：原生交接同一回合到tick40，探索格与游标接续，旧会话拒绝；各段奖励及证据如上。

EN: Reproduce with gateway Python running `05-mcp-gateway/src/test/live_gym_handoff.py`; it starts the separate RL worker using the existing `fan-out/castle-policy` model. This is a handoff test, not a new policy-success evaluation.

繁體：用MCP應用Python執行上述腳本，另啟RL程序並載入既有策略；此為交接驗證，非新策略成功率評估。

简体：用MCP应用Python运行脚本，另启RL进程加载已有策略；此为交接测试，非策略成功率评估。
