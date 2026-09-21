# Registration / 註冊 / 注册

EN: MC118 restarted the control platform while two native worlds remained frozen. Both JVM PIDs, incarnations, episodes, ticks and Actor states stayed unchanged. Independent world process groups now survive platform shutdown; InstanceManager still owns explicit world shutdown.

繁體：MC118重啟控制平台，兩個凍結世界的JVM、世代、回合、tick及角色狀態不變。獨立世界程序群組保留，關服仍由InstanceManager管理。

简体：MC118重启控制平台，两个冻结世界的JVM、世代、回合、tick及角色状态不变。独立世界进程组保留，关服仍由InstanceManager管理。

EN: WORLD_REGISTERED events copy their payload. Native SSE replay retained the original BUILTIN Actors and tick0 after acquiring a witch and advancing one tick. Previously, later snapshots mutated registration history through a shared dictionary.

繁體：註冊事件複製內容；接管女巫及步進後，SSE仍回傳原來BUILTIN角色及tick0。修正共用字典造成歷史變動。

简体：注册事件复制内容；接管女巫并步进后，SSE仍返回原来BUILTIN角色及tick0。修复共享字典造成历史变动。

EN: Control/full worlds exposed eight/ten modules and 15/18 capabilities matching the shared schemas and native effective settings. Disabling storage removed its capability, rejected withdrawal without state changes, and preserved stock. Re-enabling allowed one withdrawal; the other world remained unchanged. MC131 repeated the assembly cases and passed Gym/MCP/native revival parity; see ../../02-minecraft-runtime/doc/revival-sources.md. Other feature switches remain unqualified.

繁體：控制及完整組合分別登記八／十模組、15／18能力，schema及有效設定相符。停用儲物拒絕交易且保留物品，恢復後取物一次；另一世界不變。MC131重測組合及通過三來源復活；其他功能開關尚未驗證。

简体：控制及完整组合分别登记八／十模块、15／18能力，schema和有效设置相符。停用储物拒绝交易并保留物品，恢复后取物一次；另一世界不变。MC131重测组合及通过三来源复活；其他功能开关尚未验证。

```bash
PYTHONPATH=03-control-platform/src/test \
03-control-platform/.local-tool-app/venv/bin/python \
03-control-platform/src/test/live_registration_history.py
PYTHONPATH=03-control-platform/src/test \
03-control-platform/.local-tool-app/venv/bin/python \
03-control-platform/src/test/live_capability_matrix.py
```

EN / 繁 / 简: Evidence / 證據 / 证据: `fan-out/registration-history-result.json`, `capability-matrix-result.json`, `mc118-validation.json`; 57 checks passed / 檢查通過 / 检查通过.
