# Raw RGB / 原始RGB / 原始RGB

EN: MC121 captures native training framebuffers at 256×256 and writes RGB bytes directly. The relay validates exactly 196,608 bytes, then uses existing FrameFence identity checks. Platform access remains anonymous TLS. PNG decoding is retained for already captured files; each renderer writes one native PNG reference for pixel verification.

繁體：MC121直接擷取256×256訓練framebuffer及寫入RGB。中繼檢查196,608位元組，再由既有FrameFence核對世界及影格身份；平台仍為匿名TLS。舊影格保留PNG讀取，每個渲染端另輸出一次原生PNG供像素比對。

简体：MC121直接捕获256×256训练framebuffer并写入RGB。中继检查196,608字节，再由FrameFence核对世界及影格身份；平台仍为匿名TLS。旧影格保留PNG读取，每个渲染端另输出一次原生PNG供像素比对。

EN: Both native workers matched their PNG reference byte-for-byte. Two worlds again completed 200 synchronized frames with independent textures and UAT settings. Readback, resize, pixel packing and file-writing timings are exposed separately. Durations overlap with the enclosing capture timer.

繁體：兩個原生渲染端與PNG逐位元組相等；兩世界再完成200張同步影格，貼圖及UAT設定保持獨立。讀回、縮放、像素整理及檔案寫入分開量測，與總擷取時間重疊。

简体：两个原生渲染端与PNG逐字节相等；两世界再次完成200张同步影格，贴图及UAT设置保持独立。读回、缩放、像素整理和文件写入分别测量，与总捕获时间重叠。

EN: GPU sampling caches descriptor locations, not counter values. Every sample rereads current counters. Process start time guards PID reuse; missing/reused descriptors invalidate the cache. A full scan runs at most every 30 seconds, so a newly opened GPU descriptor may initially be unavailable. Native warm reads measured 1.4–2.0ms; earlier full scans under load measured 356–556ms.

繁體：GPU僅快取描述符位置，計數每次即時讀取；程序起點防止PID重用，描述符失效則重新掃描。每30秒完整掃描，新GPU描述符可能暫未取得。原生暖讀約1.4至2毫秒，先前負載下完整掃描356至556毫秒。

简体：GPU仅缓存描述符位置，计数每次实时读取；进程起点防止PID复用，描述符失效则重新扫描。每30秒完整扫描，新GPU描述符可能暂未取得。原生暖读约1.4至2毫秒，先前负载下完整扫描356至556毫秒。

```bash
06-camera-runtime/.local-tool-app/venv/bin/python \
06-camera-runtime/src/test/check_raw_frames.py
```

EN / 繁 / 简: Evidence / 證據 / 证据: `fan-out/raw-frame-reference-result.json`, `mc121-multiworld.log`, `mc121-resource-cost.json`, `mc121-resource-cached.json`. Capacity results are recorded separately / 容量另驗 / 容量另验.
