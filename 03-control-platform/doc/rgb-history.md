# RGB history / 圖片紀錄 / 图片记录

EN: MC176 uses zlib level0 for replies >=65536bytes, level1 otherwise.
Old records remain readable. Commits, identities, retention and retry semantics
remain unchanged; more disk, less latency.

繁體：MC176將至少65536bytes的JSON回覆存入zlib儲存區塊（level0），小回覆用level1。
既有壓縮紀錄仍可讀取；保留SQLite提交、請求身份、結果保留與重送語義，以磁碟空間換取較低延遲。

简体：MC176将至少65536bytes的JSON回复存入zlib存储块（level0），小回复用level1。
既有压缩记录仍可读取；保留SQLite提交、请求身份、结果保留与重送语义，以磁盘空间换取较低延迟。

EN: MC175 stopped at379.54s, recent A/B rates3.49/2.81 per second;
SHORT_DIAGNOSTIC, not full acceptance. Native RGB result
history took approximately34–37ms median. A272918byte sample compressed
to46375bytes at level6 and67695 at level1; median times53.76/14.99ms in
the concurrent diagnostic. Decompression reproduced the exact input bytes.

繁體：MC175於379.54秒停止，近期A／B吞吐3.49／2.81；僅列短測。
圖片結果紀錄中位耗時約34–37ms。272918bytes樣本在level6／1成為46375／67695bytes，
並行診斷中位耗時53.76／14.99ms，解壓後位元組完全相等。

简体：MC175于379.54秒停止，近期A／B吞吐3.49／2.81；仅列短测。
图片结果记录中位耗时约34–37ms。272918bytes样本在level6／1成为46375／67695bytes，
并行诊断中位耗时53.76／14.99ms，解压后字节完全相等。

EN: All77 SDK/platform checks passed. The native RGB fixture read an old
compressed frame, produced a196608byte RGB image and verified its stored
reply. Four retries, including one after platform restart, returned the same
result/frame; the world stayed at tick10. The stored reply was272605bytes
for272574 raw bytes. A256-reply example costs69.8MB/world before periodic
pruning backlog, SQLite/WAL and identity overhead; pressure runs measure RAM.

繁體：77項檢查通過。原生測試讀舊影格、產生196608bytes RGB並核對保存內容。
四次重送（含平台重啟後一次）回覆及影格相等，世界維持tick10。
272574bytes原文存為272605bytes；256筆約69.8MB／世界，另計清理暫存、SQLite／WAL與身份成本。

简体：77项检查通过。原生测试读旧帧、产生196608bytes RGB并核对保存内容。
四次重送（含平台重启后一次）回复及帧相等，世界维持tick10。
272574bytes原文存为272605bytes；256条约69.8MB／世界，另计清理暂存、SQLite／WAL与身份成本。

```bash
PYTHONPATH=03-control-platform/src/test:06-camera-runtime/src/test \
06-camera-runtime/.local-tool-app/venv/bin/python \
06-camera-runtime/src/test/live_rgb_history.py
```

EN / 繁 / 简: Evidence / 證據 / 证据: `fan-out/mc176-rgb-history-result.json`,
`fan-out/mc176-compression-profile.json`, `fan-out/mc175-two-rgb/result.json`.
