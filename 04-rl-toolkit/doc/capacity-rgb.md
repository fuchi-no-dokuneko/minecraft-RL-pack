# RGB capacity / 圖像容量 / 图像容量

EN: The native RGB workload uses one stationary castle witch per world, neutral Step10, automatic Reset and independent train-a/train-b contexts. Tracking views use offset [-3,4,0], FOV50 and vanilla textures; observations are 256×256×3 uint8. UAT is a separate visible observer. Model inference and replay storage are absent and recorded as such.

繁體：每世界一名城堡女巫，neutral Step10、自動Reset及獨立train-a／train-b。追蹤位移[-3,4,0]、FOV50、原版貼圖，RGB為256×256×3。UAT另作可見觀察端；本負載不含模型或經驗池。

简体：每世界一名城堡女巫，neutral Step10、自动Reset和独立train-a／train-b。追踪位移[-3,4,0]、FOV50、原版贴图，RGB为256×256×3。UAT另作可见观察端；此负载不含模型或经验池。

```bash
PYTHONPATH=03-control-platform/src/test:06-camera-runtime/src/test \
06-camera-runtime/.local-tool-app/venv/bin/python \
06-camera-runtime/src/test/prepare_capacity_views.py a b
04-rl-toolkit/.local-tool-app/venv/bin/python -m mc_rl.capacity \
  --world a --world b --observation rgb \
  --output fan-out/capacity-two-rgb
```

EN: Requires two READY full worlds and connected renderers. Defaults: 300s warm-up, 1800s measurement; throughput includes Reset. RGB thresholds are ≥5 valid transitions/s per world, Step p95≤200ms, zero frame identity errors, RAM≤90%, no swap writes/OOM, and total tracked RSS growth≤5%. Short runs (`--warmup 5 --duration 30`) are SMOKE_ONLY, never capacity PASS.

繁體：需兩個完整世界及已連接渲染端。預設暖機300秒、量測1800秒，吞吐包含重置；門檻為每服每秒至少5筆、p95最多200毫秒、影格錯誤零、RAM最多90%、無swap寫入或OOM、總RSS增長最多5%。短測不作容量通過。

简体：需要两个完整世界及渲染端。默认暖机300秒、量测1800秒；门槛每服每秒至少5笔、p95最多200毫秒、影格错误零、RAM最多90%、无swap写入或OOM、总RSS增长最多5%。短测不作为容量通过。

EN: Timings include platform/Driver queues, WorldLink round trip, Driver operation, simulation, frame wait, GPU readback, RGB packing/writing and relay decoding. Nested durations overlap; do not add them. WorldLink residual subtracts Driver queue/operation and includes transport plus serialization, not isolated wire time. Process RSS is grouped by world, renderer, platform and sampler; DRM counters report GPU usage and shared memory.

繁體：分段時間有重疊，不能相加；WorldLink餘量含傳輸及序列化，不等於純線路時間。RSS按世界、渲染端、平台及採樣器分組；GPU採DRM實測。

简体：分段时间重叠，不能相加；WorldLink余量含传输和序列化，并非纯线路时间。RSS按世界、渲染端、平台及采样器分组；GPU用DRM实测。
