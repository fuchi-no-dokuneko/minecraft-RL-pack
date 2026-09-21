# Handoff recovery / 交接復原 / 交接恢复

EN: TransferActor and ReleaseEnvironment each keep one request_id throughout retry. pending_handoff records the target, original lease, both request IDs, phase and confirmed ticket. Repeat handoff with the same controller after a transport exception. Successful actor transfer renews the replacement lease while the world remains owned. A final Observe verifies the current actor session and episode before returning success.

繁體：角色換手與釋放世界各保留固定request_id；pending_handoff保存目標、原租約、兩請求、階段及已確認交接資料。傳輸例外後對相同控制者重試；換手確認後更新新租約，最後觀察核對角色會話及回合才回報成功。

简体：角色转移与释放世界各保留固定request_id；pending_handoff保存目标、旧租约、两个请求、阶段及已确认交接数据。传输异常后对相同控制者重试；确认转移后续期新租约，最终观察核对角色会话及回合才返回成功。

EN: Pending handoff rejects Step, Reset and a different transfer target. The six native cases inject client transport errors before submission or after response for TransferActor, ReleaseEnvironment and final Observe. Retry keeps the same episode and tick10, rejects both old sessions, and resumes at tick20. Each mutation uses one request ID; committed replies are replayed.

繁體：交接未定時拒絕Step、Reset及更換目標。六個原生案例在三階段提交前或收到回覆後注入客戶端傳輸錯誤；重試保留同回合tick10，舊會話拒絕，接續至tick20；每次變更只用一個請求識別。

简体：交接未定时拒绝Step、Reset及更换目标。六个原生案例在三阶段提交前或收到响应后注入客户端传输错误；重试保持同回合tick10，拒绝旧会话，接续到tick20；每次变更只用一个请求标识。

EN: Two delayed-retry cases let leases expire. Recovery returns CONTROL_CONFLICT, never a valid ticket; the next environment resets successfully. Before repair, a lost successful TransferActor reply caused an unrecoverable conflict. Run live_handoff_fault.py and live_handoff_expiry.py with the RL venv. Evidence: fan-out/handoff-fault-result.json, handoff-expiry-result.json and mc109-handoff-before/.

繁體：另兩案例讓租約過期，復原回傳控制衝突而非有效交接，新環境重置成功。修正前換手成功回覆遺失後無法重試；重現及證據如上。

简体：另两案例让租约过期，恢复返回控制冲突而非有效交接，新环境重置成功。修正前转移成功响应丢失后无法重试；重现及证据如上。
