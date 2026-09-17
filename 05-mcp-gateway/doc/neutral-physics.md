# Waiting control / 等待控制 / 等待控制

EN: Two native world-B cases use the real HTTPS MCP SDK to acquire environment and witch sessions. Each submits 100 one-tick Steps with empty actor actions. Every returned actor remains EXTERNAL_WAIT without autonomous drinking or potion throws. Heartbeats retain ownership. A 1.2-second wall-clock wait preserves tick 0 and actor state. The MCP environment has no PyTorch installation.

繁體：兩個世界B原生案例透過HTTPS MCP SDK取得世界與女巫會話，各提交100次空動作Step(1)。每次回覆保持EXTERNAL_WAIT，無自行飲用或投藥；心跳維持會話。牆鐘等待1.2秒期間tick0與角色狀態相等，MCP環境未安裝PyTorch。

简体：两个世界B原生案例通过HTTPS MCP SDK取得世界与女巫会话，各提交100次空动作Step(1)。每次回复保持EXTERNAL_WAIT，无自行饮用或投药；心跳维持会话。等待1.2秒期间tick0与角色状态相等，MCP环境未安装PyTorch。

EN: PASS: an actor falls from y64 to y62, stays above the floor and retains its XZ position. In the lava case, health falls from 200 to 160 with tick-stamped damage. Both cases refill each potion to one at tick 100. The fixture uses 200 health and a 100-tick refill interval. The first test incorrectly required displacement on tick 1; native evidence shows downward velocity on tick 1 and displacement on tick 2. The corrected test checks falling velocity, landing and collision bounds.

繁體：通過：角色從y64落至y62、未穿地、XZ不變；熔岩案例生命200變160，傷害附tick；兩組於tick100補給各一瓶。夾具採200生命、100tick補給。首次測試錯誤要求tick1位移；原生紀錄為tick1產生下落速度、tick2位移，已改驗速度、落地與碰撞邊界。

简体：通过：角色从y64落至y62，未穿地且XZ不变；熔岩生命200变160，伤害带tick；两组于tick100各补一瓶。首次测试误要求tick1位移；原生记录在tick1产生速度、tick2位移，已修正断言。

```bash
PYTHONPATH=03-control-platform/src/test 05-mcp-gateway/.local-tool-app/venv/bin/python 05-mcp-gateway/src/test/live_neutral_physics.py
```

EN / 繁 / 简: Evidence / 證據 / 证据: `fan-out/mcp-neutral-complete.log`, `mcp-neutral-results.json`, `mcp-neutral-trace.json`. Initial assertion / 原斷言 / 原断言: `fan-out/mcp-neutral-first/`. Full control matrix remains partial / 完整控制矩陣仍未完成 / 完整控制矩阵仍未完成。
