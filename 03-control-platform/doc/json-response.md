# JSON replies / JSON回覆 / JSON回复

EN: MC173 returns already JSON-compatible world lists and operation results
through JSONResponse, avoiding FastAPI's repeated recursive conversion.
Validation, rules, sessions and history keep their semantics.
Both game JVMs reconnected after the platform restart.

繁體：MC173以JSONResponse回傳已符合JSON的世界清單及操作結果，減少重複遞迴轉換。
請求驗證、遊戲規則、會話與持久化操作紀錄維持原語義。平台重啟後兩個既有JVM重新連接。

简体：MC173以JSONResponse返回已符合JSON的世界清单及操作结果，减少重复递归转换。
请求验证、游戏规则、会话与持久化操作记录维持原语义。平台重启后两个既有JVM重新连接。

EN: MC172 was stopped after1145s, before its full measurement. Diagnostic
Step p95 was99.83/110.22ms for A/B. Read-only probes also ran;
this is SHORT_DIAGNOSTIC. UAT refreshes
world lists four times/s; the observed list was175KB. HTTP/2 comparison had
mixed results, so the SDK transport was not changed. Its optional h2 package
was installed only in the platform's local environment for this comparison.

繁體：MC172於1145秒停止，A／B診斷p95為99.83／110.22ms；期間另有唯讀探查，
只列短測，不作完整容量驗收。UAT每秒四次查世界清單，當時回覆175KB。
HTTP/2比較結果不一致，因此SDK傳輸未改；h2只安裝於平台本地環境供診斷。

简体：MC172于1145秒停止，A／B诊断p95为99.83／110.22ms；期间另有只读探查，
仅列短测，不作完整容量验收。UAT每秒四次查世界清单，当时回复175KB。
HTTP/2比较结果不一致，因此SDK传输未改；h2仅安装于平台本地环境供诊断。

EN: All77 existing SDK/platform checks passed. Native two-world HTTPS/MCP
actions, SSE identity correlation and TLS/WorldLink checks passed. A5s+120s
native DQN smoke completed A3587/B2965 measured transitions, p9532.11/41.50ms,
717/550 updates and no errors. The short run and changed platform state do
not establish a sustained speedup; MC174 measures the full workload.

繁體：77項既有檢查及雙世界原生HTTPS／MCP動作、SSE身份、TLS連線通過。
5秒加120秒短測為A3587／B2965筆，p95為32.11／41.50ms，更新717／550次，零錯誤。
短測及平台狀態改變不代表持續加速；完整容量另由MC174量測。

简体：77项既有检查及双世界原生HTTPS／MCP动作、SSE身份、TLS连接通过。
5秒加120秒短测为A3587／B2965条，p95为32.11／41.50ms，更新717／550次，零错误。
短测及平台状态改变不代表持续加速；完整容量另由MC174量测。

EN / 繁 / 简: Evidence / 證據 / 证据: `fan-out/mc172-two-structured/result.json`,
`fan-out/mc173-api-smoke/result.json`, `fan-out/mc173-platform-tests.log`, `fan-out/mc173-native-routing.log`.
[FastAPI response behavior](https://fastapi.tiangolo.com/advanced/response-directly/).
