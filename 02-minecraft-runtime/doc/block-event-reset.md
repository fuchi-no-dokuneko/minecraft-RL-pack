# Pending block events / 待執行方塊事件 / 待执行方块事件

EN: Reset now preserves vanilla synced block events as well as scheduled block
and fluid ticks. The first simulation tick records the external scene baseline.
Checkpoint data retains both that baseline and the current event queue. Reset
restores event order, block identity, type and data after restoring terrain.

繁體：Reset現同時保存原版同步方塊事件、排程方塊及流體更新。首次模擬tick
記錄場景外基準；存檔保存基準與當前事件佇列。地形恢復後，重建事件順序、
方塊種類、type及data。

简体：Reset同时保存同步方块事件、排程方块和流体更新。首次模拟tick记录
场景外基准；存档保存基准及当前队列。地形恢复后重建事件顺序与参数。

```bash
03-control-platform/.local-tool-app/venv/bin/python \
  03-control-platform/src/test/live_automation_reset.py --events
03-control-platform/.local-tool-app/venv/bin/python \
  03-control-platform/src/test/live_automation_reset.py --events --reload
```

EN: Both native cases passed. A powered piston began unextended with one queued
extension, pushed stone during Step(10), then returned to its original blocks
and queued event after Reset. The clean-reload case confirmed its Nether chunk
was unloaded before Reset. Furnace, hopper, chest and repeater assertions also
passed. This records the tested C4 states; the full acceptance matrix remains
separate. Each test temporarily replaces world B, then restores it.

繁體：兩個原生案例通過。活塞起初未伸展並有一個待執行事件；Step(10)推石後，
Reset恢復原方塊及事件。重啟案例確認Reset前地獄區塊未載入。熔爐、漏斗、
箱子及中繼器斷言同時通過；完整C4另行驗收。測試暫替B後恢復。

简体：两个原生案例通过：活塞待执行一次伸展，Step(10)推石，Reset恢复方块
及原事件。重启案例的地狱区块在Reset前未加载；容器与中继器断言也通过。
完整C4另行验收。测试暂替B后恢复。

EN / 繁 / 简: Evidence / 證據 / 证据:
`fan-out/automation-events-reset/`, `fan-out/automation-events-reload/`.
