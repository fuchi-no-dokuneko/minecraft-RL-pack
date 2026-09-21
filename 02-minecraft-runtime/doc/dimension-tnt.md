# Dimensional TNT / 跨維度炮彈 / 跨维度炮弹

EN: A native Nether player previously spawned cannon shots in the Overworld,
immediately hitting its foundation. Shots now spawn in the firing dimension.
All dimensions receive the same tick quota. Snapshots and flight events include
dimension_id; checkpoints restore the saved projectile world independently of
the shooter's current world.

繁體：原生地獄玩家的炮彈曾錯生主世界並立即撞地基。現於射手所在維度
生成，各維度使用相同步進配額。快照與事件包含維度，存檔按炮彈原維度
恢復，不以射手重載時的位置替代。

简体：原生地狱玩家的炮弹曾错生主世界并立即撞地基。现于射手所在维度
生成，各维度使用相同步进配额。快照与事件包含维度，存档按炮弹原维度
恢复，不以射手重载时的位置替代。

Run from repository root / 根目錄執行 / 根目录执行:

```sh
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_dimension_tnt.py
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_dimension_tnt_reload.py
```

EN: Requires world A. The second case restarts A through InstanceManager.
The fixture travels through a real portal, moves away, fires downward at
0.1 blocks/tick, verifies one Nether shot and no Overworld shot, then verifies
a single Nether terrain hit. Reload preserves the complete projectile snapshot.

繁體：需要世界A；第二例由管理器重啟A。角色穿過真實傳送門、離開門口、
向下射擊，檢查地獄一枚、主世界零枚及一次地形命中。重載快照相等。

简体：需要世界A；第二例由管理器重启A。角色穿过真实传送门、离开门口、
向下射击，检查地狱一枚、主世界零枚及一次地形命中。重载快照相等。

Evidence / 證據 / 证据 in `fan-out/`:

- `mc129-native-tnt-before.json`: reproducible pre-fix failure.
- `dimension-tnt-result.json`: flight, native entities and collision.
- `dimension-tnt-reload-result.json`: identity, request, position and hit.
- `mc129-regressions.json`: original TNT and mixed-projectile regression exits.
- `mc129-validation.json`: actual build and validation results.

EN: Cross-dimension training potions and complete dimensional terrain Reset
remain separate gaps. Existing Overworld range and damage rules are unchanged.
繁體：訓練藥水跨維度及完整維度地形重置仍為獨立缺口。
简体：训练药水跨维度及完整维度地形重置仍为独立缺口。
