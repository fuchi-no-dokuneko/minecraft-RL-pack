# Boat controls / 船隻控制 / 船只控制

EN: Acquire Human R with F6, aim at the boat, right-click and press F7 to board.
WASD supplies native paddle input. Hold a direction and press F9 for ten ticks;
F7 advances one. F9 avoids Shift's dismount action. Shift then F7 dismounts.
Input without a step leaves the frozen world unchanged.

繁體：F6接管人類R，瞄準船右鍵再按F7上船。WASD提供原版划槳輸入，按住
方向配合F9推進十tick，F7推進一tick。F9不觸發Shift的下船操作；Shift再F7
下船。只按方向而未步進時，世界保持凍結。

简体：F6接管人类R，瞄准船右键再按F7上船。WASD提供原版划桨输入，按住
方向配合F9推进十tick，F7推进一tick。F9不触发Shift的下船操作；Shift再F7
下船。只按方向而未步进时，世界保持冻结。

```bash
PYTHONPATH=03-control-platform/src/test 06-camera-runtime/.local-tool-app/venv/bin/python 06-camera-runtime/src/test/native_boat_fixture.py --wide
MC_SERVER_ADDRESS=127.0.0.1:25566 06-camera-runtime/start.sh
PYTHONPATH=03-control-platform/src/test 06-camera-runtime/.local-tool-app/venv/bin/python 06-camera-runtime/src/test/live_native_steering.py
```

EN: Start a fresh observer after stopping any previous UAT client. Camera views
and RGB fences carry vehicle poses and rider links from the same tick. Missing
entities delay readiness. Render diagnostics include `vehicles_applied` for
position and riding-link comparison. Only registered Actor mounts use this
server movement adapter; other mounts and mounted reload remain unqualified.

繁體：先停止既有UAT端再啟動觀察者。鏡頭及RGB屏障攜帶同tick乘具位置與
騎乘關係；實體未載入時延後就緒。渲染紀錄以`vehicles_applied`核對位置與
關係。服務端移動適配僅套用已登記角色的船，其他乘具及騎乘重載另驗。

简体：先停止现有UAT端再启动观察者。镜头及RGB屏障携带同tick乘具位置与
骑乘关系；实体未加载时延后就绪。渲染记录以`vehicles_applied`核对位置与
关系。服务端移动适配仅适用已登记角色的船，其他乘具及骑乘重载另验。

EN: Evidence: `fan-out/native-steering-result.json`, API/state/view traces and
the inspected native screenshot. The earlier rendering failure is retained
in `fan-out/native-steering-render-gap/`.
Four mounted RGB frames pass; both frozen pairs are pixel-equal.
Run `live_boat_rgb.py` with the same Python environment; see `fan-out/boat-rgb-result.json`.
繁體：證據含結果、接口狀態軌跡及已檢視原生截圖；先前錯位另存上述目錄。
四張騎乘RGB通過，兩組凍結圖像逐像素相等。
简体：证据含结果、接口状态轨迹及已检查原生截图；先前错位另存上述目录。
四张骑乘RGB通过，两组冻结图像逐像素相等。
