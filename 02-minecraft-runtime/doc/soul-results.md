# Soul results / 靈魂石結果 / 灵魂石结果

EN: Requirements18.1–18.3 pass native water, radius, competition and
transfer tests. Existing SoulPhysics isolates XP attraction, merging and
expiry; native experience-orb gravity, water and collision remain active.

繁體：第18.1–18.3項通過原生水流、半徑、競爭及轉移測試。既有
SoulPhysics隔離XP吸引、合併與到期，保留原生重力、水流與碰撞。

简体：第18.1–18.3项通过原生水流、半径、竞争及转移测试。既有
SoulPhysics隔离XP吸引、合并与到期，保留原生重力、水流与碰撞。

EN: Distances9.9/10/10.1 give true/true/false. Offsets(6,8,0),
(6,8.1,0),(0,10,0) give true/false/true. Ineligible players do not attract.
Tied competitors follow actor_uuid order and collect5 total; trade/drop
conserve5. 81 colocated souls retain81 after100ticks; one survives6001ticks.

繁體：距離9.9／10／10.1為真／真／假；位移(6,8,0)、(6,8.1,0)、
(0,10,0)為真／假／真。無資格玩家不能吸引；同距按UUID排序、只拾取
5粒，交易拋出守恆。同位置81粒經100tick不減；一粒經6001tick仍保留。

简体：距离9.9／10／10.1为真／真／假；位移(6,8,0)、(6,8.1,0)、
(0,10,0)为真／假／真。无资格玩家不能吸引；同距按UUID排序、只拾取
5粒，交易抛出守恒。同位置81粒经100tick不减；一粒经6001tick仍保留。

EN: Water moves a5-soul orb from x=.5 to7.552993 at tick100. Restart
preserves position, motion, age and count. Continued tick300 and fresh
same-seed replay both reach x=8.314389, count5; selected states match
within1e-6. Native fixed views show the open channel from above.

繁體：水流使5粒球從x=.5移至tick100的7.552993。重啟保留位置、速度、
年齡與數量；續跑與同種子重播至tick300均為x=8.314389、數量5，選定
狀態誤差≤1e-6。原生固定鏡頭從高處觀看水道。

简体：水流使5粒球从x=.5移至tick100的7.552993。重启保留位置、速度、
年龄与数量；续跑与同种子重放至tick300均为x=8.314389、数量5，选定
状态误差≤1e-6。原生固定镜头从高处观察水道。

```bash
for test in soul_boundaries soul_water souls soul_isolation soul_checkpoint; do
  03-control-platform/.local-tool-app/venv/bin/python "03-control-platform/src/test/live_${test}.py"
done
```

EN: Evidence in fan-out: soul-isolation-result.json, soul-checkpoint-result.json,
soul-boundaries-native.json, soul-water-native.json, live-soul-transfer.json,
soul-camera-result.json. Full C4 remains separate acceptance work.
繁體：上述證據含請求及實際結果；完整C4另驗。
简体：上述证据含请求及实际结果；完整C4另验。
