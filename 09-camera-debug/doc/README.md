# Camera debug / 鏡頭除錯 / 镜头调试

EN: Optional module09 draws text only in the native UAT camera. It creates no
entities and sends no game actions. F10 toggles the panel; F12 pages through
summary and all snapshot fields; Shift+F12 cycles actors. Missing fields show
n/a. A stale or mismatched world/episode/tick/view is explicitly unavailable.
Training render contexts do not enable this overlay.

繁體：選配09模組只在原生UAT攝影端畫字，不建立實體、不送遊戲動作。
F10開關、F12翻頁、Shift+F12換角色；摘要及完整快照欄位可查。
缺失資料顯示n/a，世界／回合／tick／畫面不一致時標記等待。訓練攝影端不啟用。

简体：选配09模块仅在原生UAT摄像端显示文字，不创建实体或发送游戏动作。
F10开关、F12翻页、Shift+F12换角色；缺失或不匹配数据明确标识，训练画面不启用。

```sh
09-camera-debug/install-app-dep.sh
03-control-platform/start.sh
06-camera-runtime/start.sh
09-camera-debug/start.sh
09-camera-debug/start.sh --status
09-camera-debug/start.sh --stop
```

EN: Install while project platform/camera are stopped, then start the selected
world before the camera. The read-only extension uses the existing HTTPS
ingress. Cumulative reward sums TaskEvaluator's evaluated Steps in the current
platform episode; it is not a replay-buffer total. Uninitialized reward is n/a.
No history is fabricated after platform restart. Frame sidecars include the
displayed debug identity and text when available.

繁體：安裝時停止本專案平台及攝影端，啟動攝影前先啟動所選世界。
唯讀擴充沿用HTTPS入口；累積獎勵為本回合TaskEvaluator已評估Step總和，
不是經驗池累計。未初始化顯示n/a，平台重啟不編造歷史。錄影旁錄保存除錯身份與文字。

简体：安装时停止本项目平台和摄像端；先启动世界。只读接口共享HTTPS入口。
累计奖励为本回合已评估Step总和，未初始化显示n/a；录影旁录保存身份及文字。
