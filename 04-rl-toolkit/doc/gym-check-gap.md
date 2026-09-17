# Checker gap / 檢查器缺口 / 检查器缺口

EN: Current raw Gymnasium `check_env` is FAIL: it requires identical step info after two resets with the same seed/action. Our required episode IDs and event cursors differ. SB3 interface checking is PASS. Two native 50-tick replays passed exact comparison of observations, rewards, flags and task info; their episode IDs correctly differed.

繁體：目前原始Gymnasium檢查為FAIL，因同seed重置後的step info包含不同回合ID及事件游標。SB3介面檢查通過；兩次各50tick的原生觀測、獎勵、旗標及任務資料完全相等，回合ID按合約不同。

简体：原始Gymnasium检查为FAIL，step info中的回合ID及游标不同。SB3接口通过；两次50tick的游戏观测、奖励、标志与任务数据相等，回合ID按合同不同。

EN: No nondeterministic flag or checker patch was applied. The [official definition](https://gymnasium.farama.org/api/registry/#gymnasium.register) concerns environment state; it would not establish gameplay determinism. The original failure remains in `fan-out/gym-handoff-reset-before-metadata.log`; classified results and full replay values are in `fan-out/gym-handoff-reset.json`.

繁體：未啟用非確定性旗標或修改檢查器。官方定義涉及遊戲狀態，不能用作確定性證據。保留原失敗及完整重放結果，路徑如上。

简体：没有开启非确定性标志或修改检查器；保留原失败及完整重放记录。

EN: Reproduce: application Python runs `04-rl-toolkit/src/test/live_handoff_reset.py`. It exits 1 while the raw checker fails, even when SB3 and selected replay pass. Next experiment: evaluate an explicit learning-view wrapper that keeps operational provenance in the collector, and verify every replay-buffer transition retains its real world/episode identity. This design is not implemented or accepted yet. Full C4 and vanilla-system determinism remain open.

繁體：執行上述案例；原始檢查失敗時退出碼保持1。下一實驗為明確的學習視圖與採樣器來源資料分工，逐筆核對經驗池仍保留真實世界/回合身份；尚未實作或驗收。完整C4及原版系統確定性未完成。

简体：原始检查失败时脚本退出1。下一实验为学习视图与采样器来源数据分工，并逐笔核对经验池身份；尚未实施，完整C4与原版确定性仍未完成。
