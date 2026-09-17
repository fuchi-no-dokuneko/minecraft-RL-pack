# Fishing controls / 釣魚控制 / 钓鱼控制

EN: Select the fishing rod on Human R. Right-click queues cast or reel; F7
commits it. F9 advances ten ticks while waiting. The native HUD shows waiting
or BITE from the server's hook counter. The completed view verifies the
bobber's entity identity, owner and position before rendering.

繁體：人類R選中釣竿，右鍵排入拋竿或收竿，F7提交，等待時以F9推進十tick。
原生HUD依伺服器咬鉤計數顯示等待或BITE。完成畫面先核對浮標身份、擁有者
及位置，再進行渲染。

简体：人类R选中钓竿，右键排入抛竿或收竿，F7提交，等待时以F9推进十tick。
原生HUD依服务器咬钩计数显示等待或BITE。完成画面先核对浮标身份、拥有者
及位置，再进行渲染。

```bash
PYTHONPATH=03-control-platform/src/test 06-camera-runtime/.local-tool-app/venv/bin/python 06-camera-runtime/src/test/native_fishing_fixture.py
MC_SERVER_ADDRESS=127.0.0.1:25566 06-camera-runtime/start.sh
PYTHONPATH=03-control-platform/src/test 06-camera-runtime/.local-tool-app/venv/bin/python 06-camera-runtime/src/test/live_native_fishing.py
```

EN: Use one observer connected to B. The test starts with an open shore view.
At a bite, the close camera moves below the water surface, 0.3 blocks above
and one block south of the bobber. This keeps the lens-to-target segment in
open water, without a water surface or terrain crossing it. The original
above-water close view failed visual review and is retained for comparison.

繁體：使用一個B世界觀察端。測試先使用無阻擋岸邊視角，咬鉤後近鏡頭位於
浮標上方0.3格及南方一格，低於水面；鏡頭至目標線段完全位於開放水域，
水面與地形均不穿過線段。原先水面上鏡頭的目視失敗已保留。

简体：使用一个B世界观察端。测试先使用无遮挡岸边视角，咬钩后近镜头位于
浮标上方0.3格及南方一格，低于水面；镜头至目标线段完全位于开放水域，
水面与地形均不穿过线段。原先水面上镜头的目视失败已保留。

EN: Evidence: `fan-out/native-fishing-result.json`, API/state/view traces and
the inspected screenshot. `native-fishing-surface-view/` retains the earlier
view. This native control case does not qualify fishing replay or all player
abilities; see the runtime fishing document for those gaps.
繁體：上述結果、接口狀態軌跡及已檢視截圖保存證據；此原生控制案例不代表
釣魚重播或全部玩家能力通過，缺口見遊戲端釣魚文件。
简体：上述结果、接口状态轨迹及已检查截图保存证据；此原生控制案例不代表
钓鱼重播或全部玩家能力通过，缺口见游戏端钓鱼文件。
