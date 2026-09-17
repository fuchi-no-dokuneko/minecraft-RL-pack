# Player vitals / 玩家生理狀態 / 玩家生理状态

EN: Native Human R control shows health and air in the Minecraft HUD. Swimming
and airborne indicators follow the server snapshot. F9 advances ten ticks;
Space supplies the native water-jump input. Input alone leaves FROZEN unchanged.

繁體：Minecraft原生人類R控制列顯示生命與氧氣，游泳及騰空提示依伺服器快照。
F9推進十tick，Space提供原版水中上浮輸入；僅輸入而未步進時保持凍結。

简体：Minecraft原生人类R控制栏显示生命与氧气，游泳及腾空提示依服务器快照。
F9推进十tick，Space提供原版水中上浮输入；仅输入而未步进时保持冻结。

```bash
PYTHONPATH=03-control-platform/src/test 06-camera-runtime/.local-tool-app/venv/bin/python 06-camera-runtime/src/test/native_water_fixture.py
MC_SERVER_ADDRESS=127.0.0.1:25566 06-camera-runtime/start.sh
PYTHONPATH=03-control-platform/src/test 06-camera-runtime/.local-tool-app/venv/bin/python 06-camera-runtime/src/test/live_native_water.py
```

EN: Use one existing B observer or start it after preparing the fixture. The
camera offset stays inside the water tank's open interior so glass never lies
between this camera and its sole Actor. The native GUI checks air 200 at tick
100, air 0 with drowning damage at 340, and air 300 after surfacing at 500.
Underwater and surface screenshots are inspected with their server states.

繁體：使用一個既有B觀察端，或完成夾具後啟動。鏡頭偏移維持在水槽內部，
玻璃不處於鏡頭與槽內唯一角色之間。原生GUI核對tick100氧氣200、tick340
氧氣0及溺水傷害、tick500上浮後氧氣300；水下及水面截圖與狀態一併檢視。

简体：使用一个现有B观察端，或完成夹具后启动。镜头偏移保持在水槽内部，
玻璃不处于镜头与槽内唯一角色之间。原生GUI核对tick100氧气200、tick340
氧气0及溺水伤害、tick500上浮后氧气300；水下及水面截图与状态一并检查。

EN: Evidence: `fan-out/native-water-result.json`, API/state/view traces.
The initial glass-obstructed view is retained in `fan-out/native-water-glass-view/`.
Full vanilla player and camera coverage remain pending.
繁體：結果與三種軌跡存於上述位置；初次玻璃遮擋畫面另存，完整玩家及鏡頭仍待驗。
简体：结果与三种轨迹存于上述位置；初次玻璃遮挡画面另存，完整玩家及镜头仍待验。
