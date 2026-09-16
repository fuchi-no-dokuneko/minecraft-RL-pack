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

EN: Contexts use separate directories. Six static poses, frozen Observe and an RGB model update have real evidence in `fan-out`. Captures record the source framebuffer size; observed 1920×1080 is not a native 256×256 framebuffer. Thousand-frame projection accuracy, texture switching, revival tracking and observer parity remain unverified.

繁體：兩種用途使用獨立目錄。六種靜態視角、凍結觀測及圖片模型更新的證據位於 `fan-out`。每張圖記錄來源 framebuffer 尺寸；實測 1920×1080，並非原生 256×256 framebuffer。千張投影精度、材質切換、復活追蹤及觀察端一致性尚未驗收。

简体：两种用途使用独立目录。六种静态视角、冻结观测及图片模型更新的证据位于 `fan-out`。图像记录来源 framebuffer 尺寸；实测 1920×1080，并非原生 256×256 framebuffer。千张投影精度、材质切换、复活追踪及观察端一致性尚未验收。
