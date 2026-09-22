# Shutdown grace / 關服寬限 / 关服宽限

EN: Minecraft instances and native probes allow 45 seconds for SIGTERM shutdown.
Other subprocess users retain the 12-second default. This lets vanilla chunk and
entity storage finish before the existing forced-stop fallback. No unrelated
processes are selected.

繁體：Minecraft實例及原生探針等待SIGTERM關服最多45秒，其他程序維持12秒。
原版區塊及實體存檔可先完成，逾時才使用既有強制停止；不選取無關程序。

简体：Minecraft实例及原生探针等待SIGTERM关服最多45秒，其他程序维持12秒。
先等待区块及实体存档，超时才强制停止；不选择无关进程。

EN: The cross-dimension save test took 21.270 seconds and exited 0. Its resumed
world preserved the complete fixture; resume shutdown took 3.452 seconds, exit 0.
The previous 12-second run restarted as UNCLEAN_RESET. Existing process/context
and instance-setting tests passed: 21 cases. Evidence:
`fan-out/dimension-reload/*-stop.json`, `fan-out/mc152-process-tests.log`.

繁體：跨維度存檔關服21.270秒、退出碼0；重啟完整恢復夾具，再關服3.452秒、
退出碼0。舊12秒案例重啟被識別為UNCLEAN_RESET。既有程序及實例設定21例通過。

简体：跨维度存档关服21.270秒、退出码0；重启完整恢复，再关服3.452秒、退出码0。
旧12秒案例重启为UNCLEAN_RESET。既有进程及实例设置21例通过。
