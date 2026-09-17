# Checker correction / 檢查器修正 / 检查器修正

EN: MC049 exposed a FAIL in raw Gymnasium `check_env`: step info included a fresh episode UUID and event cursor after each seeded Reset. The original failure remains in `fan-out/gym-handoff-reset-before-metadata.log` and `fan-out/gym-handoff-reset.json`.

繁體：MC049原始Gymnasium檢查FAIL，因同seed重置後step info含新回合ID及事件游標。原失敗日誌及JSON保留於上述路徑。

简体：MC049检查失败源于重置后的新回合身份与游标；保留原始失败文件。

EN: The production Gym interface now returns repeatable game info; collectors retain real provenance separately and attach it to completed training records. Current native Gymnasium and SB3 checkers both PASS. Two 50-tick replays match observations, reward, flags and every info field while their provenance correctly has different episode IDs. No nondeterministic flag or checker patch is applied. This qualifies the selected castle interface, not all Minecraft physics or full C4 Reset.

繁體：正式Gym介面回傳可重放遊戲資料，採樣器另外保存來源並附於訓練紀錄。目前原生Gymnasium與SB3皆PASS；兩次50tick的觀測、獎勵、旗標及全部info相等，來源回合ID正確不同。未修改檢查器或非確定性旗標；仍不代表全部物理或完整C4已驗收。

简体：正式Gym接口及采样器分工后，两种检查器均通过；两次重放相等且真实回合身份不同。完整物理与C4仍待验证。

EN: Reproduce from root: `04-rl-toolkit/.local-tool-app/venv/bin/python 04-rl-toolkit/src/test/live_handoff_reset.py`. Results: `fan-out/gym-collector-reset.json` and `.log`. See [transition contract](transitions.md) and [collector results](collector-results.md).

繁體：根目錄執行上述指令；結果與採樣驗收如連結。

简体：在根目录执行上述命令；结果与采样验收见链接。
