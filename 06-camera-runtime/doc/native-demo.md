# Native patrol demo / 原生巡邏示範 / 原生巡逻示范

EN: Start a full-composition world and connect UAT to its game port. Pass a or b:

繁體：啟動完整組合世界並讓UAT連接該遊戲端口；參數選a或b：

简体：启动完整组合世界并让UAT连接该游戏端口；参数选a或b：

```bash
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/native_patrol_demo.py b
```

EN: The native Minecraft client fills the left display after joining. Human S patrols three points in front of the castle. The fixed camera sits inside the border and above the actors. The visible route is clear floor; the director stands outside its view and spawning is disabled. This scene geometry keeps other entities and buildings out of the foreground. It is a bounded demo layout, not a guarantee for arbitrary worlds. F11 can subsequently leave fullscreen.

繁體：原生Minecraft登入後填滿左側螢幕。人類S在城堡前巡邏三點；固定鏡頭位於邊界內及人物上方。路線前景為空地，設定者位於視野外，場景停用自然生成。透過場景幾何排除前景人物與建築遮擋；此結論限於指定示範佈局。之後可用F11離開全螢幕。

简体：原生Minecraft登录后填满左侧屏幕。人类S在城堡前巡逻三点；固定镜头位于边界内及人物上方。路线前景为空地，设置者位于视野外，场景关闭自然生成。通过场景几何排除前景人物与建筑遮挡；此结论限于指定示范布局。之后可用F11退出全屏。

EN: `native_patrol_visual.py` records three frozen native screenshots after matching FrameReady ticks. Use the camera venv with `PYTHONPATH=03-control-platform/src/test`. The world returns to PLAY. Evidence: `fan-out/patrol-gui` and `fan-out/native-patrol-visual.json`. Further camera, texture and projection results: [RGB](rgb-results.md).

繁體：視覺腳本於三個凍結時點核對FrameReady後截取原生遊戲，結束恢復PLAY；證據見上述路徑，鏡頭、材質及投影實測見RGB文件。

简体：视觉脚本在三个冻结时点核对FrameReady后截取原生遊戲，结束恢复PLAY；证据见上述路径，镜头、材质及投影实测见RGB文件。

EN: GUI captures now use `06-camera-runtime/capture.sh OUTPUT.png`: native F2, project-owned UAT window only. Mouse/keyboard takeover is authorized; preserve other agents' processes and websites.

繁體：截圖改用上述capture.sh及原生F2，只選本專案UAT視窗；已獲鍵鼠授權，保留其他AI程序與網站。

简体：截图改用上述capture.sh及原生F2，只选本项目UAT窗口；已获键鼠授权，保留其他AI进程与网站。
