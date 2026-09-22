# Compact RGB / 精簡RGB / 精简RGB

EN: MC169 stopped after 356.59s and 1279 valid transitions. CPU NatureCNN
updates took a median2162ms; recent throughput was1.43/s. This short diagnostic
does not qualify as a completed capacity test. Raw evidence remains in
`fan-out/mc169-one-rgb/`. No simulation rules changed.

繁體：MC169於356.59秒、1279筆後停止；NatureCNN更新中位數2162ms，
近期吞吐1.43筆／秒。此短測未取得完整容量資格，證據保留原目錄；遊戲規則不變。

简体：MC169于356.59秒、1279条后停止；NatureCNN更新中位数2162ms，
近期吞吐1.43条／秒。短测不具完整容量资格，证据保留原目录；游戏规则不变。

EN: `--rgb-encoder compact` uses learned3→8→16 channel convolutions with
stride4 and4×4 adaptive pooling; `nature` retains NatureCNN. Both receive the
full256×256 RGB input and use SB3 normalization. Compact parameters occupy
181672bytes, optimizer tensors181712bytes. Architecture is a declared
capacity setting; this test makes no learned-policy success claim.

繁體：compact採3→8→16通道、步幅4卷積與4×4池化；nature保留原架構。
完整256×256輸入及SB3正規化不變。參數181672bytes、優化器181712bytes。
架構列入容量設定，結果不代表策略成功率。

简体：compact采用3→8→16通道、步幅4卷积与4×4池化；nature保留原架构。
完整256×256输入及SB3归一化不变。参数181672bytes、优化器181712bytes。
架构列入容量设置，结果不代表策略成功率。

EN: MC170 passed1008 native transitions/unique frames, two finite updates,
parameter delta1.89789 and256/256 replay identities. A separate four-step
fixture passed one update, exact tensor/prediction save/load equality and a
post-load native action at tick50. Its learning_starts=0 applies only to that
fixture; capacity retains1000. Evidence: `fan-out/mc170-learning-rgb.json`
and `fan-out/mc170-compact-reload.json`.

繁體：MC170通過1008筆／張、兩次有限更新、參數差1.89789及全部經驗身份。
另以四步測試完成更新、存載張量與預測相等、載入後tick50原生動作。
短測learning_starts=0；容量仍為1000。

简体：MC170通过1008条／帧、两次有限更新、参数差1.89789及全部经验身份。
另以四步验证更新、存载张量与预测相等、载入后tick50原生动作。
短测learning_starts=0；容量仍为1000。

EN: The camera assertion now includes the existing castle border inset0.35.
The initial incorrect expectation is preserved in `fan-out/mc170-camera-boundary-before/`.

繁體：鏡頭核對加入既有邊界內縮0.35；原錯誤預期及失敗證據保留。

简体：镜头核对加入既有边界内缩0.35；原错误预期及失败证据保留。
