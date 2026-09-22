# Pooled RGB / 池化圖片 / 池化图片

EN: `--rgb-encoder pooled` selects PooledRGB. It receives the complete
256×256 RGB observation, uses SB3 normalization, average-pools by4, then
applies8/16-channel3×3 stride2 convolutions and4×4 adaptive pooling.
The256-feature output feeds the same64/64 Q head. Pooling reduces internal
spatial detail and computation; this capacity setting does not establish
learned-policy success. CompactRGB and NatureCNN remain available.

繁體：pooled接收完整256×256RGB，經SB3正規化、四倍平均池化、8／16通道卷積及4×4池化，
256維特徵接相同64／64動作網絡。此設定減少內部空間細節及計算，不代表策略成功率；舊模型保留。

简体：pooled接收完整256×256RGB，经SB3归一化、四倍平均池化、8／16通道卷积及4×4池化，
256维特征接相同64／64动作网络。此设置减少内部空间细节及计算，不代表策略成功率；旧模型保留。

EN: MC177 passed1008 native transitions/unique frames, two finite updates,
parameter delta0.71808 and256/256 replay identities. Parameters occupy
178600bytes; optimizer tensors178640bytes. A separate four-step fixture
passed one update, exact saved/loaded tensors and predictions, and a native
post-load action at tick50. Evidence: `fan-out/mc177-pooled-learning.json`
and `fan-out/mc177-pooled-reload.json`. Its learning_starts=0 applies only
to the reload fixture; capacity uses1000.

繁體：MC177通過1008筆／張、兩次有限更新、參數差0.71808及256筆身份核對。
參數178600bytes，優化器178640bytes。另驗證存載張量與預測相等，載入後執行至tick50。
只有存載短測的learning_starts為0；容量仍為1000。

简体：MC177通过1008条／帧、两次有限更新、参数差0.71808及256条身份核对。
参数178600bytes，优化器178640bytes。另验证存载张量与预测相等，载入后执行至tick50。
仅存载短测的learning_starts为0；容量仍为1000。

EN: `--torch-threads N` records CPU parallelism; default1. CompactRGB
diagnostics achieved only3.64/3.67 samples/s after learning began at1 thread,
and3.55/3.70 at2 threads. Faster initial collection must not hide that deficit.
These are SMOKE_ONLY; see `fan-out/mc176-learning-phase-comparison.json`.

繁體：torch-threads設定CPU執行緒，預設1。Compact開始學習後，1執行緒為3.64／3.67筆每秒，
2執行緒為3.55／3.70；不能用初段較快採樣掩蓋缺額，短測不作容量通過。

简体：torch-threads设置CPU线程，默认1。Compact开始学习后，1线程为3.64／3.67条每秒，
2线程为3.55／3.70；不能用初段较快采样掩盖缺额，短测不作容量通过。

```bash
04-rl-toolkit/.local-tool-app/venv/bin/python -m mc_rl.capacity \
 --world a --world b --model dqn --observation rgb --rgb-encoder pooled \
 --buffer-size 2048 --torch-threads 1 --output fan-out/capacity-pooled-two
```
