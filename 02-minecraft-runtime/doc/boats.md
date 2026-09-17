# Actor boats / 角色船隻 / 角色船只

EN: Registered server Human Actors can drive native boats. Their movement
input becomes native paddle input; the server invokes vanilla buoyancy,
friction, turning and collision once per world tick. Ordinary players retain
their normal movement authority. FROZEN also stops the mounted entity tree.

繁體：已登記的服務端人類角色可駕駛原生船，移動輸入轉成原版划槳輸入。
伺服器依世界tick執行原版浮力、阻力、轉向及碰撞；一般玩家保持原本移動權。
凍結同時停止乘具與乘客實體樹。

简体：已登记的服务端人类角色可驾驶原生船，移动输入转成原版划桨输入。
服务器依世界tick执行原版浮力、阻力、转向及碰撞；普通玩家保持原本移动权。
冻结同时停止乘具与乘客实体树。

```bash
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_boat_steering.py
```

EN: The native test places and boards a boat, checks quotas 1/10/100, forward,
reverse and turning inputs, then compares selected states across ordinary
20-TPS stepping and two SPRINT replays at 0.000001-block tolerance. Frozen
wall-clock waits must leave boat and rider states unchanged. This is bounded
boat testing; other mounts, mounted reload and complete player parity remain
pending. The initial fixture placed a hull across the bank; that rejected
placement is retained under `fan-out/boat-steering-bank-collision/`.

繁體：實機測試放船上船、配額1/10/100、前進倒退及轉向，再比較一般20TPS
步進與兩次SPRINT的選定狀態，位置容差0.000001格。牆鐘等待時船及乘客
必須保持凍結。其他乘具、騎乘重載及完整玩家對照待驗；初始夾具船身跨岸
造成的放置拒絕保留於上述證據目錄。

简体：实机测试放船上船、配额1/10/100、前进倒退及转向，再比较普通20TPS
步进与两次SPRINT的选定状态，位置容差0.000001格。墙钟等待时船及乘客
必须保持冻结。其他乘具、骑乘重载及完整玩家对照待验；初始夹具船身跨岸
造成的放置拒绝保留于上述证据目录。

EN: Results and full requests: `fan-out/boat-steering-result.json` and
`fan-out/boat-steering-trace.json`.
繁體：上述檔案保存結果與完整請求。
简体：上述文件保存结果与完整请求。
