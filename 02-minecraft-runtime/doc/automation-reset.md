# Automation Reset / 自動運作重置 / 自动运行重置

EN: A native Nether fixture exposed lost Reset state: ten ticks consumed furnace
fuel, moved two diamonds from hopper to chest and triggered a repeater. Reset
retained these changes and lost the original pending update. Block-entity ticks
now capture the original entity and adjacent containers before mutation. A
dimension/chunk journal preserves initial block/fluid schedules, including empty
queues, through clean saves. Reset restores remaining delays and priorities.

繁體：原生地獄案例在十tick內消耗燃料、把兩粒鑽石由漏斗移入箱子並觸發
中繼器；舊Reset保留變更並遺失原排程。現在方塊實體更新前記錄自身及鄰接
容器基準，按維度／區塊保存原始方塊與流體排程（含空佇列），乾淨存檔後
仍能重置剩餘延遲與優先序。

简体：原生地狱案例十tick内消耗燃料、转移两粒钻石并触发中继器；旧Reset
未恢复。现在更新前记录方块实体与邻接容器，保存维度／区块的原始排程，
包括空队列；干净存档后仍恢复剩余延迟与优先级。

```bash
03-control-platform/.local-tool-app/venv/bin/python \
  03-control-platform/src/test/live_automation_reset.py --reload
```

EN: The test temporarily replaces B and restores it on exit; A keeps running.
Both immediate and clean-reload cases passed. The latter confirmed the Nether
chunk was unloaded before Reset. Baselines restored coal 4, furnace progress 0,
hopper diamonds 5, chest 0, repeater off and remaining delay 5. Three dirty
runtime resets and one rebuild also passed. This qualifies the recorded cases,
not every vanilla internal state in C4.

繁體：測試暫時替換B並於退出恢復，A繼續運行。直接重置及重啟案例均通過，
後者確認Reset前地獄區塊未載入。恢復煤4、進度0、漏斗鑽石5、箱子0、
中繼器關閉與延遲5；另有三次髒狀態Reset及一次重建通過。完整C4資格見reset-c4.md。

简体：测试临时替换B并在退出时恢复；A继续运行。直接及重启重置通过，
后者确认区块未加载；煤4、进度0、漏斗5、箱子0、关灯及延迟5恢复。
另有三次脏状态重置与一次重建通过；完整C4资格见reset-c4.md。

EN / 繁 / 简: Evidence / 證據 / 证据:
`fan-out/mc143-automation-confirmed-failure/`,
`fan-out/mc144-automation-immediate/`, `fan-out/automation-reload/`,
`fan-out/mc144-reset-baseline-result.json`.
