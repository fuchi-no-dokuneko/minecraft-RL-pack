# Dimensional souls / 跨維度靈魂石 / 跨维度灵魂石

EN: Native Nether travel exposed Overworld-only soul creation. Dropped souls
now use the actor's dimension; attraction requires the same dimension.
Checkpoints preserve soul dimension, identity, age and motion. Reset clears
loaded non-player entities across dimensions.

繁體：原生地獄傳送重現靈魂石錯生於主世界。掉落改用角色所在維度，
吸引限於同維度；存檔保存維度、身份、年齡及速度。重置清理各維度
已載入的非玩家實體。

简体：原生地狱传送重现灵魂石错生于主世界。掉落改用角色所在维度，
吸引限于同维度；存档保存维度、身份、年龄及速度。重置清理各维度
已载入的非玩家实体。

Run from repository root / 根目錄執行 / 根目录执行:

```sh
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_dimension_souls.py
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_dimension_soul_reload.py
```

Requires READY world A. The second case stops/restarts A through InstanceManager.
需要已就緒世界A；第二例使用管理器重啟A。
需要已就绪世界A；第二例使用管理器重启A。

Evidence / 證據 / 证据, under `fan-out/`:

- `mc128-away-souls-before.json`: native failure before correction.
- `dimension-souls-result.json`: Nether creation, dimension isolation, Reset.
- `dimension-soul-reload-result.json`: reload identity, motion, balance and
  Reset followed by Nether re-entry; PASS.
- `mc128-regressions.json`: five native economy, boundary, water, death and
  Overworld checkpoint regressions; exit codes zero.
- `mc128-soul-native.png`: inspected native water-fixture view, tick300.
- `mc128-validation.json`: build and evidence summary.

EN: This qualifies the tested loaded chunks. Complete dimensional terrain,
scheduled-update Reset and arbitrary unloaded-chunk restoration remain open.
An unloaded region correctly reports OBSERVATION_UNAVAILABLE; the Reset test
re-enters the Nether before checking its entities.

繁體：本結果涵蓋已測載入區塊；完整跨維度地形、排程重置及任意未載入
區塊恢復仍待完成。重置後重新進入地獄，才檢查實體清理。

简体：本结果涵盖已测加载区块；完整跨维度地形、排程重置及任意未加载
区块恢复仍待完成。重置后重新进入地狱，才检查实体清理。
