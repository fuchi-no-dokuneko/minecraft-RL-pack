# Registry acceptance / 登記驗收 / 登记验收

EN: Requirements05.1–05.3 PASS for the native two-world scope. Registration preserves decision sources; explicit Actor acquisition changes the selected controller. One spawn-multiplier broadcast returns each world's applied tick and effective value. A paused training world does not stop the second job.

繁體：本機兩世界通過05.1–05.3：登記保留決策來源，接管才變更指定控制者；生成倍率廣播回覆各世界生效tick及值；暫停訓練世界不阻塞另一任務。

简体：本机两世界通过05.1–05.3：登记保留决策来源，接管才变更指定控制者；生成倍率广播回复各世界生效tick和值；暂停训练世界不阻塞另一任务。

EN: MC127 resets both worlds. A stays at tick0 while B completes ten Observe queries and ten Step1 movement actions, reaching tick10. Ten ACTOR_ACTION events match B's request IDs, episode and world. A's episode, Actors, day cycle, occupancy and effective configuration remain equal. No game simulation is mocked.

繁體：MC127重置兩世界；A維持tick0，B完成十次Observe及十次Step1移動至tick10。十筆ACTOR_ACTION對應B的請求、回合及世界；A回合、角色、日夜、佔領及設定不變。未模擬遊戲。

简体：MC127重置两世界；A维持tick0，B完成十次Observe及十次Step1移动至tick10。十笔ACTOR_ACTION对应B的请求、回合和世界；A回合、角色、日夜、占领及设置不变。未模拟游戏。

```bash
PYTHONPATH=03-control-platform/src/test \
03-control-platform/.local-tool-app/venv/bin/python \
03-control-platform/src/test/live_registry_isolation.py
```

EN: Requires READY A/B. Evidence: `fan-out/registry-job-isolation-result.json`, `registry-job-a.json`, `registry-job-b.json`. Earlier evidence: `registration-history-result.json`, `broadcast-native.json`, `job-isolation.json`. The earlier independent-job test includes delay, Reset, crash and restart. Capacity thresholds and complete feature activation remain separate requirements.

繁體：須先有READY A/B。證據如上；既有獨立任務測試含延遲、Reset、崩潰及重啟。容量門檻及完整功能激活另行驗收。

简体：须先有READY A/B。证据如上；已有独立任务测试含延迟、Reset、崩溃及重启。容量门槛及完整功能激活另行验收。

[Registration / 註冊 / 注册](registration-results.md) · [Broadcast / 廣播 / 广播](broadcasts.md)
