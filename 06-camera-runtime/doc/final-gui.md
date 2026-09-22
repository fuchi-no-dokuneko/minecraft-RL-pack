# Final GUI / 結案畫面 / 结案画面

EN: MC182 passed three native1920×1080 F2 captures at ticks795,865,935.
Human S is fully visible at three patrol positions; foreground is clear and
HUD ticks match FrameReady metadata. The fixed elevated camera, clear route,
off-camera director and zero natural spawn rates define this bounded demo.
This is not a guarantee for arbitrary camera poses or worlds.

繁體：MC182在tick795、865、935取得三張1920×1080原生F2畫面，三個巡邏位置均清楚顯示
人類S全身，前景無遮擋，HUD時點符合影格資料。固定高位鏡頭、空曠路線、視野外設定者及
自然生成率零構成本示範的幾何條件；不代表任意鏡頭或世界均可保證。

简体：MC182在tick795、865、935取得三张1920×1080原生F2画面，三个巡逻位置均清楚显示
人类S全身，前景无遮挡，HUD时点符合帧资料。固定高位镜头、空旷路线、视野外设置者及
自然生成率零构成本示范的几何条件；不代表任意镜头或世界均可保证。

EN: Images and metadata:
`/mnt/agnet/AI-agent-media/process-cache/minecraft/mc182-native-final/`.
Review: `fan-out/mc182-native-final-result.json`.
Reproduce on running world B with UAT connected to25566:

繁體：圖像及資料見上述目錄；重現前需啟動B世界並讓UAT連接25566。

简体：图像及资料见上述目录；重现前需启动B世界并让UAT连接25566。

```bash
03-control-platform/.local-tool-app/venv/bin/python \
 03-control-platform/src/test/native_patrol_demo.py b
PYTHONPATH=03-control-platform/src/test \
06-camera-runtime/.local-tool-app/venv/bin/python \
 06-camera-runtime/src/test/native_patrol_visual.py --world b \
 --evidence gui-repeat --output /mnt/agnet/AI-agent-media/process-cache/minecraft/gui-repeat
```

EN: After inspection all project UI, two game instances and platform/MCP/Jev
services were stopped. Twelve recorded renderer process identities are gone;
ports8443,8444,25565,25566 have no listeners. No project browser remained.
Other processes were not targeted. Evidence: `fan-out/mc182-shutdown.json`.

繁體：檢查後已停止全部專案UI、兩服及平台／MCP／Jev；十二個渲染程序身份均已結束，
四個測試埠無監聽，無專案瀏覽器殘留；其他程序未列為停止目標。

简体：检查后已停止全部项目UI、两服及平台／MCP／Jev；十二个渲染进程身份均已结束，
四个测试端口无监听，无项目浏览器残留；其他进程未列为停止目标。
