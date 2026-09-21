# Measured RGB / RGB實測 / RGB实测

EN: Two native worlds completed 300s warm-up and 1800s measurement on this 16.4GB, i7-1255U/Iris Xe workstation. Each had a separate 256×256 renderer; a third renderer displayed UAT. Workload: castle witch, neutral Step10, automatic Reset, no model or replay buffer.

繁體：本機16.4GB、i7-1255U／Iris Xe，兩原生世界各有256×256渲染端，另有UAT。暖機300秒、量測1800秒；城堡女巫、neutral Step10、自動重置，無模型及經驗池。

简体：本机16.4GB、i7-1255U／Iris Xe，两原生世界各有256×256渲染端，另有UAT。暖机300秒、量测1800秒；城堡女巫、neutral Step10、自动重置，无模型及经验池。

| Metric / 指標 / 指标 | A | B |
|---|---:|---:|
| Valid frames / 有效影格 / 有效帧 | 14007 | 13989 |
| Transitions/s / 每秒轉移 / 每秒转移 | 7.781 | 7.771 |
| Step p95 ms | 183.35 | 184.09 |
| Reset count / 重置數 / 重置数 | 70 | 70 |
| Frame errors / 影格錯誤 / 帧错误 | 0 | 0 |

EN: Throughput, latency and frame consistency passed. Original zero-swap result **FAIL**: 244,486,144 bytes. User-amended result **PASS**; [criteria](acceptance-amendment.md). RAM peak was 82.63%, total tracked RSS ratio 0.98972, OOM delta zero. Shared desktop activity prevents attributing all swap writes to Minecraft. Original evidence retained.

繁體：吞吐、延遲與影格一致性通過；原零swap標準FAIL，修訂結果PASS：全機swap寫入增加244,486,144位元組。RAM峰值82.63%、總RSS比0.98972、OOM零；共用桌面負載使swap來源無法全歸因Minecraft。原證據保留。

简体：吞吐、延迟与帧一致性通过；原零swap标准FAIL，修订结果PASS：全机swap写入增加244,486,144字节。RAM峰值82.63%、总RSS比0.98972、OOM零；共享桌面负载使swap来源不能全归因Minecraft。原证据保留。

EN: [Reproduce](capacity-rgb.md). Evidence: `fan-out/capacity-two-rgb-20260921-1843/`. GPU readback p95: 3.22/3.36ms; local WorldLink transport/encoding residual p95: 5.48/4.79ms. LAN and 20–30 worlds untested; single-world RGB is [measured separately](capacity-one-rgb-results.md).

EN: Correction: nested offset/FOV fields were ignored in this run. Effective camera: (0.5,66.5,-15.65), FOV55. MC122 moves tracking fields to the supported top level and checks rendered values; FOV50 was measured separately in the single-world run.

繁體：更正：本次巢狀鏡頭欄位未生效；實際位置(0.5,66.5,-15.65)、FOV55。MC122修正並核對渲染值，FOV50已於單服另測。

简体：更正：本次嵌套镜头字段未生效；实际位置(0.5,66.5,-15.65)、FOV55。MC122修正并核对渲染值，FOV50已于单服另测。
