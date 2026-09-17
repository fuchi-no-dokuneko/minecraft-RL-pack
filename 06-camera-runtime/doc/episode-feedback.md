# Episode feedback / 回合回饋 / 回合反馈

EN: Native receipts retain request, episode, actual ticks, completion reason
and reward. Minecraft HUD displays results and rejections. Release or episode
change clears the receipt.

繁體：原生輸入回條保存請求、回合、實際tick數、結束原因及獎勵；Minecraft
HUD顯示回合結果與拒絕原因。放開控制或換回合清除回條，避免顯示前次結果。

简体：原生输入回执保存请求、回合、实际tick数、结束原因及奖励；Minecraft
HUD显示回合结果与拒绝原因。放开控制或换回合清除回执，避免显示前次结果。

EN: The GUI test acquires Human R with F6, queues a lever click while frozen,
and applies it with F7. F9 requests ten ticks but completes one: the piston
moves a skeleton into the castle goal at episode tick 3. The HUD shows SUCCESS
and reward 20.01. Another F7 returns EPISODE_FINISHED with zero actual ticks.

繁體：GUI測試以F6接管人類R，凍結時右鍵排入拉桿操作，F7提交。F9請求十tick，
但活塞在回合tick 3將骷髏推入終點，只完成一tick；HUD顯示SUCCESS及20.01分。
再次F7回傳EPISODE_FINISHED，實際tick增量零。

简体：GUI测试以F6接管人类R，冻结时右键排入拉杆操作，F7提交。F9请求十tick，
但活塞在回合tick 3将骷髅推入终点，只完成一tick；HUD显示SUCCESS及20.01分。
再次F7返回EPISODE_FINISHED，实际tick增量零。

EN: The detail camera sits at (0.5,67,-3), looking down 27 degrees along the
open corridor. Lens-to-body rays remain between the side walls and above the
piston before reaching the skeleton. The startup
test also checks the current episode, avoiding stale views from a closed client.

繁體：細節鏡頭位於(0.5,67,-3)，沿開放通道下望27度；鏡頭至身體的射線位於
兩側牆內，通過活塞時高於活塞，因此全身可見。啟動測試核對目前回合，避免
接受已關閉客戶端的舊畫面。

简体：细节镜头位于(0.5,67,-3)，沿开放通道下望27度；镜头至身体的射线位于
两侧墙内，通过活塞时高于活塞，因此全身可见。启动测试核对当前回合，避免
接受已关闭客户端的旧画面。

```bash
PYTHONPATH=03-control-platform/src/test 06-camera-runtime/.local-tool-app/venv/bin/python 06-camera-runtime/src/test/native_castle_goal_fixture.py
MC_SERVER_ADDRESS=127.0.0.1:25566 06-camera-runtime/start.sh
PYTHONPATH=03-control-platform/src/test 06-camera-runtime/.local-tool-app/venv/bin/python 06-camera-runtime/src/test/live_native_castle_goal.py
```

EN: Evidence: `fan-out/native-castle-goal-result.json`, API/state/view traces,
and inspected `native-castle-success.png`.
繁體：上述結果、接口狀態軌跡及已檢視截圖保存證據；啟動失敗另行保留。
简体：上述结果、接口状态轨迹及已检查截图保存证据；启动失败另外保留。
