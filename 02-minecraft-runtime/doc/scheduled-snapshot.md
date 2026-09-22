# Scheduled snapshot / 排程快照 / 排程快照

EN: RegionSnapshot `scheduled_updates` includes vanilla synced block events such
as piston extension, alongside block and fluid tick queues. Block-event rows carry
position, block ID, event type/data and queue order. They do not invent an execution
tick: vanilla may defer events until the chunk is eligible.

繁體：區域快照scheduled_updates包含活塞等原版同步方塊事件，以及方塊和流體
tick佇列。事件列提供位置、方塊ID、類型、資料與順序；原版可能等待區塊就緒，
因此不虛構執行tick。

简体：区域快照scheduled_updates包含活塞等同步方块事件，以及方块和流体tick
队列。记录位置、方块ID、类型、数据与顺序；原版可能等待区块就绪，不虚构
执行tick。

```bash
03-control-platform/.local-tool-app/venv/bin/python \
  03-control-platform/src/test/live_automation_reset.py --events
```

EN: Native PASS: the Nether fixture reported one queued piston extension at
(10,70,10), type 0, data 5. Step consumed it and pushed the stone; Reset restored
the exact original snapshot row and block states. Furnace, hopper, chest and
repeater comparisons passed in the same run. Evidence:
`fan-out/automation-events-reset/automation-result.json`.

繁體：原生通過：地獄(10,70,10)的活塞待伸展事件type0、data5正確回傳；Step
消耗事件及推石，Reset恢復相同快照列與方塊。容器及中繼器同時通過。

简体：原生通过：地狱活塞事件位置、type0和data5正确；Step消耗事件并推石，
Reset恢复相同快照和方块。容器及中继器同时通过。
