# History results / 歷史紀錄結果 / 历史记录结果

EN: PASS for the tested retention cases: 29 platform/contracts tests; 640 native Step(1) calls; three expired retries; recent-result replay; reused ID after Reset; expired retry after a platform restart. Rejected requests advanced zero ticks. This does not qualify full session recovery.

繁體：保留案例通過：29個平台/合約測試、640次原生步進、三次過期重送、近期結果重取、Reset後重用ID及平台重啟後重送。拒絕均未推進tick；完整會話復原未驗收。

简体：上述保留案例通过，拒绝请求未推进tick；完整会话恢复尚未验收。

| Measurement / 量測 / 测量 | Before / 前 | After / 後 / 后 |
|---|---:|---:|
| Database bytes / 資料庫位元組 / 数据库字节 | 1979301888 | 3211264 |
| Rows / 筆數 / 行数 | 554744 | 5617 |
| Full replies / 完整回覆 / 完整回复 | 554744 | 512 |
| Pending / 待定 | 0 | 0 |

EN: Offline compaction took 108.09 seconds. Integrity and all current/pending request identities matched. The 1,979,387,904-byte local archive remains, so total disk use did not fall by 1.98 GB. After native tests, the active database was 5,611,520 bytes; cleanup allows a short backlog. IDs still grow during one uninterrupted incarnation.

繁體：離線整理108.09秒，完整性與本次程序/待定ID相等。原庫副本1979387904位元組仍保留，總磁碟用量沒有減少1.98GB。原生測試後主庫5611520位元組；整理有短暫積壓，長期單一程序的ID仍增長。

简体：离线整理108.09秒，完整性与身份核对相等。原库副本仍占磁盘；原生测试后主库5611520字节，长期单一程序的ID仍增长。

Evidence / 證據 / 证据:

- `fan-out/history-retention/compaction.json`
- `fan-out/history-retention-native-result.json`
- `fan-out/history-retention-steps.jsonl`
- `fan-out/history-retention-restart.json`
- `fan-out/request-retention-tests.log`

EN: Reproduce using `live_history_retention.py`, restart the platform, then `live_history_restart.py` from `src/test`, with application Python and the repository working directory.

繁體：使用應用Python執行src/test內前一案例、重啟平台，再執行重啟案例；工作目錄為專案根目錄。

简体：使用应用Python运行前一案例、重启平台，再运行重启案例；工作目录为项目根目录。
