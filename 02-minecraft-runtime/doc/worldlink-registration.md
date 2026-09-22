# WorldLink ordering / 註冊次序 / 注册顺序

EN: A new WorldLink sends RegisterWorld on the game thread before publishing its
outbound stream. Startup events cannot overtake registration. A replaced or closed
channel cannot publish a stale stream. Domain facts remain in the local ledger.

繁體：新WorldLink先在遊戲執行緒發RegisterWorld，再公布輸出串流；啟動事件
不會搶先註冊。已替換或關閉的連線不可公布舊串流；領域事實保留在本地帳本。

简体：新WorldLink先在游戏线程发RegisterWorld，再公布输出流；启动事件不会
抢先注册。已替换或关闭的连接不能公布旧流；领域事实保留在本地账本。

EN: Before this fix, native probes logged `INVALID_ARGUMENT: register first`.
Afterward both save and resume in `fan-out/dimension-reload/` registered without
that error and the native checkpoint/continued-revival assertions passed.
This validates startup ordering, not every possible network-failure sequence.

繁體：修正前原生探針出現register first錯誤；修正後跨維度存檔及重啟兩次均無
該錯誤，狀態恢復與繼續復活通過。此證據驗證啟動次序，非全部網絡故障組合。

简体：修正前原生探针出现register first错误；修正后存档与重启均无该错误，
状态恢复及继续复活通过。证据验证启动顺序，不代表全部网络故障组合。
