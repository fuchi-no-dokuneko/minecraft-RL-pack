# Persistence / 持久化 / 持久化

EN: Request identity is persisted before submitting a mutation. Failure before
submission returns WORLD_UNAVAILABLE with zero ticks. Result or episode-state
write failure after submission returns OUTCOME_UNKNOWN and sampling=discard,
retaining known tick facts. Replays never resubmit that mutation. HTTP 5xx and
transport errors make the SDK query the original request ID.

繁體：先保存請求身份，再提交變更。提交前儲存失敗回覆世界不可用及
零 tick；提交後結果或回合狀態寫入失敗，回覆不確定且不可採樣，保留
已知 tick。重送不再次執行；SDK 遇 HTTP 5xx 或傳輸錯誤查詢原請求。

简体：先保存请求身份，再提交变更。提交前存储失败回复世界不可用及
零 tick；提交后结果或回合状态写入失败，回复不确定且不可采样，保留
已知 tick。重发不再次执行；SDK 遇 HTTP 5xx 或传输错误查询原请求。

EN: Each world has its own history and episode-state writer. Episode metadata
uses atomic files under episodes.worlds; legacy episodes.json remains readable.
Mutation completion waits for that world's metadata. Event ID ranges are
reserved durably at startup and prefetched off the event loop. If reserved IDs
are exhausted before refill completes, publication fails closed; no unreserved
ID is exposed. This does not promise availability during a total disk failure.

EN: Failed range reservations retry after a short backoff. Recovery rereads the
durable high-water mark; IDs from an uncertain reservation are never reused.
繁體：預留失敗會退避重試；恢復時重讀持久化上界，不重用不確定編號。
简体：预留失败会退避重试；恢复时重读持久化上界，不重用不确定编号。

繁體：各世界獨立寫入紀錄及回合狀態，完成回覆等待該世界持久化。
事件編號預先保留並於背景補充；耗盡時拒絕發布未保留編號。
简体：各世界独立写入记录及回合状态，完成回复等待该世界持久化。
事件编号预先保留并于后台补充；耗尽时拒绝发布未保留编号。
