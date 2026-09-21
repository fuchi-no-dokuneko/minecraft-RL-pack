# UAT continuity / UAT接續 / UAT接续

EN: `example-mvp` is the read-only baseline. The new runtime retains native Fabric servers, Fabric observation clients and Python subprocess management. Archived results describe previous acceptance; new evidence validates the numbered modules. Compatibility with archived launch paths is not required.

繁體：`example-mvp`為唯讀基準。新實作保留原生Fabric伺服器、觀察客戶端及Python程序管理。舊報告只表示舊版驗收；新證據驗證編號模組，不要求舊啟動路徑相容。

简体：`example-mvp`为只读基准。新实现保留原生Fabric服务器、观察客户端和Python进程管理。旧报告只表示旧版验收；新证据验证编号模块，不要求旧启动路径兼容。

| Archived entry / 舊入口 / 旧入口 | Owner / 持有模組 / 所属模块 | Requirements / 需求 |
|---|---|---|
| `mod/build.gradle`, `RlMod`, `TickControl`, `Scene` | `02-minecraft-runtime`: RuntimeMod, Clock, Scene | 01,09–14 |
| `Actor`, `NativeInput`, `NativeControl`, `Revival` | `02-minecraft-runtime`: Actors, HumanPlayer, Actions, ReviveArea | 03,07–08,15–28 |
| `server/src/main/lab/manager.py` | `03-control-platform`: InstanceManager | 04–06 |
| `client/CameraRig`, `RenderBarrier`, `FrameWriter` | `06-camera-runtime`; SDK CameraGeometry | 39–40 |

EN: The module command `02-minecraft-runtime/start.sh a --port 25565 --composition full` starts the game through InstanceManager. `06-camera-runtime/start.sh` starts the native UAT observer; F6 opens Actor controls. Both platforms retain their own `start.sh` entry points. Existing loaded-world, native keyboard, redstone and camera results are indexed below.

繁體：上述模組命令透過InstanceManager啟動遊戲；06的start.sh啟動原生觀察端，F6操作角色。兩平台各有start.sh。既有載入、鍵鼠、紅石與鏡頭實測見連結。

简体：上述模块命令通过InstanceManager启动游戏；06的start.sh启动原生观察端，F6操作角色。两平台各有start.sh。已有加载、键鼠、红石和镜头实测见链接。

[Lifecycle / 生命週期 / 生命周期](../../03-control-platform/doc/lifecycle.md) · [Native GUI / 原生介面 / 原生界面](../../06-camera-runtime/doc/control-tests.md) · [Redstone / 紅石 / 红石](../../02-minecraft-runtime/doc/redstone-results.md) · [Camera / 鏡頭 / 镜头](../../06-camera-runtime/doc/rgb-results.md)
