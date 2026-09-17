# Redstone comparison / 紅石對照 / 红石对照

EN: The isolated probe builds lever/lamp, repeater, comparator, observer, piston and sticky-piston circuits. VANILLA loads Fabric API and the collector only; PLAY and SPRINT additionally load the normal Runtime. Each mode runs three 100-tick replays. Runtime replays use Reset and its TickController; the reference uses native server ticking. World time and runtime tick must match the collector's completed-tick count.

繁體：獨立採集器建立拉桿燈、中繼器、比較器、觀察者、活塞及黏性活塞。原版對照只載入Fabric API與採集器；PLAY／SPRINT另載入正常Runtime，各重放三次100tick。Runtime使用Reset及TickController，對照使用原生伺服器推進；採集計數須與世界時間及Runtime tick相符。

简体：独立采集器建立六组电路。原版对照只加载Fabric API与采集器，PLAY／SPRINT另加载正常Runtime，各重放三次100tick。Runtime使用Reset及TickController，对照使用原生推进；计数与世界时间及Runtime tick对照。

EN: Inputs toggle at ticks 1/15/30/45/60/75. The comparator receives one full chest slot or 27 full slots. Every completed tick records block properties, directional/received power, comparator output, moving-piston progress, mutation completion order and listener notifications. Pending block ticks are ordered by trigger time, priority and native sub-order; traces retain relative delay, priority and positions. Absolute scheduler counters are not compared.

繁體：輸入於1／15／30／45／60／75tick切換，比較器箱子放入一或27組滿格物品。每tick記錄狀態、方向功率、比較器值、活塞進度、寫入完成及通知次序；待執行更新依原生時間、優先度、子次序排列，比較相對期限與座標，排除絕對排程序號。

简体：固定tick切换输入；逐tick记录方块、功率、比较器、活塞及写入／通知顺序。待执行更新保留原生排序、相对期限与位置，不比较绝对排程序号。

```bash
02-minecraft-runtime/build.sh remapProbeJar
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_redstone_reference.py
```

EN: The runner stops B, reuses port 25566, then restarts B in `finally`. A stays running. Evidence is under `fan-out/redstone-{vanilla,play,sprint}/`; failures preserve their differing tick in `redstone-difference.json`. This covers these circuits, not every redstone design or the full 1000-tick gameplay matrix.

繁體：執行器暫停B、重用25566埠，結束後重啟B；A維持運行。證據保存於fan-out，各tick差異另存。此測試未涵蓋所有紅石設計或完整千tick玩法矩陣。

简体：执行器暂停售服B并复用25566，结束后重启B，A保持运行。证据保存在fan-out；所有红石设计与完整千tick玩法矩阵仍未全覆盖。
