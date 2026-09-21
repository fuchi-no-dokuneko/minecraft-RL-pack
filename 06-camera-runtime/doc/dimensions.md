# Dimensions / 維度 / 维度

EN: Native UAT and train observers follow their own camera into the actor's dimension. Fixed/free cameras accept `dimension_id`; the default is Overworld. Chunk readiness, actor replicas, vehicles, souls, TNT and render state use that dimension. Missing chunks return unavailable rather than a valid image. Camera reads never advance simulation.

繁體：UAT與訓練觀察端各自跟隨鏡頭進入角色維度。固定及自由鏡頭接受dimension_id，預設主世界。區塊、角色、載具、靈魂石、TNT及渲染狀態均按維度取得；缺少區塊時回報未就緒，取圖不推進模擬。

简体：UAT与训练观察端各自跟随镜头进入角色维度。固定及自由镜头接受dimension_id，默认主世界。区块、角色、载具、灵魂石、TNT及渲染状态均按维度取得；缺少区块时回报未就绪，取图不推进模拟。

EN: FrameFence carries the requested dimension. The native client waits for its actual world to match; FrameReady records `rendered_dimension`. The platform rejects wrong-world pixels with `OBSERVATION_UNAVAILABLE` and `sampling=discard`, retaining actual completed ticks.

繁體：FrameFence攜帶目標維度，客戶端等待實際世界相符；FrameReady記錄rendered_dimension。平台拒收錯誤維度影像，保留實際tick並標記discard。

简体：FrameFence携带目标维度，客户端等待实际世界相符；FrameReady记录rendered_dimension。平台拒收错误维度图像，保留实际tick并标记discard。

```bash
PYTHONPATH=03-control-platform/src/test:06-camera-runtime/src/test \
06-camera-runtime/.local-tool-app/venv/bin/python \
06-camera-runtime/src/test/live_camera_dimensions.py
```

EN: Requires full world B and both native contexts. Evidence: `fan-out/portal-camera-result.json`, `camera-dimensions-result.json`, matching traces and PNGs. Tested: Nether RGB at tick100, simultaneous Overworld train view, fixed-world switching, native portal return at tick223, and filtered human replicas. Loading and earlier failures remain under `fan-out/mc114-*`. Observer sleep/removal parity is recorded in observer-lifecycle.md.

繁體：需要完整世界B及兩個原生觀察端。上述證據涵蓋tick100地獄RGB、同時主世界訓練畫面、固定維度切換、tick223返回及人類副本隔離。原失敗保留；需求39的睡眠及移除對照見observer-lifecycle.md。

简体：需要完整世界B及两个原生观察端。上述证据覆盖tick100地狱RGB、同时主世界训练画面、固定维度切换、tick223返回及人类副本隔离。原失败保留；需求39的睡眠及移除对照见observer-lifecycle.md。
