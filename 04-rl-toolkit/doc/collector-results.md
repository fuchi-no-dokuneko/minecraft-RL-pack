# Collector acceptance / 採樣驗收 / 采样验收

EN: Native Gymnasium and SB3 checks PASS, with 1,000 valid steps in the declared space. Two seeded 50-tick replays match all learning info while retaining different real episode IDs. Two JVMs automatically reset at tick 2,000: terminal records retain the completed episode; the following records use new episodes at ticks 0–10.

繁體：原生Gymnasium及SB3通過，千次Step符合空間；兩次50tick重放完全相等且保留不同回合身份。雙JVM於tick2000自動Reset，終止資料屬舊回合，後續資料屬新回合tick0–10。

简体：两种检查器及千次Step通过；重放相等且身份正确。双世界自动Reset后，终止与新回合数据没有混淆。

| Native case / 原生案例 / 原生案例 | Result / 結果 / 结果 |
|---|---|
| DQN | 448 transitions; 256 retained ring entries checked; 2 terminal transitions |
| PPO | 448 transitions; all 448 rollout tags checked; 2 terminal transitions |
| Custom / 自訂 / 自定义 | 32 sampled transitions retain distinct request IDs |
| Stale control / 舊控制權 / 旧控制权 | Rejected; buffer stays 16; stale metadata unavailable; recovery grows to 32 |
| MCP → Gym → policy → MCP | Same episode, ticks 0→10→20→30→40; cursors and visited cells preserved |

EN: DQN/PPO parameters changed. This short collector test makes no policy success or capacity claim. Reproduce with module 04 application Python and `src/test/live_handoff_reset.py`, `live_env.py`, `live_collector.py`, `live_collector_fault.py`. Handoff uses module 05 Python and `src/test/live_gym_handoff.py`. Both native worlds must be running and free of control leases.

繁體：兩模型參數有更新；本次短測不代表策略達標或容量。使用04應用Python執行上述測試；MCP交接使用05。雙服需已啟動且無其他控制租約。

简体：参数更新不代表策略或容量通过；使用对应应用Python重现，双服需运行且无控制占用。

EN: Evidence under root `fan-out/`: `gym-collector-reset.json`, `gym-collector-1000.log`, `collector-result.json`, `collector-DQN.json`, `collector-PPO.json`, `collector-native-final.log`, `collector-fault.json` and `mcp-gym-collector-handoff.log`. RGB handoff is covered separately by the camera report. Full C4 and transport/restart recovery remain open.

繁體：證據如上，保留原失敗。圖片交接另見相機報告；完整C4及傳輸／重啟復原仍未完成。

简体：证据如上，图像交接另见相机报告；完整C4和传输／重启恢复仍待完成。
