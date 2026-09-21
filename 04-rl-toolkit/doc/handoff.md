# Episode handoff / 回合交接 / 回合交接

EN: The outgoing controller transfers the actor and releases the environment as FROZEN. Create CastleEnv, then call `resume_episode(actor_uuid, actor_session_id, episode_id=..., seed=...)`. It verifies the episode and sessions without Reset. `handoff(controller_id)` transfers the actor, releases the environment and returns a ticket; close is idempotent.

繁體：原控制者轉移角色並以FROZEN釋放環境；建立CastleEnv後呼叫resume_episode。接口核對回合、存活女巫及會話，不執行Reset；未知種子為null。handoff轉移角色、釋放環境並回傳交接資料，close可重複呼叫。

简体：原控制者转移角色并冻结释放环境；CastleEnv通过resume_episode接续，不Reset。核对回合及会话，未知种子为null；handoff返回交接信息，close可重复调用。

EN: CastleEnv and RgbEnv both resume the same castle episode. RgbEnv synchronizes a fresh frame without advancing simulation. Actor and environment transfer are separate operations. Repeat handoff with the same target after a transport failure: pending_handoff retains phases and stable request IDs. Expired leases reject recovery; close and Reset a fresh environment.

繁體：CastleEnv與RgbEnv可接續同一城堡回合；RgbEnv同步新影格而不推進模擬。角色及世界分階段交接；失聯後以相同目標重試，pending_handoff保留階段及固定請求ID。租約過期拒絕恢復，關閉後建立新環境Reset。

简体：支持结构化及RGB接续；失联后同目标重試，pending_handoff保留阶段及请求ID；租约过期拒绝恢复，关闭后新建环境Reset。

EN: Native MCP → Gym → loaded DQN → MCP passed in one episode: ticks 0→10→20→30→40. Rewards, visited cells and cursors continued; stale sessions were rejected. Evidence: `fan-out/mcp-gym-handoff.json`, `gym-handoff-worker.json` and `mcp-gym-handoff-final.log`.

繁體：原生交接全程同一回合，tick至40；探索格及事件游標接續，舊角色與世界會話拒絕。各段獎勵為0.01、0.01、0.02、0.01，證據見上述路徑。

简体：原生交接同一回合到tick40，探索格与游标接续，旧会话拒绝；各段奖励及证据如上。

EN: Run gateway Python with `05-mcp-gateway/src/test/live_gym_handoff.py`; it uses `fan-out/castle-policy` model.

繁體：用MCP應用Python執行上述腳本，另啟RL程序並載入既有策略；此為交接驗證，非新策略成功率評估。

简体：用MCP应用Python运行脚本，另启RL进程加载已有策略；此为交接测试，非策略成功率评估。

EN: RGB MCP → Gym → MCP passed at ticks 0→10→20→30, with an unchanged frozen frame. See [render clock evidence](../../06-camera-runtime/doc/render-clock.md).

繁體：RGB交接至tick30通過，凍結影格相等；證據如連結。

简体：RGB交接到tick30通过，冻结影格相等；证据见链接。
