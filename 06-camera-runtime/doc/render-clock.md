# RGB handoff and clocks / 圖片交接與時鐘 / 图片交接与时钟

EN: MCP → RGB Gym → MCP continues one episode at ticks 0→10→20→30. Resume synchronizes a fresh 256×256 RGB frame without Reset or tick advancement. Switching UAT to top-down leaves training first-person. A 1.2-second frozen wait gives zero changed pixels. Visited cells, rewards and cursors continue. Fixed-view Reset also gives zero changed pixels.

繁體：MCP→RGB Gym→MCP在同回合推進至10、20、30tick。接續取得新256×256影格，不重置或推進時鐘。UAT切俯視不影響訓練第一人稱；凍結等待1.2秒差異0像素，探索、獎勵及游標接續。

简体：同回合RGB交接通过；新影格不推进tick。UAT视角与训练分离，冻结等待图像不变。

EN: Native world-border UV animation used wall-clock time: the original frozen test changed 43,382 pixels. During FrameFence rendering it now uses tick×50ms. A separate Reset case exposed stale sky time, changing 54,163 pixels by at most seven channel levels. Snapshots and camera views now carry world time, sky time and weather gradients; the renderer applies them before capture. Frame metadata records values before and after application; the RGB adapter checks them against the server snapshot.

繁體：原邊界動畫依牆鐘，凍結差43382像素；取圖改依tick×50毫秒。另一次Reset因天空時間尚未同步差54163像素、最大通道差7；快照及鏡頭現攜帶時間與天氣，渲染前套用並核對伺服器值。

简体：修正边界墙钟动画及Reset天空状态滞后，保留两组原始失败；取图元数据记录套用前后状态。

EN: Reproduce using module 05 Python with `src/test/live_rgb_handoff.py`; module 04 Python runs `live_border_clock.py`, `live_rgb_model.py` and `live_rgb_timeout.py`. Start both native renderer contexts first. Evidence: root `fan-out/mcp-rgb-handoff.json`, `rgb-handoff-worker.json`, `border-clock.json`, `rgb-model.json` and `rgb-collector-timeout.json`. Original failures remain in `rgb-handoff-before-wait-fix/` and `border-clock-first-failure/`.

繁體：依上述應用Python及測試重現；兩個觀察端先啟動，證據及原失敗路徑如上。

简体：使用对应应用Python重现，先启动两个观察端；结果及原失败路径如上。

EN: Cold rendering once took 7.52 seconds, exceeding the unchanged five-second deadline and correctly returning discard. Storm, particles/cloud animation, full observer parity and interrupted handoff recovery remain unqualified. These tests do not establish RGB capacity or learned-policy success.

繁體：冷啟動曾耗7.52秒，依五秒期限正確拒收。暴雨、粒子雲層、完整觀察端一致性及中斷交接復原未驗收；不宣稱圖片容量或策略達標。

简体：冷启动超时正确拒收；暴雨、粒子云层、完整观察隔离及交接恢复未验收，不代表容量或策略通过。
