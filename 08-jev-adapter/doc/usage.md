# Jev adapter / Jev適配器 / Jev适配器

EN: Optional standalone worker, without Torch. MCP endpoint:
`https://127.0.0.1:8444/jev/mcp`; it shares the MCP ingress through a Unix
socket. `jev_observe` exports Human R or Witch R as JSON/text. `jev_decide`
returns a proposed `step_world` call; `jev_step` executes through the same
platform session and native validators. Both require a frozen world and
valid actor/environment leases. Heartbeats continue during inference.

繁體：獨立選配程序，不依賴Torch。上述MCP入口經Unix socket共用8444。
可匯出人類R／女巫R文字或JSON，產生動作建議或經共用Step執行；需要
凍結世界及有效角色／環境會話，推論時維持心跳。

简体：独立可选程序，无Torch。上述入口共享8444；支持人类R／女巫R
文字或JSON、动作建议及共用Step。需要冻结世界与有效会话，推理时维持心跳。

```bash
08-jev-adapter/install-app-dep.sh
08-jev-adapter/start.sh
08-jev-adapter/start.sh --status
08-jev-adapter/start.sh --stop
```

EN: Start modules03/05 and a world first. Configure `TYPESAFE_API_KEY` in the
environment or ignored `data/jev.env`; symlinks are supported. No key enters
source or request logs. Every tool has the five shared `game_type` tags.
Default choices are neutral/north/south/east/west; callers may supply schema
validated move/look/operation choices. The server decides gameplay legality.

繁體：先啟動03／05及世界。金鑰使用環境變數或忽略的data/jev.env，支援連結；
不記入原始碼或請求日誌。工具具五種標籤；預設五個移動選項，也可提供共用
schema驗證的移動、朝向及操作選項，遊戲合法性由伺服器判定。

简体：先启动03／05及世界。密钥用环境变量或忽略文件，不写入源码及日志。
工具具五种标签；默认五个移动选项，也接受共用schema的动作，由服务器判定合法性。

EN: Connection failures stop immediately; three consecutive other provider
failures persist a stop in `data/api-state.json`. No automatic retries or
automatic reset of that stop. `jev_status` reads it without calling Jev.
Requests/results are in bounded `data/requests.jsonl` logs. Duplicate IDs are
cached for the latest256 operations in this worker; native Step also deduplicates.

繁體：連線失敗立即停止，其他連續三次失敗保存停止狀態；不自動重試或解除。
狀態工具不呼叫API。日誌有大小上限，最近256筆請求快取結果，原生Step亦去重。

简体：连接失败即停，其他连续三次失败保存停止状态，不自动重试或解除。
状态工具不调用API；日志有上限，最近256笔请求缓存，原生Step也去重。

EN: Protocol sources: [Choice](https://docs.typesafe.ai/primitives/choice)
and [Quick start](https://docs.typesafe.ai/introduction/quickstart).
繁體：上述連結為協定來源。简体：上述链接为协议来源。
