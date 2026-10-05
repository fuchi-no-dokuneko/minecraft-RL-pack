# Gym identity checks / Gym身份驗證 / Gym身份验证

EN: Each Reset creates a new episode UUID, and the public step info preserves
that UUID. Gymnasium's default determinism check compares the entire info
dictionary, so calling it directly on this interface reports different info.
The original failure is retained in the 20261006 UAT evidence.

繁體：每次Reset產生新回合UUID，公開step資訊保留該UUID。Gymnasium預設
確定性檢查比較整份info，因此直接檢查此接口會報資訊不同；原始失敗保留於
20261006 UAT證據。

简体：每次Reset生成新回合UUID，公开step信息保留该UUID。Gymnasium默认
确定性检查比较整份info，因此直接检查此接口会报信息不同；原始失败保留于
20261006 UAT证据。

EN: `src/test/semantic_checker.py` projects only `episode_id` from the checker
view. Observations, rewards, termination, tick counts and all remaining info
still undergo Gym's unchanged determinism assertions. Separate assertions
require a new UUID for every Reset and the correct UUID on every step. SB3
checks the original interface. No runtime identity is replaced or suppressed.

繁體：測試適配器只從檢查視圖移除episode_id；觀測、獎勵、終止、tick及其他
資訊仍接受原檢查。另驗證每次Reset的新UUID及每次step的正確歸屬。
SB3檢查原始接口；運行期身份沒有替換或隱藏。

简体：测试适配器仅从检查视图移除episode_id；观察、奖励、终止、tick及其他
信息仍接受原检查。另验证每次Reset的新UUID及每次step的正确归属。
SB3检查原始接口；运行期身份没有替换或隐藏。
