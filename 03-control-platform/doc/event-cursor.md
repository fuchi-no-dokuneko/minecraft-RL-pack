# Event cursors / 事件游標 / 事件游标

EN: Production Registry reserves 10,000 event IDs in `data/event-cursor.txt` before publishing them. A file lock, fsync and atomic replacement persist the upper bound. Restart skips the unused range; cursors remain opaque and may contain gaps. Preserve this file with platform data. The event buffer remains bounded to 10,000 entries; unavailable history returns SNAPSHOT_REQUIRED and current world snapshots.

繁體：平台先在資料目錄保留一萬個事件編號，透過檔案鎖、同步寫入與原子替換保存上限。重啟跳過未使用區段，游標可能有間隔；請隨平台資料保留該檔案。事件缓衝仍為一萬筆，歷史不可用時回傳快照接續。

简体：平台先持久保留一万个事件编号，重启跳过未使用区段，游标可能有间隔。请随平台数据保留该文件；历史不可用时使用当前世界快照接续。

EN: Before the fix, saved cursor 6 with nine new events after restart resumed at 7, silently skipping the new events 1–6. The regression and range rollover cases now pass. Two real platform restarts reconnected both native Minecraft worlds with unchanged world incarnation and episode. PLAY continued; FROZEN stayed at tick 0. The durable-counter restart moved cursor 9 to snapshot cursor 10008. The first restart migrated the previous in-memory service.

繁體：修正前，舊游標6遇到重啟後九筆事件時會漏過新事件1至6。回歸與區段耗盡案例已通過。兩次平台實機重啟後，兩個Minecraft世界的程序世代與回合保持原值；PLAY繼續、FROZEN維持tick0。持久計數重啟後，游標9接續至快照游標10008。

简体：修正前会漏过重启后的早期事件；回归与区段耗尽案例已通过。两次实机重启均恢复两个世界连接；PLAY继续、FROZEN保持tick0，持久计数的游标9接续至10008。

EN: This qualifies event cursor recovery, not restoration of active actor/environment leases. That lifecycle remains open. Tests use two existing worlds without active control leases.

繁體：本項驗證事件游標復原；有效角色與環境會話的重啟恢復仍未完成。案例使用無控制會話的兩個世界。

简体：本项验证事件游标恢复；有效控制会话的重启恢复仍未完成。案例使用无控制会话的两个世界。

EN / 繁 / 简: Evidence / 證據 / 证据: `fan-out/sse-restart-before-fix.json`, `sse-restart-tests.log`, `sse-restart-native.json`, `sse-restart-native.log`, `sse-restart-uat.png`. Run / 執行 / 执行: `03-control-platform/test.sh -q`; desktop runner `07-webui/src/test/run_gui.py 07-webui/src/test/cursor_restart_gui.mjs` (Node, Chrome, PLAYWRIGHT_MODULE).
