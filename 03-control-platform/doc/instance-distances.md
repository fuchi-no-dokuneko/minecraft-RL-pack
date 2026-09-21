# Instance distances / 實例距離 / 实例距离

EN: CLI and POST /api/instances accept view_distance and simulation_distance, integers 2–32. New instances default to 2; restarts retain saved values. Changing a running instance returns BUSY and requires stop/start. Unknown fields and invalid values reject before launch.

繁體：CLI及建立實例API接受2至32整數的視距與模擬距離。新實例預設2，重啟保留設定；運行中變更回傳BUSY，需停止後啟動。錯誤欄位或值在啟動前拒絕。

简体：CLI及创建实例API接受2至32整数的视距与模拟距离。新实例默认2，重启保留设置；运行中变更返回BUSY，需停止后启动。错误字段或值在启动前拒绝。

```bash
02-minecraft-runtime/start.sh a --stop
02-minecraft-runtime/start.sh a --port 25565 --composition control --view-distance 4 --simulation-distance 4
```

EN: Snapshot.chunk_loading reports native distances, chunk_holders, completed_loads, forced_chunks and required/ready counts. Holders include pending chunk states; completed_loads is the native cumulative completion counter. Neither is a count of rendered chunks. ready_chunks checks the actual native entity manager instead of copying the requested set.

繁體：快照提供原生距離、區塊持有紀錄、累計載入完成數、強制載入及所需／就緒數量。持有紀錄包含未完成狀態；就緒清單取自原生管理器，不將要求清單當作實測值。

简体：快照提供原生距离、区块持有记录、累计加载完成数、强制加载及所需／就绪数量。持有记录包含未完成状态；就绪列表取自原生管理器，不将请求列表当作实测值。

EN: Scene edits preload their chunks; a new scene releases obsolete forced tickets. Resource API entries include the native chunk counters beside process RSS. Reproduce with src/test/live_chunk_settings.py and live_scene_tickets.py using platform Python and PYTHONPATH=03-control-platform/src/test. They use worlds A/B only.

繁體：場景方塊加入預載票券，新場景釋放舊票券；資源API並列原生計數與RSS。上述重現程式只使用A、B兩個世界。

简体：场景方块加入预加载票券，新场景释放旧票券；资源API并列原生计数与RSS。上述复现程序只使用A、B两个世界。
