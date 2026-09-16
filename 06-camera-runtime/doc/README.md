# 06-camera-runtime

EN: Fabric clients render real Minecraft frames. Each capture waits for loaded chunks/entities and terrain meshes, applies the completed snapshot pose, uses interpolation zero, and returns a 256×256 RGB crop/resample. FrameFence identity is checked by the platform. First-person views exclude the controlled actor's own model.

繁體：Fabric 客戶端輸出真實遊戲畫面；等待區塊、實體與地形網格，套用完成快照與零插值，再裁切縮放為 256×256 RGB。平台核對 FrameFence 身份；第一人稱排除自身模型。

简体：Fabric 客户端输出真实游戏画面；等待区块、实体与地形网格，应用完成快照与零插值，再裁切缩放为 256×256 RGB。平台核对 FrameFence 身份；第一人称排除自身模型。

```bash
06-camera-runtime/start.sh --context train
06-camera-runtime/start.sh --context uat
06-camera-runtime/start.sh --context train --status
06-camera-runtime/start.sh --context train --stop
PYTHONPATH=03-control-platform/src/test 06-camera-runtime/.local-tool-app/venv/bin/python 06-camera-runtime/src/test/live_rgb.py
```

EN: Contexts use separate directories. Six static poses, frozen Observe and an RGB model update have real evidence in `fan-out`. Captures record the source framebuffer size; observed 1920×1080 is not a native 256×256 framebuffer. Native tracking and texture isolation are tested. The 1000-frame piston target passed with maximum error 0.84 pixels; see frames.md and resources.md. Observer parity and long capacity tests remain unverified.

繁體：兩種用途使用獨立目錄。六種靜態視角、凍結觀測及圖片模型更新的證據位於 `fan-out`。每張圖記錄來源 framebuffer 尺寸；實測 1920×1080，並非原生 256×256 framebuffer。原生追蹤及材質隔離已測；千張活塞標靶最大偏差 0.84 像素，詳見 frames.md 與 resources.md。觀察端一致性及長時間容量尚未驗收。

简体：两种用途使用独立目录。六种静态视角、冻结观测及图片模型更新的证据位于 `fan-out`。图像记录来源 framebuffer 尺寸；实测 1920×1080，并非原生 256×256 framebuffer。原生追踪及材质隔离已测；千张活塞标靶最大偏差 0.84 像素，详见 frames.md 与 resources.md。观察端一致性及长时间容量尚未验收。

EN: Press F6 in UAT for native actor control. See [controls](controls.md) and [GUI checks](control-tests.md).

繁體：UAT 按 F6 開啟原生角色接管；操作及 GUI 證據見上述文件。

简体：UAT 按 F6 打开原生角色接管；操作及 GUI 证据见上述文件。
