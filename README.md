# Minecraft RL

EN: Seven base installation units and an optional Jev adapter share one control contract. The previous prototype is preserved in `example-mvp` as read-only reference. New work uses Ubuntu native processes and no Docker or sudo.

繁體：七個基礎安裝單位及選配Jev共用控制合約。舊原型保存在 `example-mvp`，僅作唯讀參考。新實作使用 Ubuntu 原生程序，不執行 Docker 或 sudo。

简体：七个基础安装单元及可选Jev共用控制合约。旧原型保存在 `example-mvp`，仅作只读参考。新实现使用 Ubuntu 原生进程，不执行 Docker 或 sudo。

| Directory / 目錄 / 目录 | Responsibility / 責任 / 职责 |
|---|---|
| 01-contracts-sdk | Protocol and types / 合約與型別 / 协议与类型 |
| 02-minecraft-runtime | Fabric simulation / 遊戲模擬 / 游戏模拟 |
| 03-control-platform | Routing and sessions / 路由與會話 / 路由与会话 |
| 04-rl-toolkit | Optional learning / 選配訓練 / 可选训练 |
| 05-mcp-gateway | MCP tools / MCP 工具 / MCP 工具 |
| 06-camera-runtime | Native rendering / 原生渲染 / 原生渲染 |
| 07-webui | Monitoring / 監察 / 监控 |
| 08-jev-adapter | Optional Jev decisions / 選配Jev決策 / 可选Jev决策 |
| 09-camera-debug | Camera-only debug text / 攝影端除錯文字 / 摄像端调试文字 |

EN: `todo.txt` records unfinished work. `doc/progress` covers all 47 requirements; 139/141 criteria pass; LAN and original larger capacity remain unverified. `text-coverage.txt` distinguishes real integration from test doubles. Local evidence is delivered through `fan-out`; logs and evidence are not committed.

繁體：`todo.txt` 記錄未完成項目，`doc/progress` 涵蓋47項需求，139/141條通過，LAN及原始較大容量未驗證。`text-coverage.txt` 區分真實整合與測試替身。證據經 `fan-out` 交付，日誌與證據不提交。

简体：`todo.txt` 记录未完成项目，`doc/progress` 覆盖47项需求，139/141条通过，LAN及原始更大容量未验证。`text-coverage.txt` 区分真实集成与测试替身。证据经 `fan-out` 交付，日志与证据不提交。
