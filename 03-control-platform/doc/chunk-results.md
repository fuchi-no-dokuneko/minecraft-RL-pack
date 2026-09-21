# Chunk results / 區塊結果 / 区块结果

EN: Requirement 13.1–13.3 PASS on native worlds A/B. Profiles (view/simulation) 2/2 and 4/4 reached READY in 42.58/44.31 seconds, retaining world UUID and increasing incarnation. Five frozen samples per profile peaked at 665,726,976/689,733,632 RSS bytes. Final native holder counts were 961/1225; completed-load counters were 56/125. These short samples do not establish sustained capacity.

繁體：原生A/B世界通過13.1–13.3。視距／模擬距離2/2、4/4啟動42.58、44.31秒，保留世界身份並增加程序世代；各五次凍結取樣RSS峰值如上。區塊持有數961、1225，累計完成數56、125；短量測不代表持續容量。

简体：原生A/B世界通过13.1–13.3。两组启动、RSS及原生计数如上；身份保持且程序世代增加。短采样不代表持续容量。

EN: Baseline required/ready/forced sets contain four chunks. Scene blocks at x=-33 and 32 add two chunks; all six become ready. A human moving east for 100 ticks stops at x=15.7 with native horizontal_collision=true. Reset to castle_smoke releases both extra tickets and restores four ready chunks. B's world, incarnation, episode, tick, configuration and required/ready sets remain equal. During each A restart, B completes ten Steps.

繁體：基準四區塊；x=-33、32的場景方塊增加兩區塊，六區塊全部就緒。人類向東100tick停於x=15.7並回報原生水平碰撞。重置釋放兩張外圍票券；B的身份、回合、tick、設定與區塊集合不變，A每次重啟時B完成十次Step。

简体：基准四区块，外围场景增至六个且全部就绪；原生碰撞及重置释放票券通过。B状态不变，每次A重启期间完成十次Step。

EN: Evidence: root fan-out/chunk-settings-result.json, scene-tickets-result.json, mc096-runtime-verified-build.log and mc096-unit-tests.log. Reproduction: src/test/live_chunk_settings.py followed by live_scene_tickets.py; see instance-distances.md for launch settings. Running changes return BUSY; invalid distances reject before launch. Java build and 55 SDK/platform tests pass.

繁體：證據及重現程式如上；運行中改設定回傳BUSY，非法距離在啟動前拒絕。Java建置與55個測試通過。

简体：证据及复现程序如上；运行中修改及非法输入拒绝。Java构建与55个测试通过。
