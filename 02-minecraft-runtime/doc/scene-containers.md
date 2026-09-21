# Scene containers / 場景容器 / 场景容器

EN: Each `scene_blocks` entry may include `items: [{slot: 0, stack: {item_id: "minecraft:iron_sword", count: 1, components: {...}}}]`. Reset validates native container size, unique slots/positions and stack limits before mutation. Native inventories receive decoded item components after block placement.

繁體：`scene_blocks.items` 指定槽位與物品堆疊。Reset 先驗證原生容器容量、唯一槽位及座標、堆疊上限，再貼入方塊與原生物品元件。

简体：`scene_blocks.items` 指定槽位与物品堆叠。Reset 先验证原生容器容量、唯一槽位及坐标、堆叠上限，再放置方块与原生物品组件。

EN: MC088 passed 100 dirty runtime resets and three clean JVM rebuild/reset comparisons. The fixture includes a damaged enchanted sword, loaded furnace, water schedule, player inventory, summons, souls, material replacement and region effects. It compares returned world facts and 81 regional records. Runtime mean: 0.211 s; rebuild/reset mean: 77.537 s.

繁體：MC088 通過100次變更後重置及三次 JVM 重建對照。夾具包含受損附魔劍、熔爐、水流排程、背包、召喚、靈魂石、材料及區域效果，比較世界事實與81筆區域資料。

简体：MC088 通过100次变更后重置及三次 JVM 重建对照；比较世界事实及81笔区域数据，涵盖容器、物品、排程及模组状态。

EN: Five invalid configurations leave the episode and baseline unchanged. Required light is polled until COMPLETE without advancing tick. Runtime identity and absolute native schedule counters are excluded. This qualifies this fixture, not all C4 states or dimensions.

繁體：五種無效設定保持回合及基準不變。光照等待 COMPLETE，tick 不增加；排除運行身份及原版絕對排程計數。完整 C4 仍待驗證。

简体：五种无效配置保持回合及基准不变；光照就绪前不采纳观察，tick 不增加。排除运行身份及绝对排程计数；完整 C4 仍待验证。

EN / 繁 / 简: Run / 執行 / 执行:
`03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_reset_baselines.py --cycles 100 --rebuilds 3`

EN / 繁 / 简: Evidence / 證據 / 证据: `fan-out/reset-baseline-result.json`, `reset-baseline-trace.jsonl`, `reset-baseline-rebuild-*.jsonl`, `scene-containers-result.json`. Earlier failures / 先前失敗 / 先前失败: `reset-baseline-before-fix/`, `reset-baseline-light-pending/`.
