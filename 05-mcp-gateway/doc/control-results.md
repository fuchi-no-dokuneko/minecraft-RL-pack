# MCP control / MCP控制 / MCP控制

EN: Requirement 07 uses the real HTTPS MCP service. The caster acquires both sessions, observes, moves ten ticks, casts REVIVE and steps until four native monster species revive. Two ACTOR_ACTION events link the move and potion request to both control sessions and the server thread. Potion throw, impact and revival join through request_id; two potion retries do not repeat the throw.

繁體：需求07使用真實HTTPS MCP。女巫取得角色及世界會話，觀察、移動十tick、投復活藥並步進至四種怪物復活。兩個ACTOR_ACTION事件連結請求、兩種會話及遊戲執行緒；投擲、命中及復活以request_id對應，兩次重送不重複投藥。

简体：需求07使用真实HTTPS MCP。女巫取得角色及世界会话，观察、移动十tick、投复活药并步进至四种怪物复活。两个ACTOR_ACTION事件连接请求、两种会话及游戏线程；投掷、命中及复活以request_id对应，两次重送不重复投药。

EN: MCP-to-Gym-to-loaded-policy-to-MCP handoff continues the same episode through tick 40. Old actor/environment sessions are rejected. Two 100-tick EXTERNAL_WAIT cases preserve neutral inputs while gravity, collision, lava damage and potion refill continue: the pit settles at y62; the lava case ends at health160/200. Frozen wall-clock waiting leaves tick and actors unchanged. Interrupted handoff and complete capability matrices remain separate requirements.

繁體：MCP、Gym、載入策略再回MCP延續同回合至tick40，舊會話被拒絕。兩個百tick等待案例維持零輸入並保留重力、碰撞、熔岩傷害及補給；坑底停於y62，熔岩生命為160/200。凍結等待不推進tick。中斷交接及完整能力矩陣另驗。

简体：MCP、Gym、载入策略再回MCP延续同回合至tick40，旧会话被拒绝。两个百tick等待案例维持零输入并保留重力、碰撞、熔岩伤害及补给；坑底停于y62，熔岩生命为160/200。冻结等待不推进tick。中断交接及完整能力矩阵另验。

EN / 繁 / 简: Run / 執行 / 执行 `src/test/live_revive_tool.py`, `live_handoff.py`, `live_gym_handoff.py`, `live_neutral_physics.py` with this module's venv. From root set `PYTHONPATH=03-control-platform/src/test:05-mcp-gateway/src/test`.

EN / 繁 / 简: Evidence / 證據 / 证据: `fan-out/mcp-revive-tool-result.json`, `mcp-revive-tool-trace.json`, `mcp-handoff.json`, `mcp-gym-handoff.json`, `mcp-neutral-results.json`, `mcp-neutral-trace.json`.
