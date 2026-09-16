# Castle training / 城堡訓練 / 城堡训练

EN: Install learning dependencies, start world B, then run the commands below from the project root. The job uses the exact Table E budget and records baseline/random/loaded evaluations separately. Episode seeds come from Gym's seeded RNG; later episodes cover all four starts. A model update is distinct from policy acceptance.

繁體：安裝學習依賴並啟動世界 B 後，在專案根目錄執行以下指令。工作使用表 E 預算，分開記錄訓練前、隨機與載入策略評估。回合種子由 Gym 種子亂數產生，後續回合涵蓋四起點；模型更新與策略達標分開判定。

简体：安装学习依赖并启动世界 B 后，在项目根目录执行以下命令。工作使用表 E 预算，分别记录训练前、随机与加载策略评估。回合种子由 Gym 种子随机数产生，后续回合覆盖四起点；模型更新与策略达标分别判定。

```bash
04-rl-toolkit/install-learning.sh
04-rl-toolkit/train.sh
04-rl-toolkit/train.sh --status
04-rl-toolkit/train.sh --stop
```

EN: Settings: `config/content-config/castle-training.json` and `training-job.yaml`. Outputs: `data/train/console.log` and timestamped directories containing inputs, progress, transitions, models and evaluations. Every 1,000 transitions creates a checkpoint. Stopping a process does not produce a passing result. Root `fan-out/gym-current.log` records the current 1,000-step environment check.

繁體：設定位於 `config/content-config`；輸出位於 `data/train`，包含日誌、輸入、進度、轉移、模型及評估。每千筆保存檢查點。停止程序不代表驗收通過。新版千次步進結果位於根目錄 `fan-out/gym-current.log`。

简体：设置位于 `config/content-config`；输出位于 `data/train`，包含日志、输入、进度、转移、模型及评估。每千笔保存检查点。停止进程不代表验收通过。新版千次步进结果位于根目录 `fan-out/gym-current.log`。
