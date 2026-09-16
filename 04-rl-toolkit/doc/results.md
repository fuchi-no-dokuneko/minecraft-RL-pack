# Learning results / 學習結果 / 学习结果

EN: On 2026-09-16, the Table E DQN run completed 100,000 real Minecraft transitions with seed 11. Greedy evaluation on seeds 101–120 succeeded 20/20 after loading, versus 0/20 before training and 0/20 for the same-seed random baseline. The parameter absolute-difference sum was 1513.3085 and final loss 0.00174189. The run used one CPU model and world B, incarnation 10; training took 1240.60 seconds. This is learning evidence, not the prescribed multiworld capacity benchmark.

繁體：2026-09-16 的表 E DQN 實測完成十萬筆真實 Minecraft 轉移，種子 11。載入模型後，在種子 101–120 的評估成功 20/20；訓練前與同種子隨機基準均為 0/20。參數差值總和 1513.3085，最終 loss 0.00174189。使用 CPU 及世界 B 第十世代，訓練耗時 1240.60 秒；此為學習證據，並非多服容量驗收。

简体：2026-09-16 的表 E DQN 实测完成十万笔真实 Minecraft 转移，种子 11。加载模型后，在种子 101–120 的评估成功 20/20；训练前与同种子随机基准均为 0/20。参数差值总和 1513.3085，最终 loss 0.00174189。使用 CPU 及世界 B 第十世代，训练耗时 1240.60 秒；此为学习证据，不是多服容量验收。

EN: Root `fan-out/castle-learning` contains settings, all 60 evaluation records and the model. Full transition provenance is in `data/train/castle-20260916-225710/transitions.jsonl`. Training source: `70050ef`; native runtime: `ab628fa`. PPO and the custom REINFORCE adapter each updated on 128 real transitions, saved/loaded and produced 100 matching valid actions; their strategy success rates are NOT_TESTED. See root `fan-out/model-adapters.json`.

繁體：根目錄 `fan-out/castle-learning` 含設定、六十回合評估及模型。完整轉移紀錄位於 `data/train/castle-20260916-225710`。訓練來源 `70050ef`，原生模組 `ab628fa`。PPO 與自訂 REINFORCE 各完成 128 筆更新、匯出載入及百次動作一致性；其策略成功率未驗收。

简体：根目录 `fan-out/castle-learning` 含配置、六十回合评估及模型。完整转移记录位于 `data/train/castle-20260916-225710`。训练来源 `70050ef`，原生模块 `ab628fa`。PPO 与自定义 REINFORCE 各完成 128 笔更新、导出加载及百次动作一致性；其策略成功率未验收。
