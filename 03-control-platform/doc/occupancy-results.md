# Occupancy result / 佔領結果 / 占领结果

EN: MC061 passes acceptance cases36.1–36.3 with native Minecraft. Three witches occupy two cells of a 100-cell region: current_score=0.02. A calibrated Step(22) crosses three new cells: visited_count=5, visited_score=0.05, new_cells=3 and exploration reward=0.03.

繁體：MC061在原生Minecraft通過36.1至36.3。百格區域三隻女巫佔兩格，當前分0.02；校準後Step(22)穿越三個新格，歷史格數五、歷史分0.05、新格三、探索獎勵0.03。

简体：MC061在原生Minecraft通过36.1至36.3。百格区域三只女巫占两格，当前分0.02；校准后Step(22)穿过三个新格，历史格数五、历史分0.05、新格三、探索奖励0.03。

EN: Revisiting and a 20-tick pause add zero cells. After native campfire damage kills the moving witch, the observation at tick365 has one current cell and all five historical cells. Reset restores the two initial cells, scores0.02, tick0 and new_cells0.

繁體：重訪及停留20tick的新格為零。移動女巫被原生營火傷害殺死後，tick365觀測為當前一格、歷史五格。Reset恢復初始兩格、分數0.02、tick0及新格零。

简体：重访及停留20tick新增格为零。移动女巫被原生营火伤害杀死后，tick365观察为当前一格、历史五格。Reset恢复初始两格、分数0.02、tick0及新增格零。

```bash
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_occupancy_matrix.py
```

EN: `occupancy_trial.py` defines the region, three actors, glass pen and campfire. Calibration records single ticks, then resets the same seed before the one-Step comparison. All actors use real external-control leases. `fan-out/occupancy-matrix-result.json`, `occupancy-matrix-trace.json` and `occupancy-matrix-run.log` contain values, snapshots, requests and exit0 completion. Camera/map rendering and complete C4 Reset have separate acceptance records.

繁體：夾具定義區域、三角色、玻璃圍欄及營火；先逐tick校準，再同種子Reset進行一次Step比較，使用真實控制會話。結果、快照、請求及退出碼0日誌存於fan-out；鏡頭地圖與完整C4重置另行驗收。

简体：夹具定义区域、三角色、玻璃围栏与营火；逐tick校准后同种子Reset，执行一次Step比较，使用真实控制会话。结果、快照、请求与退出码0日志在fan-out；镜头地图及完整C4重置另验。
