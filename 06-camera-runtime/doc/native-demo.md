# Native patrol demo / 原生巡邏示範 / 原生巡逻示范

EN: Build/start runtime A and the UAT camera, then run from the repository root:

繁體：建置並啟動A世界與UAT鏡頭後，在專案根目錄執行：

简体：构建并启动A世界与UAT镜头后，在项目根目录执行：

```bash
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/native_patrol_demo.py
```

EN: The native Minecraft client fills the left display after joining. Human S patrols three points in front of the castle. The fixed camera sits inside the border and above the actors. The visible route is clear floor; the director stands outside its view and spawning is disabled. This scene geometry keeps other entities and buildings out of the foreground. It is a bounded demo layout, not a guarantee for arbitrary worlds. F11 can subsequently leave fullscreen.

繁體：原生Minecraft登入後填滿左側螢幕。人類S在城堡前巡邏三點；固定鏡頭位於邊界內及人物上方。路線前景為空地，設定者位於視野外，場景停用自然生成。透過場景幾何排除前景人物與建築遮擋；此結論限於指定示範佈局。之後可用F11離開全螢幕。

简体：原生Minecraft登录后填满左侧屏幕。人类S在城堡前巡逻三点；固定镜头位于边界内及人物上方。路线前景为空地，设置者位于视野外，场景关闭自然生成。通过场景几何排除前景人物与建筑遮挡；此结论限于指定示范布局。之后可用F11退出全屏。

EN: `native_patrol_visual.py` in `src/test` records three frozen native screenshots after matching FrameReady ticks. Use `PYTHONPATH=03-control-platform/src/test` with the camera venv. The world returns to PLAY. Evidence is in `fan-out/patrol-gui` and `fan-out/native-patrol-visual.json`. Full moving-camera, texture and projection acceptance remains pending.

繁體：視覺腳本於三個凍結時點核對FrameReady後截取原生桌面，結束恢復PLAY；證據見上述路徑。完整移動鏡頭、材質及投影驗收仍待完成。

简体：视觉脚本在三个冻结时点核对FrameReady后截取原生桌面，结束恢复PLAY；证据见上述路径。完整移动镜头、材质及投影验收仍待完成。
