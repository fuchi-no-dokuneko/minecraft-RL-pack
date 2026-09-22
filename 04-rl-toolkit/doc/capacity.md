# Capacity / 容量 / 容量

EN: The structured workload uses one witch per world, castle_smoke seed 11, neutral action, Step(10), SPRINT and automatic time-limit Reset. Reset waiting is included in throughput. Model inference and replay storage are absent from this workload. Defaults are 300 seconds of warm-up and 1,800 seconds of measurement; short runs are SMOKE_ONLY and do not receive an acceptance result.

繁體：每世界一名女巫，種子11、neutral、Step(10)、SPRINT，時限後自動重置。吞吐包含重置等待；此負載未包含模型推論或經驗池。預設暖機五分鐘、量測三十分鐘；短測不判定容量通過。

简体：每世界一名女巫，neutral、Step(10)、SPRINT及自动重置。吞吐包含重置等待；未包含模型或经验池。默认暖机五分钟、量测三十分钟；短测不判定容量通过。

EN: Each accepted sample checks the observation space and exact tick quota, and records request/world/episode identity, wall duration and native simulation duration. Resource samples include CPU, host RAM, tracked process RSS, swap writes, OOM count and Linux DRM engine/resident-memory counters. Integrated GPU resident memory is shared RAM, not dedicated VRAM. Queue and network stages remain combined in RPC overhead.

繁體：有效轉移核對觀測空間及tick配額，保存請求、世界、回合與耗時。資源紀錄含CPU、RAM、程序RSS、swap寫入、OOM及DRM計數；整合GPU記憶體屬共享RAM。佇列與網絡尚未分開計時。

简体：有效转移核对观测及tick配额；资源记录CPU、RAM、RSS、swap、OOM和DRM。整合GPU使用共享RAM；队列与网络尚未分开计时。

EN: Earlier runs used a fixed courtyard camera. The sampler now preserves UAT camera settings and structured sampling supports the control composition. Other registered worlds are recorded explicitly. Stop unsampled instances for a one-JVM case. Only one or two worlds are authorized on this workstation.

繁體：舊紀錄使用固定前院鏡頭；採樣器現保留UAT鏡頭設定，結構化採樣支援控制組合。設定記錄其他已登記世界；單JVM案例須先停止未採樣實例。此機只測一至兩世界。

简体：旧记录使用固定前院镜头；采样器现保留UAT镜头设置，结构化采样支持控制组合。单JVM案例须停止未采样实例；此机只测一至两世界。

```bash
04-rl-toolkit/.local-tool-app/venv/bin/python -m mc_rl.capacity \
  --world a --world b --output fan-out/capacity-two-structured
# Smoke only / 僅短測 / 仅短测: --warmup 2 --duration 10
```

EN / 繁 / 简: Outputs / 輸出 / 输出: configuration, world metadata, per-world JSONL, resources JSONL and result JSON. Native fixtures must be READY before starting. 原生世界需先就緒。原生世界须先就绪。
