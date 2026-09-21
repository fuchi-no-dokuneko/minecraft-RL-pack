# Lifecycle / 生命週期 / 生命周期

EN: CLI and HTTP provision use the same InstanceManager. A project-local file lock serializes starts/stops across processes. Registered starting instances reserve their game ports before Java binds; repeated matching starts return the same PID/incarnation. Changing a running instance's settings returns BUSY.

繁體：CLI與HTTP共用InstanceManager，專案內檔案鎖序列化跨程序啟停。Java綁定前以啟動紀錄保留遊戲端口；相同啟動請求取得同一PID及程序世代。運行中改設定回覆BUSY。

简体：CLI与HTTP共用InstanceManager，项目内文件锁串行化跨进程启停。Java绑定前以启动记录保留游戏端口；相同启动请求取得同一PID及进程世代。运行中改设置返回BUSY。

EN: PORT_IN_USE includes owner PID/name. Explicit CLI `--force` or HTTP `force:true` terminates the owner, waits for exit, and rechecks availability. An exited process awaiting its parent's reap does not hold a port. Unidentified owners cannot be forced. HTTP force defaults to false.

繁體：PORT_IN_USE包含佔用PID及名稱；明確指定--force或force:true才停止佔用者並重驗端口。已退出但等待父程序回收的程序不再持有端口。無法識別者不能強制停止，預設不強制。

简体：PORT_IN_USE包含占用PID及名称；明确指定--force或force:true才停止占用者并重验端口。已退出但等待父进程回收的进程不再持有端口。无法识别者不能强制停止，默认不强制。

```bash
PYTHONPATH=03-control-platform/src/test \
03-control-platform/.local-tool-app/venv/bin/python \
03-control-platform/src/test/live_lifecycle.py
```

EN: Start A(control/25565) and B(full/25566) first. The test attaches to A, stops A, provisions a third logical world on the released port, stops it, then restores A. Peak is two JVMs. Nine concurrent CLI/HTTP starts returned one PID; A advanced incarnation73→74 with episode/tick retained; B completed20 steps. Process exits and released ports were checked. Evidence: `fan-out/lifecycle-result.json`, `mc115-lifecycle-final.log`; original failures remain in `mc115-owner-exit-before` and `mc115-start-order`.

繁體：先啟動A、B；測試接入A後停止，以釋放端口建立第三個邏輯世界，再停止並恢復A。最多兩個JVM。九個並行請求共一PID，A世代73→74保留回合及tick，B完成20步；實測程序退出與端口釋放。

简体：先启动A、B；测试接入A后停止，以释放端口建立第三个逻辑世界，再停止并恢复A。最多两个JVM。九个并行请求共一PID，A世代73→74保留回合及tick，B完成20步；实测进程退出与端口释放。
