# Mutation failures / 變更失敗 / 变更失败

EN: Preflight rejection has no committed effects. After a command starts
changing state, an unexpected failure quarantines the world. Tick callback
failures use the same boundary. Replies are OUTCOME_UNKNOWN, sampling=discard,
state_valid=false and restart_required=true; an incomplete tick has no claimed
actual_ticks value. Restart uses the persisted baseline, not a clean save of
the failed episode. Event-log I/O failures are included. The native ServerWorld
tick is guarded too; entity callbacks cannot bypass the quarantine boundary.
Dirty undo is flushed before saving quarantined chunks and before shutdown
releases the runtime, without marking the failed episode as a clean checkpoint.

繁體：前置拒絕沒有已提交效果。開始變更後的非預期錯誤及 tick 回呼
失敗會封鎖世界，回覆結果不確定、不可採樣、狀態無效及需要重啟；
未完成的 tick 不宣稱完成數。重啟使用持久化基準，不把失敗回合當作
正常存檔。原版實體 tick 亦受保護；故障區塊存檔及停服前保存還原
紀錄，避免部分修改寫入世界後失去基準。事件日誌寫入失敗亦適用。

简体：前置拒绝没有已提交效果。开始变更后的非预期错误及 tick 回调
失败会封锁世界，回复结果不确定、不可采样、状态无效及需要重启；
未完成的 tick 不宣称完成数。重启使用持久化基准，不把失败回合当作
正常存档。原版实体 tick 亦受保护；故障区块存档及停服前保存还原
记录，避免部分修改写入世界后失去基准。事件日志写入失败亦适用。

EN: Scene overlays preserve block state, container NBT, scheduled block/fluid
ticks and block events together. WorldLink checks five-second wall-clock
liveness; expired actor inputs become neutral and the world freezes after an
active Step finishes. A delayed callback from an older connection cannot close
its replacement.

繁體：模板覆蓋共同保存方塊、容器、排程及方塊事件。WorldLink 使用
五秒牆鐘期限；失聯後角色輸入歸零，當前 Step 完成後凍結。
简体：模板覆盖共同保存方块、容器、排程及方块事件。WorldLink 使用
五秒墙钟期限；失联后角色输入归零，当前 Step 完成后冻结。
