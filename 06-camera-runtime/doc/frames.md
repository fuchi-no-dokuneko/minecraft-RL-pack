# Frame barriers / 影格屏障 / 影格屏障

EN: FrameFence follows changed-chunk packets. Capture waits for native chunk/light updates, visible mesh futures and GPU uploads; readiness is latched before drawing. The vanilla empty-queue check alone can miss a running mesh build. RGB remains 256×256 uint8; metadata records source dimensions, resource readiness and readback/encoding time. Timeout or resource failure discards the transition while retaining completed world ticks.

繁體：FrameFence 排在變更區塊封包之後，等待原生區塊、光照、可見網格工作及上傳完成，再於繪製前鎖定取圖資格。單純佇列清空會漏掉建構中的網格。RGB 為 256×256 uint8，附來源尺寸、資源就緒及讀回編碼耗時。逾時或資源失敗丟棄轉移，保留已完成的世界 tick。

简体：FrameFence 排在变更区块封包之后，等待原生区块、光照、可见网格工作及上传完成，再于绘制前锁定取图资格。单纯队列清空会漏掉建构中的网格。RGB 为 256×256 uint8，附来源尺寸、资源就绪及读回编码耗时。超时或资源失败丢弃转移，保留已完成的世界 tick。

```bash
PYTHONPATH=03-control-platform/src/test 06-camera-runtime/.local-tool-app/venv/bin/python 06-camera-runtime/src/test/pixel_target.py 1000 train
```

EN: The marker is the north-face center of a magenta concrete cube, moved by a native sticky piston and human lever interaction. Each image is compared against the frozen block snapshot and camera projection; tolerance is two pixels. Evidence: `fan-out/pixel-target-1000.jsonl`, `pixel-target-results.json`, native log and first two PNGs. Initial stale-frame evidence remains in `fan-out/pixel-stale-chunk-*`. This is a projection test, not a capacity benchmark.

繁體：標靶為洋紅混凝土朝北面的中心，由原生黏性活塞及人物拉桿操作移動；逐張對照凍結方塊快照及鏡頭投影，容差兩像素。上述路徑保存請求、結果與首兩張圖，另保留修正前舊影格證據；此為投影測試，並非容量基準。

简体：标靶为洋红混凝土朝北面的中心，由原生黏性活塞及人物拉杆操作移动；逐张对照冻结方块快照及镜头投影，容差两像素。上述路径保存请求、结果与前两张图，另保留修正前旧影格证据；此为投影测试，并非容量基准。

EN: 1000 frames passed: maximum error 0.84 px, capture p95 100 ms. `fan-out/rgb-timeout.json`: renderer stopped, actual ticks 10, replay size 1→1. `rgb-model.json`: parameter delta 0.853.

繁體：千張通過，最大偏差 0.84 像素、取圖 p95 100 毫秒。停止渲染端後世界完成十 tick，經驗池一筆不變；圖片模型參數差值 0.853。

简体：千张通过，最大偏差 0.84 像素、取图 p95 100 毫秒。停止渲染端后世界完成十 tick，经验池一条不变；图片模型参数差值 0.853。
