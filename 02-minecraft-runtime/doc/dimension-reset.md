# Terrain Reset / 地形重置 / 地形重置

EN: A native player placed magenta concrete in the Nether. Reset originally left it behind. TerrainReset now journals the first block state outside the Overworld scene volume, with block-entity NBT when present. Native block changes and player block interactions capture the previous state on the game thread. Reset restores those entries while recording is suspended; clean checkpoints retain the journal.

繁體：原生玩家在地獄放置洋紅混凝土，原Reset留下該方塊。TerrainReset記錄主世界重建區域外首次修改前的方塊及已有方塊實體NBT；原生方塊變更與玩家交互在遊戲執行緒採集。Reset暫停記錄並還原，乾淨存檔保留記錄。

简体：原生玩家在地狱放置洋红混凝土，原Reset留下该方块。TerrainReset记录主世界重建区域外首次修改前的方块及已有方块实体NBT；原生方块变化与玩家交互在游戏线程采集。Reset暂停记录并还原，干净存档保留记录。

```bash
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_dimension_reset_gap.py
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_dimension_reset_gap.py --reload
```

EN: The tests use a real portal, survival placement, region queries and Reset. The reload case also verifies that placement persists through a clean JVM restart before Reset removes it. Rejected placements retain their native OUT_OF_RANGE result. Evidence: `fan-out/dimension-reset-result.json`, `dimension-reset-reload-result.json` and matching traces. The original failure remains in `fan-out/mc134-dimension-reset-before/`.

繁體：測試使用真實傳送門、生存放置及區域查詢；重啟案例先確認方塊持久化，再驗證Reset還原。視線拒絕保留原生結果，證據及原始失敗目錄如上。

简体：测试使用真实传送门、生存放置及区域查询；重启案例先确认方块持久化，再验证Reset还原。视线拒绝保留原生结果，证据及原始失败目录如上。

EN: This does not qualify every C4 field. Exact pre-existing scheduled updates, unattended container-only changes and crash-durable terrain rollback remain separate work. Changes predating journal installation are not retroactively recovered.

繁體：尚未覆蓋全部C4；原有精確排程、無交互容器變更及崩潰還原仍待驗證。安裝前修改無法追溯復原。

简体：尚未覆盖全部C4；原有精确排程、无交互容器变化及崩溃还原仍待验证。安装前修改无法追溯复原。

EN / 繁 / 简: Unloaded entity fix / 卸載實體修正 / 卸载实体修正: [entity-reset](entity-reset.md).
