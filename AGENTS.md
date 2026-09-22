# Workspace / 工作區 / 工作区

EN: Never edit files under `example-mvp`; they are the archived reference. Implement behavior in numbered modules. Keep authored files below 3 KB. Markdown must include English, Traditional Chinese and Simplified Chinese and stay below 200 lines. Never commit data, credentials, dev-log, fan-in or fan-out. Do not invoke sudo or Docker.

繁體：不得修改 `example-mvp` 內的舊原型；新功能放在編號模組。手寫檔案小於 3 KB，Markdown 使用英、繁、簡三語且少於 200 行。不得提交資料、金鑰、dev-log、fan-in 或 fan-out，不執行 sudo 或 Docker。

简体：不得修改 `example-mvp` 内的旧原型；新功能放在编号模块。手写文件小于 3 KB，Markdown 使用英、繁、简三语且少于 200 行。不得提交数据、密钥、dev-log、fan-in 或 fan-out，不执行 sudo 或 Docker。

EN: Other AI agents may test websites on another screen. Preserve their processes, browser sessions and window contents. The user permits mouse and keyboard takeover for this project's Minecraft GUI; other agents do not use the mouse. Target project-owned processes and windows only.

繁體：其他AI可能在另一螢幕測試網站；不得干擾其程序、瀏覽器工作及視窗內容。使用者准許本專案Minecraft GUI接管滑鼠與鍵盤，其他AI不使用滑鼠；操作只限專案所屬程序及視窗。

简体：其他AI可能在另一屏幕测试网站；不得干扰其进程、浏览器工作及窗口内容。用户允许本项目Minecraft GUI接管鼠标与键盘，其他AI不使用鼠标；操作仅限项目所属进程及窗口。

EN: Complete features before stress testing. Do not run CPU or memory monitoring until all features are complete. Swap I/O is acceptable. Test frames, but pixel-perfect accuracy is not required; preserve frame identity and readiness checks.

繁體：功能全部完成後才壓測及監測CPU／記憶體。接受swap I/O；仍須測試影格，不要求像素百分百精確，但保留影格身份及就緒檢查。

简体：功能全部完成后才压测及监测CPU／内存。接受swap I/O；仍须测试影格，不要求像素百分百精确，但保留影格身份及就绪检查。

EN: Order: features, tests, Jev, 1–2-world pressure tests, then optimization. Jev is a separate module; game_* enums are shared MCP tags. Close project UI at completion. The user permits dev-log/private project backups to the specified private GitHub repo, with no push timeout.

繁體：次序為功能、測試、Jev、一至兩服壓測及按需優化。Jev獨立模組；game_*是共用MCP標籤。完成後關閉專案UI。指定私人GitHub備份可含dev-log及私人專案資料，push不設逾時。

简体：依次完成功能、测试、Jev、一至两服压测及按需优化。Jev独立模块；game_*为共用MCP标签。完成后关闭项目UI。指定私人GitHub备份可含dev-log及私人项目资料，push不限时。
