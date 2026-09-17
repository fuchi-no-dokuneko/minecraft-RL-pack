# Path boundary / 尋路邊界 / 寻路边界

EN: The native replay first found different path nodes at tick125. A creeper planned through z=-18 despite the physical border starting at -16. Those cells were outside the required chunks and Reset region. Paths could depend on unreplayed terrain or chunk availability, while collision prevented following them.

繁體：原生重播於tick125首次發現尋路節點不同。苦力怕路徑經過z負18，但物理邊界從負16開始；該區位於必要預載及重置範圍外，路徑可能受未重播地形或區塊就緒影響，碰撞亦阻止通行。

简体：原生重放于tick125发现路径节点差异。苦力怕路径经过z负18，物理边界始于负16；该区在必要预载及重置范围外，路径可能受未重放地形或区块就绪影响，碰撞阻止通行。

EN: `PathBorder` makes native LandPathNodeMaker return BLOCKED for cells outside this runtime world's border. It applies to the world's land mobs and the unspawned human patrol planner. In-bound node classification and movement remain native. Scene rebuilding also clears the shared path-node classification cache. Cache clearing did not remove the tick99 drift; see [results](system-results.md).

繁體：PathBorder使該世界的LandPathNodeMaker將越界格判BLOCKED，涵蓋陸上怪物及未生成的人類巡邏規劃器。界內分類與移動保留原生，場景重建亦清空共用節點快取，重播仍於tick99不同，見結果文件。

简体：PathBorder将该世界的越界格判BLOCKED，覆盖陆上怪物与未生成的人类巡逻规划器。界内分类与移动仍为原生，场景重建也清空共用节点缓存，重放仍在tick99不同，见结果文档。

EN: [system-replay.md](system-replay.md) provides the reproducer. Its traces include goals, navigation nodes, move targets and timers; every path node must stay inside [-16,16) on X/Z. The before-fix evidence is `fan-out/system-replay-before-path-border/`. This is a diagnostic and regression fixture; the completed comparison determines its acceptance status.

繁體：重現指令見重播文件，逐tick保存目標、節點及計時器，全部路徑須在XZ負16至16半開範圍內。修正前證據保留；完成比較後才判定驗收。

简体：重现命令见重放文档，记录目标、节点与计时器，路径须在XZ负16至16半开范围内。保留修正前证据，完成比较后判定验收。
