# Browser UAT / 瀏覽器驗收 / 浏览器验收

EN: `src/test/run_gui.py` blocks resource polling in its own browser contexts
by default. Gameplay, identities and event tests still use the real platform.
Resource panels are not accepted by these runs. After feature, model and Jev
checks, set `UAT_ALLOW_RESOURCE_SAMPLING=1` for `metrics_gui.mjs`; select the
completed training job with `UAT_TRAINING_JOB`. The runner records these options.
Existing external browser sessions are never reused or closed.

繁體：功能驗收的自建瀏覽器預設阻擋資源輪詢，玩法、身份及事件仍使用真實
平台；這些測試不判定資源圖表通過。功能、模型與Jev檢查完成後，設定
`UAT_ALLOW_RESOURCE_SAMPLING=1` 執行 `metrics_gui.mjs`，並以
`UAT_TRAINING_JOB` 選取已完成的訓練任務。不操作其他瀏覽器工作階段。

简体：功能验收默认阻挡自建浏览器的资源轮询，玩法与事件仍连接真实平台。
功能、模型和Jev检查完成后，设置 `UAT_ALLOW_RESOURCE_SAMPLING=1` 执行
资源图表测试，并用 `UAT_TRAINING_JOB` 指定已完成任务。运行记录保存这些
选项；不会复用或关闭其他浏览器会话。
