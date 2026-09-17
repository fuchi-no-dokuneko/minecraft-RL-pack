# Reset views / 重置畫面 / 重置画面

EN: Reset can remove a camera's actor. The client now replaces its old view
record with the current episode's ACTOR_UNKNOWN, available=false and no
rendered timestamp. Minecraft displays an unavailable-camera message; F6
can select a current actor. Successful rendering restores the normal view.

繁體：Reset可能移除鏡頭目標。客戶端以目前回合的ACTOR_UNKNOWN、
available=false且沒有渲染時間的紀錄取代舊畫面；Minecraft顯示鏡頭不可用，
F6可選取目前角色。成功渲染後恢復正常畫面。

简体：Reset可能移除镜头目标。客户端以当前回合的ACTOR_UNKNOWN、
available=false且没有渲染时间的记录替代旧画面；Minecraft显示镜头不可用，
F6可选取当前角色。成功渲染后恢复正常畫面。

EN: A world/incarnation/episode change clears client particles and appearance
caches once. The same boundary applies to RGB fences. This removes residual
effects from previous episodes without advancing simulation ticks. Valid
view files include particle counts and boundary diagnostics for reproduction.

繁體：世界、程序世代或回合改變時，清除一次客戶端粒子與外觀快取；RGB
屏障使用相同邊界。上一回合效果不再殘留，模擬tick不變；有效畫面紀錄
包含粒子數及邊界診斷，供重現核對。

简体：世界、程序世代或回合改变时，清除一次客户端粒子与外观缓存；RGB
屏障使用相同边界。上一回合效果不再残留，模拟tick不变；有效画面记录
包含粒子数及边界诊断，供重现核对。

```bash
PYTHONPATH=03-control-platform/src/test 05-mcp-gateway/.local-tool-app/venv/bin/python 05-mcp-gateway/src/test/live_revive_tool.py
PYTHONPATH=03-control-platform/src/test 06-camera-runtime/.local-tool-app/venv/bin/python 06-camera-runtime/src/test/live_revived_views.py
PYTHONPATH=03-control-platform/src/test 06-camera-runtime/.local-tool-app/venv/bin/python 06-camera-runtime/src/test/live_camera_reset.py
```

EN: Run with the native UAT client connected to world B. Evidence files:
`fan-out/camera-reset-result.json`, `camera-reset-views.json` and
`revived-camera-result.json`. Visual review is separate from numeric checks.

繁體：執行時原生UAT客戶端連接B世界；上述檔案保存結果與畫面狀態，
視覺檢查與數值檢查分開記錄。

简体：执行时原生UAT客户端连接B世界；上述文件保存结果与画面状态，
视觉检查与数值检查分开记录。

EN: Native Reset cleared108 particles to0; F6 recovery kept tick0. Four
revived portraits and unavailable/recovered GUI screenshots were inspected.
Four mounted RGB frames passed pose checks and same-tick pixel equality.
繁體：原生重置粒子108變0、F6恢復仍tick0；六張截圖已檢視，四張船RGB回歸通過。
简体：原生重置粒子108变0、F6恢复仍tick0；六张截图已检查，四张船RGB回归通过。
