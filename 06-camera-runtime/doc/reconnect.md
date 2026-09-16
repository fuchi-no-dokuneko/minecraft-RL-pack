# Reconnect / 重新連線 / 重新连接

EN: The RenderWorker retries its configured Minecraft address every five wall-clock seconds while the native disconnect screen is displayed. It clears pending frame state on disconnect and keeps the same client process. Manual navigation away from the disconnect screen stops automatic attempts. This does not advance the world clock.

繁體：RenderWorker在原生斷線畫面每五秒牆鐘重連既定Minecraft位址，斷線時清除待交付影格，客戶端程序保留。人工離開斷線畫面後停止自動嘗試，不推進世界時鐘。

简体：RenderWorker在原生断线画面每五秒墙钟重连既定Minecraft地址，断线时清除待交付帧，客户端进程保留。手动离开断线画面后停止自动尝试，不推进世界时钟。

EN: `03-control-platform/src/test/live_camera_reconnect.py` restarts world A and checks B's independent 100-tick progress. Evidence `fan-out/camera-reconnect.json` records unchanged client PID 1480739, A incarnation 12→13, B tick 30→130 and full/control module counts 10/8. The restored native GUI was inspected; `fan-out/native-reconnected.png` preserves it. Crash recovery, cross-host reconnect and continuous tracking through actor revival remain separate incomplete cases.

繁體：測試重啟A並檢查B獨立推進100tick；上述證據保存相同鏡頭PID、A世代12至13、B時點30至130及兩組模組數。恢復後原生畫面已檢視。程序崩潰復原、跨機重連及角色復活追蹤仍待驗收。

简体：测试重启A并检查B独立推进100tick；上述证据保存相同镜头PID、A世代12至13、B时点30至130及两组模块数。恢复后原生画面已检查。进程崩溃恢复、跨机重连及角色复活追踪仍待验收。
