# Camera identity / 鏡頭身份 / 镜头身份

EN: Native views carry every actor in the rendered dimension. The HUD selects
the explicit camera target, even when that actor is not the first record.
Startup fixtures wait for the requested pose, resource pack and current world
identity before collecting valid RGB observations. A timed-out Step retains
its actual tick and its transition is discarded.

繁體：原生視圖包含該維度的角色；HUD 按鏡頭目標識別選取角色，
不依賴資料順序。啟動測試先確認所需姿態、資源包及當前世界身份。
影格逾時仍回覆實際 tick，該轉移不進入經驗池。

简体：原生视图包含该维度的角色；HUD 按镜头目标标识选取角色，
不依赖数据顺序。启动测试先确认所需姿态、资源包及当前世界身份。
影格超时仍返回实际 tick，该转移不进入经验池。
