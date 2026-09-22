# Player motion / 玩家移動 / 玩家移动

EN: MC160 passes 14 paired native cases, 35 ticks each: Human R/S walking,
jumping, sprinting, sneaking, wall collision, falling and shield walking match
a real `ClientPlayerEntity`. Position/velocity precision is 0.000001 block;
grounding, sprint and sneak flags also agree. Sneak and item-use input now
apply the native movement reductions. The original sneak failure begins at tick 2.

繁體：MC160通過14組原生對照，每組35 tick。人類R／S走路、跳躍、衝刺、潛行、
撞牆、墜落及持盾行走與真實原版客戶端玩家一致。位置與速度精度為0.000001格，
著地、衝刺及潛行旗標相等。已補上潛行與使用物品的原版減速；原失敗自tick2出現。

简体：MC160通过14组原生对照，每组35 tick。人类R／S走路、跳跃、冲刺、潜行、
撞墙、坠落及持盾行走与真实原版客户端玩家一致。位置与速度精度为0.000001格，
着地、冲刺及潜行标记相等。已补上潜行与使用物品的原版减速；原失败自tick2出现。

```bash
02-minecraft-runtime/build.sh build
06-camera-runtime/build.sh build
03-control-platform/.local-tool-app/venv/bin/python \
  03-control-platform/src/test/live_player_reference.py
```

EN: A hidden native reference client uses original keyboard processing and
physics. Between cases it waits for the fixture position/blocks, clears input
transients and pauses its body ticks. Actors use their shared input adapter
and native physics under SPRINT quota. S inputs enter its internal player layer.
The runner restores B and stops its reference client; other UI is preserved.

繁體：隱藏原版客戶端使用原版鍵盤及物理；案例間等待位置／方塊、清除暫態輸入
並暫停自身更新。角色使用共用輸入層及原版物理，S透過內部玩家層，在SPRINT配額
下執行。結束恢復B並關閉參考客戶端，保留其他UI。

简体：隐藏原版客户端使用原版键盘及物理；案例间等待位置／方块、清除暂态输入
并暂停自身更新。角色使用共用输入层及原版物理，S通过内部玩家层，在SPRINT配额
下执行。结束恢复B并关闭参考客户端，保留其他UI。

EN: Evidence: `fan-out/player-reference/`; original defect:
`fan-out/mc160-sneak-input-gap/`. Fixture errors are retained separately.
This selected matrix does not qualify all D2 water, diagonal or vehicle cases.

繁體：證據與原失敗如上；夾具錯誤另存。此選定矩陣未涵蓋全部D2水域、斜向及載具案例。

简体：证据与原失败如上；夹具错误另存。此选定矩阵未涵盖全部D2水域、斜向及载具案例。
