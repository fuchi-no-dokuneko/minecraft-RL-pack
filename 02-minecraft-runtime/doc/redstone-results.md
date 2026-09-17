# Native results / 原生結果 / 原生结果

EN: Six circuits passed three 100-tick replays in each of reference, PLAY and SPRINT: nine exact trace comparisons. Every trace contains 101 snapshots, 189 block mutation/notification events and 111 pending-update entries. Comparator outputs include 0/1/15; both piston extension and retraction occur. The reference loads only Fabric API and the passive collector, without the Runtime.

繁體：六組電路在對照、PLAY、SPRINT各重播三次100tick，九組逐tick比較全部相等。每組包含101快照、189次方塊寫入／通知及111項待執行更新；比較器涵蓋0／1／15，兩種活塞完成伸縮。對照只載入Fabric API及被動採集器。

简体：六组电路在对照、PLAY、SPRINT各重播三次100tick，九组逐tick比较相等。每组101快照、189次写入／通知及111项待执行更新；比较器涵盖0／1／15，两种活塞完成伸缩。对照未加载Runtime。

| Mode / 模式 | Wall seconds per 100 ticks / 每百tick牆鐘秒／墙钟秒 |
|---|---|
| Reference / 對照／对照 | 4.725, 4.970, 4.979 |
| PLAY | 3.504, 4.696, 4.879 |
| SPRINT | 1.805, 1.081, 0.540 |

EN: Reproduce using [redstone.md](redstone.md). Evidence: `fan-out/redstone-result.json`, `redstone-{vanilla,play,sprint}/{launch,result}.json` and `trace-{0,1,2}.jsonl`. `redstone-isolation.json` verifies A's actors/episode/tick stayed unchanged and B returned READY. Initial validation incorrectly required a piston property during its moving-block state; the corrected check preserves that transition. The first run remains in `redstone-first/`.

繁體：重現指令見上頁，證據位於fan-out的redstone檔案；隔離紀錄確認A角色回合tick不變、B恢復READY。初次斷言錯誤要求移動中活塞具備原方塊屬性，已修正；初次紀錄保留於redstone-first。

简体：重现指令见上页，证据位于fan-out；隔离记录确认A不变、B恢复READY。已修正移动中活塞的测试属性断言，初次记录保留。

EN: Each replay explicitly rebuilds the fixture and clears its schedules after Reset. These results do not qualify complete Reset, every circuit, nominal PLAY pacing, or the 1000-tick whole-system matrix. Short probe timings are not capacity measurements.

繁體：每輪Reset後重建夾具並清理排程；未驗證完整Reset、所有電路、PLAY標準節奏或千tick全系統矩陣，短時量測不屬容量驗收。

简体：每轮Reset后重建夹具并清理排程；完整Reset、所有电路、PLAY标准节奏及千tick矩阵未验收，短时量测不是容量测试。
