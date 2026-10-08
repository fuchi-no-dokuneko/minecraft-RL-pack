# Lease owners / 租約持有者 / 租约持有者

EN: The MCP SDK creates a lifespan for each transport session. Acquiring an
actor starts that session's renewal worker even when another session owns the
environment. Protocol pings check the owning transport. Actor-only heartbeats
validate actor leases without extending another controller's environment lease.
Releasing an environment preserves independently held actors; releasing or
transferring an actor removes only its matching grant. Incarnation changes
discard old renewal state. Retries cannot overwrite newer grant bookkeeping.

繁體：MCP 每條連線有獨立生命週期。只取得角色亦啟動續租，心跳核對
持有者連線及角色租約，不替另一控制者延長世界租約。釋放世界保留
獨立角色控制；釋放或交接角色只移除對應租約。程序世代變更清除舊
續租狀態，舊請求重送不得覆蓋較新的控制紀錄。

简体：MCP 每条连接有独立生命周期。只取得角色亦启动续租，心跳核对
持有者连接及角色租约，不替另一控制者延长世界租约。释放世界保留
独立角色控制；释放或交接角色只移除对应租约。程序世代变更清除旧
续租状态，旧请求重发不得覆盖较新的控制记录。
