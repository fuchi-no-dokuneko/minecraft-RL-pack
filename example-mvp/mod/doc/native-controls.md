Native input / 原生輸入 / 原生输入

R acquires the human Actor; U releases it. WASD moves, Space jumps,
Right aims at 90°, J attacks, F shoots, K summons. Mouse yaw also aims.
Fabric key bindings and a keyboard adapter send ActorAction through the
shared server validator. Frozen input waits for Step. Conflicting vanilla
bindings are intercepted before vanilla dispatch.

R 取得人形角色控制權，U 釋放。WASD 移動、空白跳躍、右鍵方向鍵瞄準
90°、J 近戰、F 射擊、K 召喚；滑鼠方向也會送出瞄準。
凍結輸入等待步進，所有動作共用伺服器驗證器。

R 取得人形角色控制权，U 释放。WASD 移动、空格跳跃、右方向键瞄准
90°、J 近战、F 射击、K 召唤；鼠标方向也会发送瞄准。
冻结输入等待步进，所有动作共用服务器验证器。

Run `client-observer/launch.sh`, then `./run-python tools/wait-observer.py`.
Execute `./run-python client-observer/test-native-input.py` for actual XTest
keyboard injection. `test-native-disconnect.py` closes the owned observer.

Evidence / 證據 / 证据:
`evidence/commands/1788803602662316266-complete-native-keyboard-flow.json`.
The input flow passed. The latest disconnect test still requires execution.
輸入流程已通過；最新斷線測試仍待執行。
输入流程已通过；最新断线测试仍待执行。
