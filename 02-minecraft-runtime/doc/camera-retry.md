# Camera retry / 鏡頭重試 / 镜头重试

EN: Retry a frozen camera when its required chunks are not ready.
An unknown actor is a terminal result for that configuration; another valid
camera must keep a stable view sequence until a tick or camera change.
The native regression resets one target away while retaining a second camera
and verifies its matching debug facts without advancing simulation.

繁體：凍結鏡頭在必要區塊未就緒時重試。目標角色不存在時回覆錯誤，
不得因此持續重送其他有效鏡頭。原生回歸測試刪除舊目標，驗證另一
鏡頭與 debug 資料保持一致，模擬 tick 不變。

简体：冻结镜头在必要区块未就绪时重试。目标角色不存在时返回错误，
不得因此持续重发其他有效镜头。原生回归测试删除旧目标，验证另一
镜头与 debug 数据保持一致，模拟 tick 不变。
