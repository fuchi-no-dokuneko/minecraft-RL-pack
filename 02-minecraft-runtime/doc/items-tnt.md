# Items and TNT / 物品與TNT / 物品与TNT

EN: Human R crafts `mc:tnt_cannon` from one crossbow and one TNT through native crafting. Inventory, equipment, use and drops use player handlers. Purchase and shared storage preserve item components. `fire_tnt` and native right-click use the same weapon service. Human S cannot operate this weapon.

繁體：人類R以弩及TNT原生合成炮；背包、裝備、使用及掉落沿用玩家處理器。購買與公共庫存保留元件，API及右鍵共用武器服務。人類S不能操作此炮。

简体：人类R以弩及TNT原生合成炮；背包、装备、使用及掉落沿用玩家处理器。购买与公共库存保留组件，API及右键共用武器服务。人类S不能操作此炮。

EN: Each tick sweeps to the first block/object hit, passes living creatures except armor stands, and includes the 100-block endpoint. Gravity, drag and recoil are zero. Native explosions include the shooter and friends. Flight chunk tickets prevent premature disappearance at low simulation distance; removal releases them. The observer applies server TNT pose/fuse, including frozen frames.

繁體：逐tick掃掠首個方塊或物件，穿越生物但命中盔甲架，包含100格端點；重力、阻力及後座力為零。原生爆炸可自傷及傷害友方。飛行票券避免低模擬距離提前消失，移除時釋放。鏡頭同步位置及引信。

简体：逐tick扫掠首个方块或物件，穿越生物但命中盔甲架，包含100格端点；重力、阻力及后座力为零。原生爆炸可自伤及伤害友方。飞行票券避免低模拟距离提前消失，移除时释放。镜头同步位置及引信。

EN / 繁 / 简: Reproduce / 重現 / 复现 from the project root:

```sh
export PYTHONPATH=03-control-platform/src/test:06-camera-runtime/src/test
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_item_flow.py
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_tnt_chunks.py b
```

EN / 繁 / 简: Evidence / 證據 / 证据: `fan-out/item-flow-result.json`, `tnt-native.json`, `tnt-boundaries.json`, `tnt-objects.json`, `tnt-chunks-a-result.json`, `tnt-chunks-b-result.json`, `native-weapon-result.json`. Visual details / 視覺詳情 / 视觉详情: `06-camera-runtime/doc/tnt-sync.md`. Full player matrix / 完整玩家矩陣 / 完整玩家矩阵: requirement 27.
