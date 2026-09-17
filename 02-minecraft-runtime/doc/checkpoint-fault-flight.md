# Fault and flight / 故障與飛行 / 故障与飞行

EN: World B's JVM was killed after movement and a castle material change. Restart incremented incarnation, created a new episode at tick 0, restored the last durable baseline and rejected the old actor lease. A new Step succeeded. This verifies the selected native crash case; it does not claim recovery of an interrupted training transition or a baseline edited after the last durable save.

繁體：世界B移動及替換城堡材料後強制結束JVM；重啟增加程序世代、新建tick0回合、恢復最後已保存基準，並拒絕舊角色租約。新Step成功；此結果不代表中斷訓練轉移或尚未持久保存的基準能恢復。

简体：世界B移动及替换城堡材料后强制结束JVM；重启增加进程世代、新建tick0回合、恢复最后已保存基准并拒绝旧租约。新Step成功；不代表中断训练转移或未保存基准能够恢复。

EN: A separate native case stopped at tick 2 with a SUMMON potion and TNT projectile airborne. Reload preserved the shot UUID, position, travelled distance and source request. Continuing 60 ticks produced one potion hit, three summoned actors and one TNT RANGE removal at 100 blocks. Retained and new event IDs were unique. No external client controlled world B.

繁體：另一案例在tick2、召喚藥水及TNT飛行時停止。重載保留炮彈身份、位置、距離及來源請求；再推進60tick，藥水命中一次、召喚三隻、TNT於100格移除一次，歷史與新事件ID無重複。

简体：另一案例在tick2、召唤药水与TNT飞行时停止。重载保留炮弹身份、位置、距离和来源请求；再推进60tick，药水命中一次、召唤三只、TNT于100格移除一次，事件ID无重复。

EN / 繁 / 简: Local evidence / 本地證據 / 本地证据:

- `fan-out/checkpoint-crash.log`, `checkpoint-crash-before.json`, `checkpoint-crash-after.json`, `checkpoint-crash-result.json`.
- `fan-out/checkpoint-flight.log`, `checkpoint-flight-before.json`, `checkpoint-flight-after.json`, `checkpoint-flight-result.json`.

EN: Run the clean-restart fixture before the crash case; commands and limits are in `checkpoint.md`.
繁體：崩潰案例先執行正常重啟夾具；指令與限制見 `checkpoint.md`。
简体：崩溃案例先执行正常重启夹具；命令与限制见 `checkpoint.md`。
