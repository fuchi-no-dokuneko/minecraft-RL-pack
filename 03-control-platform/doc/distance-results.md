# Distance result / 距離結果 / 距离结果

EN: MC060 PASS for the native distance matrix. Two human actors start five blocks apart. After two settling ticks and one jump tick, one foot rises to y=64.41999998688698; their distance becomes 5.017608991241253. Reversing the pair gives the same result. Querying the original snapshot still returns distance5 at tick0; an actor's distance to itself is zero.

繁體：MC060原生距離矩陣PASS。兩個人類初距五格；先推進兩tick，再跳躍一tick，腳部升至y=64.41999998688698，距離為5.017608991241253。反向查詢相等；舊快照仍回tick0距離五，自身距離零。

简体：MC060原生距离矩阵PASS。两个人类初距五格；先推进两tick，再跳跃一tick，脚部升至y=64.41999998688698，距离为5.017608991241253。反向查询相等；旧快照仍为tick0距离五，自身距离零。

EN: Two live zombies at distance3 tie; the lower logical UUID wins. A target point four blocks higher gives distance5. A half-open region excludes the right actor, selecting the left. Dead candidates are excluded. Empty species, excluded height, dead actor and mismatched dimension requests return the expected code, null distance and matching snapshot ID.

繁體：兩隻存活殭屍距離同為三時取較小邏輯UUID；目標點提高四格後距離五。半開區域排除右側角色，選中左側；死亡候選排除。空物種、高度排除、死亡角色及維度不符皆回預期碼、空距離及相同快照ID。

简体：两只存活僵尸同距三时取较小逻辑UUID；目标点提高四格后距离五。半开区域排除右侧，选中左侧；死亡候选排除。空物种、高度排除、死亡角色与维度不符均返回预期码、空距离及同一快照ID。

```bash
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_distance_matrix.py
```

EN: Evidence: `fan-out/distance-matrix-result.json`, `distance-matrix-trace.json`, `distance-matrix-run.log` (exit0). The first fixture expected a jump after one settling tick and failed; it remains in `distance-initial-contact/`. MC112 adds actual Nether travel, reload and return; see `02-minecraft-runtime/doc/dimensions.md`. Full player parity remains separate.

繁體：結果、請求及退出碼0日誌存於fan-out。首個夾具只等待一tick便預期跳起而失敗，保存在distance-initial-contact；MC112已補實際地獄轉移、重載及返回，詳見維度文件；完整玩家對照另列。

简体：结果、请求及退出码0日志保存在fan-out。首个夹具仅等待一tick就预期跳起而失败，已保留；MC112已补实际地狱转移、重载及返回，详见维度文件；完整玩家对照另列。
