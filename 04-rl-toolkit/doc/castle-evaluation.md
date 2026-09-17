# Castle evaluation / 城堡評估 / 城堡评估

EN: Requirement44 separates route completion, parameter updates and learned
policy success. The current runtime passes all four monster success gates;
the loaded DQN wins twenty of twenty evaluation episodes. This does not claim
learned potion combat or multiworld capacity.

繁體：第44項分開驗證程式路線、參數更新及策略成功。目前程式通過四種怪物
成功判定，載入DQN在二十個評估回合全部成功；未宣稱學會藥水戰鬥或多服容量。

简体：第44项分开验证程序路线、参数更新及策略成功。目前程序通过四种怪物
成功判定，载入DQN在二十个评估回合全部成功；未宣称学会药水战斗或多服容量。

| Evidence / 證據 / 证据 | Result / 結果 / 结果 |
|---|---|
| Scripted four-start routes / 四起點程式路線 / 四起点程序路线 | 20/20 |
| R-species success gates / 四種R終點 / 四种R终点 | 4/4; tick2; reward20 once |
| Exploration / 探索 / 探索 | 3 new cells: 0.03; revisit and stay: 0 |
| Recorded DQN training / 已記錄DQN訓練 / 已记录DQN训练 | 100000 transitions; parameter delta1513.308; finite loss |
| Training-stage evaluations / 訓練階段評估 / 训练阶段评估 | before0/20; random0/20; loaded20/20 |
| Current-runtime loaded policy / 目前程式載入策略 / 当前程序载入策略 | seed101–120: 20/20 |

EN: Native route, occupancy and loaded-policy regressions ran after the gate
fix. The parameter update and baseline comparisons are retained from the
original training run, not a new training claim. The current loaded evaluation
uses the same saved model and seeds, on world B.

繁體：終點修正後重跑原生路線、佔領及載入策略回歸。參數更新及基準比較保留
自原訓練紀錄，本次沒有重新訓練；B世界使用原模型與相同評估種子。

简体：终点修正后重跑原生路线、占领及载入策略回归。参数更新及基准比较保留
自原训练记录，本次没有重新训练；B世界使用原模型与相同评估种子。

```bash
04-rl-toolkit/.local-tool-app/venv/bin/python 04-rl-toolkit/src/test/live_routes.py
04-rl-toolkit/.local-tool-app/venv/bin/python 04-rl-toolkit/src/test/live_loaded_policy.py --instance b
```

EN: Local evidence: `fan-out/castle-goal-result.json`, `castle-routes.json`,
`occupancy-matrix-result.json`, `castle-learning/result.json`,
`loaded-policy-current.json` and `mc075-validation.json`.
繁體：上述檔案保存原生狀態、獎勵、學習及目前載入結果。
简体：上述文件保存原生状态、奖励、学习及当前载入结果。
