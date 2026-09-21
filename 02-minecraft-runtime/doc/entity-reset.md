# Unloaded entities / 卸載實體 / 卸载实体

EN: A real diamond drop persisted in an unloaded Nether chunk after Reset.
The reproducer travels through a portal, drops the item, returns home, restarts
the JVM, confirms the Nether region is unavailable, then Reset and re-enters.
Before the fix the same old item reappeared; after the fix it is absent.

繁體：真實鑽石掉落物在未載入地獄區塊中經Reset後仍出現。重現流程為
穿越傳送門、丟棄、回主世界、重啟，確認地獄區域未就緒，再Reset及重入。
修正前舊物品重現；修正後舊物品不存在。

简体：真实钻石掉落物在未加载地狱区块中经Reset后仍出现。重现流程为
穿越传送门、丢弃、回主世界、重启，确认地狱区域未就绪，再Reset及重入。
修正前旧物品重现；修正后旧物品不存在。

EN: Native entity NBT stores `mc_episode`. Loaded non-player entities from old
episodes are administratively removed without loot. New entities are bound to
the active episode. Clean reload preserves matching entities and their UUIDs.
Initial scene entities are recreated through the existing Reset baseline.
Player lifecycle remains with the player adapter. Unmarked legacy saved entities
are rejected; compatibility with earlier development saves is not provided.

繁體：原生NBT記錄`mc_episode`；重新載入的舊回合非玩家實體以管理移除處理，
不產生掉落。新實體綁定當前回合，同回合乾淨重啟保留實體及UUID。
開局實體沿用Reset基準重建；玩家仍由玩家適配器管理。未標記的舊開發存檔
實體會被拒絕，不提供舊開發存檔相容性。

简体：原生NBT记录`mc_episode`；旧回合非玩家实体重新加载时被管理移除，
不产生掉落。新实体绑定当前回合，干净重启保留同回合实体及UUID。
开局实体沿用基准重建，玩家由适配器管理；不兼容未标记的旧开发存档实体。

```sh
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_unloaded_entity_reset.py
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_unloaded_entity_reset.py retain
```

EN / 繁 / 简: Evidence / 證據 / 证据: `fan-out/unloaded-reset-result.json`,
`fan-out/unloaded-retain-result.json`; original failure / 原始失敗 / 原始失败:
`fan-out/mc140-unloaded-reset-before/`. Native input exits the portal to clear its
cooldown before returning / 原生移動離開傳送門再進入 / 原生移动离开传送门再进入。
