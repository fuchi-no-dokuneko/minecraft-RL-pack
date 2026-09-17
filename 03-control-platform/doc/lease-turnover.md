# Test leases / 測試會話 / 测试会话

EN: Native test clients previously released actors while their heartbeat thread could still copy the old lease list. A rejected heartbeat stops that thread. A camera trial later returned CONTROL_CONFLICT after renderer startup. The old heartbeat error was not recorded, so the race remains a code-based diagnosis of that failure.

繁體：原測試端釋放角色時，心跳執行緒仍可能複製舊會話名單；心跳遭拒會停止執行緒。鏡頭案例在渲染啟動後收到CONTROL_CONFLICT。當次未保存心跳錯誤，競態是依程式路徑作出的診斷。

简体：原测试端释放角色时，心跳线程仍可能复制旧会话列表；心跳遭拒会停止线程。镜头案例在渲染启动后收到CONTROL_CONFLICT。当次未保存心跳错误，竞态是基于代码路径的诊断。

EN: `LiveWorld.release_actors()` now stops and joins the heartbeat before releasing leases, updates the list, then starts a fresh heartbeat. The environment lease remains subject to its configured timeout. This helper is for native acceptance clients; it does not change server expiry rules. Failed cleanup always closes the HTTP client.

繁體：release_actors先停止並等待心跳，再釋放角色、更新名單及重啟心跳；環境會話仍遵守設定期限。此為原生驗收客戶端輔助函式，未修改伺服器到期規則；清理失敗亦關閉HTTP客戶端。

简体：release_actors先停止并等待心跳，再释放角色、更新列表并重启心跳；环境会话仍遵守期限。此为原生验收客户端工具，未修改服务端到期规则；清理失败也关闭HTTP客户端。

```bash
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_lease_turnover.py
```

EN: PASS: ten release/reacquire cycles for a witch and human, six seconds waiting, tick delta zero, then one successful tick. Evidence: `fan-out/lease-turnover-result.json`, request trace and run log. Network interruption and platform restart are separate cases.

繁體：PASS：女巫與人類十次釋放再取得、等待六秒、tick增量零，隨後成功步進一次。證據為結果、請求軌跡及日誌；網絡中斷與平台重啟另驗。

简体：PASS：女巫与人类十次释放再取得、等待六秒、tick增量零，随后成功步进一次。证据为结果、请求轨迹及日志；网络中断与平台重启另验。
