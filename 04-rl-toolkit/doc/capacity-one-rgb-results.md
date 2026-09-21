# One-world RGB / 單世界RGB / 单世界RGB

EN: The native 300-second warm-up and 1,800-second measurement completed, exit0. Frame correctness, throughput and latency passed. Original zero-swap result: **FAIL**. User-amended result: **PASS**; see [amendment](acceptance-amendment.md). One game JVM, one native 256×256 training renderer and the visible UAT renderer ran on the existing 16.4GB/Iris Xe workstation; no model or replay buffer.

繁體：原生暖機300秒、量測1800秒完成，退出0；影格、吞吐及延遲通過。原零swap標準FAIL；使用者接受swap後修訂結果PASS。本機16.4GB／Iris Xe，一個遊戲JVM、256×256訓練端及可見UAT端，無模型及經驗池。

简体：原生暖机300秒、量测1800秒完成，退出0；帧、吞吐及延迟通过。原零swap标准FAIL；用户接受swap后修订结果PASS。本机16.4GB／Iris Xe，一个游戏JVM、256×256训练端及可见UAT端，无模型及经验池。

| Metric / 指標 / 指标 | Actual / 實測 / 实测 |
|---|---:|
| Valid RGB / 有效影格 / 有效帧 | 24,271 |
| Transitions/s / 每秒轉移 / 每秒转移 | 13.484 |
| Step p50 / p95 ms | 69.98 / 87.57 |
| Resets / 重置; p95 ms | 121; 234.33 |
| Frame errors / 影格錯誤 / 帧错误 | 0 |
| RAM peak / RAM峰值 | 61.93% |
| Last/first RSS / 後前RSS / 后前RSS | 0.81806 |
| Swap writes / swap寫入 / swap写入 | 1,551,663,104 bytes |
| OOM delta / OOM增量 | 0 |
| GPU readback p95 ms / GPU讀回 / GPU读回 | 3.29 |
| Local transport+encoding p95 ms / 本機傳輸編碼 / 本机传输编码 | 2.34 |

EN: Castle witch, neutral Step10, automatic Reset. Every frame checked actual tracking offset[-3,4,0], FOV50, world/episode/tick and render state. These measurements do not identify all sources of system swap traffic. Local transport is not LAN latency. Original results and amended-result.json remain separate; two-world camera correction is retained.

繁體：城堡女巫neutral Step10、自動重置；逐張核對實際位移鏡頭、FOV50及世界、回合、tick與渲染狀態。全機swap來源未全歸因；本機傳輸不代表LAN。雙世界結果及鏡頭更正分開保存。

简体：城堡女巫neutral Step10、自动重置；逐帧核对实际镜头、FOV50及世界、回合、tick和渲染状态。全机swap来源未全归因；本机传输不代表LAN。双世界结果与镜头更正分开保存。

EN / 繁 / 简: Evidence / 證據 / 证据: `fan-out/capacity-one-rgb-20260921-1936/`; [command / 指令 / 命令](capacity-rgb.md). Use `--world b` only / 僅用B / 仅用B.
