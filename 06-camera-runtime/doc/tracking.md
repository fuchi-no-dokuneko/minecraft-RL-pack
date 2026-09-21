# Native tracking / 原生追蹤 / 原生追踪

EN: `SetCamera` and `GetCameras` use the control HTTPS request envelope. Camera changes do not acquire or advance a simulation session. Configure `camera_id`, `mode`, `actor_uuid`; fixed/free modes use `pose`. Tracking accepts a world-space `[x,y,z]` offset and FOV. Each native viewer consumes its own camera ID. FrameFence captures take precedence over live views. Only the full composition provides cameras.

繁體：`SetCamera`、`GetCameras` 使用控制平台的 HTTPS 請求格式，不接管或推進模擬。設定 camera_id、mode、actor_uuid；固定及自由模式使用 pose。追蹤可指定世界座標偏移與 FOV。各原生觀察端使用自己的鏡頭 ID，同步取圖優先於即時追蹤。只有完整組合提供鏡頭。

简体：`SetCamera`、`GetCameras` 使用控制平台的 HTTPS 请求格式，不接管或推进模拟。设置 camera_id、mode、actor_uuid；固定及自由模式使用 pose。追踪可指定世界坐标偏移与 FOV。各原生观察端使用自己的镜头 ID，同步取图优先于实时追踪。只有完整组合提供镜头。

```bash
PYTHONPATH=03-control-platform/src/test 06-camera-runtime/.local-tool-app/venv/bin/python 06-camera-runtime/src/test/live_tracking.py
PYTHONPATH=03-control-platform/src/test 06-camera-runtime/.local-tool-app/venv/bin/python 06-camera-runtime/src/test/live_tracking_revive.py
```

EN: Evidence: `fan-out/camera-tracking-views.json`, `camera-revival-views.json`, matching native logs and images. The client records the actual rendered pose in `data/uat/view.json`. UAT labels show life state and tick; raw RGB excludes the HUD. Scene Reset restores clear weather. Airborne revival checks collision space; ordinary spawning still requires a standing surface. Free mode supports API poses and native F8 controls. Observer results are in observer-lifecycle.md; arbitrary-scene visibility is not claimed.

繁體：證據為上述追蹤、復活紀錄及原生圖像。客戶端保存實際渲染姿態，UAT 顯示生命狀態與 tick，RGB 不含標籤。重置恢復晴天；半空復活檢查碰撞空間，一般生成仍須地面。自由模式支援API及原生F8操作；觀察端對照見observer-lifecycle.md，未宣稱任意場景皆可見。

简体：证据为上述追踪、复活记录及原生图像。客户端保存实际渲染姿态，UAT 显示生命状态与 tick，RGB 不含标签。重置恢复晴天；半空复活检查碰撞空间，一般生成仍须地面。自由模式支持API及原生F8操作；观察端对照见observer-lifecycle.md，未宣称任意场景皆可见。
