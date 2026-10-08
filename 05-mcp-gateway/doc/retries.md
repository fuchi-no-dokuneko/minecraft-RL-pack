# Request identity / 請求身份 / 请求身份

EN: Every control mutation requires `world_uuid`, `incarnation`, `episode_id`
and a caller-generated `request_id`. Read the world identity from `list_worlds`
before a new operation. Keep the entire request unchanged when retrying after
a lost reply, including the original episode for Reset. A new intention uses
a new request ID. Cached replies do not renew released leases or restore old
control ownership. A changed process incarnation requires fresh acquisition.

繁體：所有控制變更均要求世界、程序世代、回合及呼叫端產生的請求ID。
新操作先查世界身份；回覆遺失時以完全相同參數重送，Reset也保留原回合。
不同操作使用新ID。舊回覆不會恢復已交出的控制權，程序重啟後須重新取得。

简体：所有控制变更均要求世界、进程世代、回合及调用端生成的请求ID。
新操作先查世界身份；回复丢失时以完全相同参数重送，Reset也保留原回合。
不同操作使用新ID。旧回复不会恢复已交出的控制权，进程重启后须重新获取。
