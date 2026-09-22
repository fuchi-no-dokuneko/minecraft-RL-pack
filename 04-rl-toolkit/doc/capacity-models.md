# Model workload / 模型負載 / 模型负载

EN: `--model dqn` adds CPU DQN inference, a tagged replay buffer and one
batch of 64 every four transitions after 1000. Structured observations use
MlpPolicy; RGB uses CnnPolicy with CompactRGB; --rgb-encoder nature selects NatureCNN. Each sampled world is a separate job/model.
This measures the declared workload, not learned policy success or a shared
multiworker learner. Existing `--model none` results retain their original scope.

繁體：`--model dqn`加入CPU推論、具身份的經驗池，1000筆後每四筆更新一批64筆。
結構化使用MlpPolicy，RGB使用CnnPolicy（CompactRGB或nature）；每個世界是獨立任務／模型。
此處量測指定負載，未代表策略達標或共用多worker學習器；舊none結果保留原範圍。

简体：`--model dqn`加入CPU推断、带身份的经验池，1000条后每四条更新一批64条。
结构化用MlpPolicy，RGB用CnnPolicy（CompactRGB或nature）；各世界为独立任务／模型。
此处量测指定负载，不代表策略达标或共用多worker学习器；旧none结果保留原范围。

```bash
04-rl-toolkit/.local-tool-app/venv/bin/python -m mc_rl.capacity \
  --world a --world b --model dqn --buffer-size 2048 \
  --output fan-out/capacity-model-two
# RGB / 圖片 / 图片: --observation rgb
```

EN: Step latency measures the environment call. Cycle time also includes
inference, replay and learning; throughput includes Reset. Terminal steps may
consume less than the quota. A full model workload requires replay entries,
at least one update and finite loss. Reports include model/optimizer tensor
bytes and replay array bytes; Python metadata remains included in sampler RSS.
The default 2048-entry buffer is an explicit capacity setting, not the
50000-entry castle-learning configuration. Swap is allowed.

繁體：Step延遲量測環境呼叫；循環時間另含推論、經驗池與學習，吞吐含Reset。
終止步進可少於配額。模型負載須有經驗資料、至少一次更新及有限loss。
報告列模型、優化器與經驗池陣列大小；Python附加資料列入程序RSS。
預設2048筆是容量設定，非城堡學習的50000筆；接受swap。

简体：Step延迟量测环境调用；循环另含推断、经验池与学习，吞吐含Reset。
终止步进可少于配额。模型负载须有经验、至少一次更新及有限loss。
报告列模型、优化器及经验池数组大小；Python附加数据计入RSS。
默认2048条为容量设置，并非城堡学习的50000条；接受swap。

EN: MC166: both modes passed1008 native transitions and two finite updates;
RGB had1008 unique frames. Evidence: `fan-out/mc166-learning-*.json`.

繁體：MC166兩模式各1008筆、兩次有限更新通過；RGB影格1008張不重複。

简体：MC166两模式各1008条、两次有限更新通过；RGB影格1008张不重复。
