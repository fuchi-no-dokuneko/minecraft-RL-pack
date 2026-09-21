# Player environment / 玩家環境 / 玩家环境

EN: Server Human R/S now settle movement through vanilla `handleFall` and
fall-advancement tracking. Vanilla ServerPlayerEntity normally receives this
work from movement packets; its ordinary `fall` override is empty. Server
Actors have no player client supplying those packets. Before this fix, the
native five-block trapdoor test landed Human S at full health with no damage.

繁體：服務端人類R/S移動後呼叫原版`handleFall`及墜落成就追蹤。原版服務端
玩家通常由移動封包觸發這段處理，`fall`覆寫為空；Actor沒有玩家客戶端送包。
修正前，五格活板門落坑實測人類S落地仍滿血且無傷害事件。

简体：服务端人类R/S移动后调用原版`handleFall`及坠落成就追踪。原版服务端
玩家通常由移动封包触发这段处理，`fall`覆写为空；Actor没有玩家客户端送包。
修正前，五格活板门落坑实测人类S落地仍满血且无伤害事件。

```bash
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_player_fall.py
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_player_water.py
```

EN: Native R/S five-block falls each lose two health. Underwater, air is 200 at
tick 100; drowning removes two health at ticks 320 and 340. Human R swims,
surfaces with jump input and restores air to 300. Selected states match in
20-TPS stepping and two SPRINT replays; frozen waits change no physiology.
`body` exposes air, maximum air, fall distance, grounding, submersion, swimming
and gliding state. [Gliding](gliding.md) now has separate evidence. Full client-player
parity and other abilities remain pending; these cases do not qualify the entire matrix.

繁體：R/S原生五格墜落各扣兩點生命。水下tick100氧氣200，tick320及340各扣
兩點溺水傷害。R可游泳、跳躍上浮並回復氧氣300。一般20TPS步進與兩次SPRINT
選定狀態相等，凍結等待不變。`body`提供氧氣、墜落距離、著地、浸水、游泳及
滑翔狀態；滑翔另有證據，完整真人玩家對照及其他能力仍待驗。

简体：R/S原生五格坠落各扣两点生命。水下tick100氧气200，tick320及340各扣
两点溺水伤害。R可游泳、跳跃上浮并恢复氧气300。普通20TPS步进与两次SPRINT
选定状态相等，冻结等待不变。`body`提供氧气、坠落距离、着地、浸水、游泳及
滑翔状态；滑翔另有证据，完整真人玩家对照及其他能力仍待验。

EN: Results: `fan-out/player-fall-result.json`, `player-water-result.json` and
their request traces. Initial failure: `fan-out/player-fall-missing-settlement/`.
繁體：上述結果與請求軌跡保存實測；初始失敗另存目錄。
简体：上述结果与请求轨迹保存实测；初始失败另存目录。
