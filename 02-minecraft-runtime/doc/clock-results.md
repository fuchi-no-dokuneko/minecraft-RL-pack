# Clock results / 時鐘結果 / 时钟结果

EN: Requirement 11.1–11.3 passed on native world A. With day_minutes=10 and night_minutes=[10,20], four nights lasted 12,000/24,000/24,000/24,000 ticks. Every boundary returned the expected phase and zero phase elapsed time; the final simulation tick was 132,000.

繁體：需求11.1–11.3於原生A世界通過。白天10分鐘、夜晚清單[10,20]的四晚長度為12,000／24,000／24,000／24,000 tick；各邊界階段正確、階段計時為零，最終為132,000 tick。

简体：需求11.1–11.3在原生A世界通过。四晚长度为12,000／24,000／24,000／24,000 tick，阶段边界正确，累计132,000 tick。

EN: A separate compact fixture uses day/refill=0.025 minutes and nights=[0.025,0.05]. PLAY at 20 TPS and SPRINT produce identical ordered phase, potion-refill and revival events through tick330. The dead zombie revives at tick30. PLAY may stop after tick330; only the declared comparison window is compared.

繁體：另以白天及補給0.025分鐘、夜晚[0.025,0.05]比較330 tick。20 TPS PLAY與SPRINT的日夜、補給及復活事件序列相等，殭屍於tick30復活；PLAY停機可稍晚，僅比較宣告視窗。

简体：短夹具比较330 tick；20 TPS PLAY与SPRINT的日夜、补给及复活事件序列相等。PLAY可稍晚停止，比较窗口固定。

EN: Six invalid Reset configurations cover an empty night list, negative day/night durations and fractional-tick day/night/refill durations. Each returns CONFIG_INVALID, actual_ticks=0 and preserves the episode and tick. This clock result does not qualify all vanilla player abilities or complete Reset state.

繁體：六種錯誤配置涵蓋空夜晚清單、負時間及非整數tick換算，全部回傳CONFIG_INVALID、不推進tick且保留回合；完整玩家能力及Reset仍另驗。

简体：六种错误配置全部拒绝，实际tick增量为零且保留回合。完整玩家能力及Reset另行验收。

EN / 繁 / 简: Run / 執行 / 执行:
`03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_clock_schedule.py`

EN / 繁 / 简: Evidence / 證據 / 证据: `fan-out/clock-schedule-result.json`, `clock-schedule-trace.jsonl`, `mc091-clock-schedule.log`. Results include effective requests, world/episode IDs, events and wall-clock durations / 含設定、身份、事件及耗時 / 含配置、身份、事件及耗时。
