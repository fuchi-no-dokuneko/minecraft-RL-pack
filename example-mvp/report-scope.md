# Scope / 範圍 / 范围

Evaluation completion means each route has an evidence-backed conclusion.
It does not mean every possible Minecraft mechanic has been implemented.
The human Actor executes the specified MVP interactions through a browser
or a native input proxy. It has nine inventory slots and instant digging;
the vanilla survival reference has 41 total slots and 150-tick bare-hand
stone mining. Full vanilla player parity therefore remains FAIL.

評估完成代表每項路線都有實測結論，不代表已實作所有 Minecraft 能力。
人形 Actor 可經瀏覽器或原生輸入端執行 MVP；背包九格、挖掘立即完成。
原版生存對照為總共 41 格、空手挖石 150 tick，完整玩家能力對齊仍為 FAIL。

评估完成表示每条路线都有实测结论，不表示已实现所有 Minecraft 能力。
人形 Actor 可通过浏览器或原生输入端执行 MVP；背包九格、挖掘立即完成。
原版生存对照为共 41 格、空手挖石 150 tick，完整玩家能力对齐仍为 FAIL。

Reproduce these gaps: run the browser inventory/dig workflow and
`./mod/run-gametest.sh`; compare `server/config/content-config/capabilities.yaml` with
`evidence/gametest/survival-reference.json.gz`. Swimming controls, mounts,
sleep, hunger, enchanting, portals and elytra are not implemented in the
Actor adapter. The next experiment is a tick-based mining-progress adapter
against the same survival GameTest, followed by inventory parity.

重現方式：執行瀏覽器背包／挖掘流程與上述 GameTest，對照能力表與存證。
游泳輸入、坐騎、睡眠、飢餓、附魔、傳送門與鞘翅尚未實作。
下一個實驗為 tick 挖掘進度 adapter 對照生存 GameTest，再擴充背包。
重现方式：执行浏览器背包／挖掘流程与上述 GameTest，对照能力表与证据。
游泳输入、坐骑、睡眠、饥饿、附魔、传送门与鞘翅尚未实现。
下一个实验为 tick 挖掘进度 adapter 对照生存 GameTest，再扩展背包。

CraftGround integration is a capture-only source fork. The project owns
the server tick barrier and Actor adapter; it does not run the upstream
launcher or full upstream environment. Policies train on CPU on this Iris Xe
workstation. Browser world rendering reconstructs server snapshots; native
image observations come from actual Minecraft OpenGL rendering.

CraftGround 僅接入擷取來源；同步屏障與 Actor adapter 為自建，策略使用 CPU。
瀏覽器重建伺服器快照，原生圖像則取自 Minecraft OpenGL。
CraftGround 仅接入采集源码；同步屏障与 Actor adapter 为自建，策略使用 CPU。
浏览器重建服务器快照，原生图像则来自 Minecraft OpenGL。
