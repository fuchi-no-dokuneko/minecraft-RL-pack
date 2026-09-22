# Strided RGB / 圖片取樣 / 图片采样

EN: `--rgb-encoder strided` selects StridePolicy. The server, frame identity
checks and replay retain256×256×3 uint8 RGB. Inside each Q network, every
fourth pixel is selected before float conversion and normalization. The
64×64 tensor feeds8/16-channel convolutions,4×4 pooling and a64/64 Q head.
This reduces allocation and spatial detail; it does not prove RGB policy
success. Compact, pooled and Nature encoders remain available.

繁體：strided保留256×256 RGB觀測、身份檢查及原始回放；Q網絡在轉浮點及正規化前，
每四像素取一點，再以64×64內部張量執行卷積。減少配置及空間細節，不代表圖片策略成功。
既有compact、pooled及Nature模型保留。

简体：strided保留256×256 RGB观测、身份检查及原始回放；Q网络在转浮点及归一化前，
每四像素取一点，再以64×64内部张量执行卷积。减少分配及空间细节，不代表图片策略成功。
既有compact、pooled及Nature模型保留。

EN: MC179 passed1008 native transitions/unique frames, two finite updates,
parameter delta0.81600 and256/256 replay identities. Parameter/optimizer
tensors occupy178600/178640bytes. A separate short reload fixture passed
one update, equal saved/loaded tensors and predictions, and a native action
through tick50. Its learning_starts=0 applies only to reload; capacity uses1000.
Evidence: `fan-out/mc179-strided-learning.json` and
`fan-out/mc179-strided-reload.json`. Full capacity is evaluated separately.

繁體：MC179通過1008影格、兩次有限更新、參數差0.81600及256筆身份核對。
參數／優化器為178600／178640bytes；短測驗證存載張量與預測相等，載入後至tick50。
只有存載短測提前學習，容量仍在1000筆後開始；完整容量另行判定。

简体：MC179通过1008帧、两次有限更新、参数差0.81600及256条身份核对。
参数／优化器为178600／178640bytes；短测验证存载张量与预测相等，载入后至tick50。
仅存载短测提前学习，容量仍在1000条后开始；完整容量另行判定。

```bash
04-rl-toolkit/.local-tool-app/venv/bin/python -m mc_rl.capacity \
 --world a --world b --model dqn --observation rgb --rgb-encoder strided \
 --buffer-size 2048 --torch-threads 1 --output fan-out/capacity-strided-two
```
