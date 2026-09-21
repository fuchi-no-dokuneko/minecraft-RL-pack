# Native camera / 原生鏡頭 / 原生镜头

EN: Fabric clients render Minecraft through OpenGL. Each capture waits for chunks, entities and terrain meshes, applies the completed snapshot with interpolation zero, and returns 256×256 uint8 RGB. The platform validates FrameFence identity. First-person views exclude the target's own model.

繁體：Fabric客戶端以OpenGL繪製遊戲，等待區塊、實體及網格，套用完成快照與零插值，再交付256×256 RGB。平台核對影格身份；第一人稱排除目標自身模型。

简体：Fabric客户端以OpenGL绘制游戏，等待区块、实体及网格，应用完成快照和零插值，再交付256×256 RGB。平台核对帧身份；第一人称排除目标自身模型。

```bash
MC_SERVER_ADDRESS=127.0.0.1:25566 06-camera-runtime/start.sh --context train-b
MC_SERVER_ADDRESS=127.0.0.1:25566 06-camera-runtime/start.sh
06-camera-runtime/start.sh --context train-b --status
06-camera-runtime/start.sh --context train-b --stop
```

EN: Training contexts use native 256×256 framebuffers and raw RGB transport. UAT uses the large visible window and a separate directory, camera and resource context. Press F6 for native Actor controls. Per-frame metadata records actual framebuffer size, camera pose and resource pack.

繁體：訓練端使用原生256×256 framebuffer及原始RGB傳輸；UAT使用大型可見視窗，目錄、鏡頭與材質上下文分離。F6開啟角色控制。每張圖記錄實際尺寸、鏡頭及資源包。

简体：训练端使用原生256×256 framebuffer和原始RGB传输；UAT使用大型可见窗口，目录、镜头及材质上下文分离。F6打开角色控制；每帧记录实际尺寸、镜头和资源包。

EN: Native six-mode controls, tracking through revival, texture isolation and observer lifecycle parity passed. MC122's 1,000-frame raw-RGB regression had maximum projection error 0.8375 pixels. Capacity is reported separately, including the failed two-world swap criterion.

繁體：六模式、復活追蹤、材質隔離及觀察端生命週期對照通過。MC122千張原始RGB最大投影誤差0.8375像素。容量另列實測，雙世界swap門檻失敗。

简体：六模式、复活追踪、材质隔离及观察端生命周期对照通过。MC122千张原始RGB最大投影误差0.8375像素。容量另列实测，双世界swap门槛失败。

[Controls / 操作](controls.md) · [GUI](control-tests.md) · [Observer / 觀察端 / 观察端](observer-lifecycle.md) · [RGB](rgb-results.md) · [Capacity / 容量](../../04-rl-toolkit/doc/capacity-rgb-results.md)
