# Monitoring / 監察 / 监测

EN: The world selector feeds world, actor, economy and score panels from the same platform snapshot. Each view identifies its world, episode and tick. Select an actor to inspect identity, health, controller, inventory, patrol and resources. Query buttons read paged advancements/storage, cameras and three-dimensional distance. Results retain metadata.

繁體：世界、角色、經濟與計分面板使用同一平台快照，標示世界、回合及 tick。選擇角色可查看生命、控制者、背包、巡邏及資源，按鈕查詢分頁成就、儲物櫃、鏡頭及三維距離；結果保留來源資料。

简体：世界、角色、经济与计分面板使用同一平台快照，标示世界、回合及 tick。选择角色可查看生命、控制者、背包、巡逻与资源；查询结果保留来源资料。

EN: Hunger and shared-storage switches acquire a MANUAL environment session, apply common SetConfig, then release it. Occupied control returns CONTROL_CONFLICT. The response shows applied tick and request ID; existing PLAY/FROZEN mode is preserved.

繁體：飢餓與儲物櫃開關取得 MANUAL 環境會話，呼叫共用設定後釋放；控制被占用時回傳衝突。回覆附生效 tick 及請求識別，保留原世界模式。

简体：开关通过共用会话和设置接口执行，占用时返回冲突，回复包含生效 tick 与请求标识，并保留世界模式。

EN: SSE retains the last cursor locally. Offline closes the stream; online resumes it. An expired cursor replaces the event view with current world snapshots. The live buffer retains 256 events and displays the selected world's latest 100. Platform restart cursors passed; active lease recovery remains open. Resource charts, training charts, all configuration fields and dedicated transaction detail views remain incomplete.

繁體：事件游標保存在本機，離線關閉串流，恢復後接續；過期游標改用世界快照。緩衝保留256筆，顯示所選世界最近100筆。平台重啟游標已測；會話恢復、資源與訓練圖表、完整設定與交易詳頁仍未完成。

简体：事件游标本地保存，离线关闭，恢复接续；过期时使用世界快照。会话恢复、资源与训练图表、完整设置及交易详情仍未完成。

EN / 繁 / 简: GUI evidence / 證據 / 证据: `fan-out/monitor-uat.json`, `monitor-native.log`, `monitor-web-uat.png`, `monitor-viewport-uat.png`. Two worlds, actor queries, pagination, setting rejection/change and four offline events passed. 過期游標案例需平台事件窗口已越過游標0。过期游标案例需要事件窗口已超过游标0。The expired-cursor case requires cursor 0 outside retention.

```bash
# Node/Chrome and an installed Playwright module are required.
PLAYWRIGHT_MODULE=/path/to/playwright/index.mjs \
03-control-platform/.local-tool-app/venv/bin/python \
07-webui/src/test/run_gui.py 07-webui/src/test/monitor_gui.mjs
```
