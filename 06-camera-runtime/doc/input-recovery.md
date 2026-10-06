# Input recovery / 輸入恢復 / 输入恢复

EN: When world discovery recovers, the native input worker clears its transient
connection error. The worker test exercises missing-world and connection-error
states followed by recovery, reading the same published state as the HUD.
Recovery neither acquires control nor advances game ticks.

繁體：世界重新可見後，原生輸入服務清除暫時連線錯誤。測試實際執行
服務迴圈，依次模擬世界缺失、連線失敗與恢復，核對 HUD 使用的狀態檔。
恢復不會自動接管角色或推進 tick。

简体：世界重新可见后，原生输入服务清除暂时连接错误。测试实际运行
服务循环，依次模拟世界缺失、连接失败与恢复，核对 HUD 使用的状态文件。
恢复不会自动接管角色或推进 tick。
