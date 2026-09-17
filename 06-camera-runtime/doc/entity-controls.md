# Native entity controls / 原生實體控制 / 原生实体控制

EN: F6 acquires Human R. Aim at a nearby entity and right-click to interact;
left-click attacks. Actor targets retain the shared actor-attack route;
other objects use native entity attacks. Shift queues dismount when riding.
In FROZEN, release Shift and press F7 to commit one tick. Holding Shift with
F7 commits ten ticks. F9 advances ten ticks without Shift or dismounting.
These controls use the controlled Actor's reach and aim.

繁體：F6接管人類R，瞄準附近實體右鍵互動、左鍵攻擊。角色目標沿用共用角色
攻擊接口，其他物件用原生實體攻擊。騎乘時Shift排入下乘具；凍結時放開Shift
再按F7提交一tick。F9提交十tick且不觸發下船。距離及瞄準取受控角色。

简体：F6接管人类R，瞄准附近实体右键交互、左键攻击。角色目标沿用共用角色
攻击接口，其他物件用原生实体攻击。骑乘时Shift排入下乘具；冻结时放开Shift
再按F7提交一tick。F9提交十tick且不触发下船。距离及瞄准取受控角色。

```bash
PYTHONPATH=03-control-platform/src/test 06-camera-runtime/.local-tool-app/venv/bin/python 06-camera-runtime/src/test/native_boat_fixture.py
MC_SERVER_ADDRESS=127.0.0.1:25566 06-camera-runtime/start.sh
PYTHONPATH=03-control-platform/src/test 06-camera-runtime/.local-tool-app/venv/bin/python 06-camera-runtime/src/test/live_native_boat.py
```

EN: Stop an existing observer before switching servers. The native GUI test
boards by mouse and dismounts by Shift/F7; clicks alone leave the frozen tick
unchanged. Third-person capture shows the complete boat and rider. Evidence:
`fan-out/native-boat-result.json`, `native-boat-api.json` and state/view traces.
See [boat steering](boats.md) for WASD/F9 and synchronized mounted views.
The complete vanilla interaction matrix remains pending.

繁體：轉服前停止現有觀察端。原生GUI測試以滑鼠上船、Shift/F7下船；單純按鍵
不推進凍結世界。第三人稱截圖呈現完整船與乘客。結果、接口及狀態軌跡如上。
船推進與同步騎乘畫面見船隻文件；完整原版互動矩陣尚未完成。

简体：转服前停止现有观察端。原生GUI测试以鼠标上船、Shift/F7下船；单纯按键
不推进冻结世界。第三人称截图呈现完整船与乘客。结果、接口及状态轨迹如上。
船推进与同步骑乘画面见船只文件；完整原版交互矩阵尚未完成。
