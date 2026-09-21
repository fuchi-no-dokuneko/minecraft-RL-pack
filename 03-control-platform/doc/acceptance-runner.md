# Acceptance runner / 驗收執行器 / 验收执行器

EN: Start A/B and both platforms. Native UAT and train-b must connect to B.
The sequential runner uses actual game processes, stores command exit codes,
and copies freshly modified evidence into separate case directories.
It stops on failure. Repeated runs preserve previous case folders.

繁體：先啟動A／B及兩平台；原生UAT與train-b連接B。循序執行真實遊戲，
保存退出碼與新證據；失敗即停，重跑保留舊案例目錄。

简体：先启动A／B及两平台；原生UAT与train-b连接B。顺序运行真实游戏，
保存退出码与新证据；失败即停，重跑保留旧案例目录。

```bash
03-control-platform/.local-tool-app/venv/bin/python \
  03-control-platform/src/test/run_acceptance.py \
  --output fan-out/acceptance-20260921 G01 G02
```

EN: Omit case IDs for G01–G20. Definitions live in src/test/acceptance.
G19/G20 restart or deliberately crash worlds; maximum two game JVMs.
Each result's scope limits its PASS: selected C4 fields do not prove full Reset.
The raw trace retains JVM diagnostics excluded from game-state comparisons.

繁體：省略編號執行全部；G19／G20會重啟或故意中止世界，最多兩個遊戲JVM。
PASS以scope為準，選定C4欄位不代表完整重置；排除比較的JVM診斷仍存於原始軌跡。

简体：省略编号执行全部；G19／G20会重启或故意中止世界，最多两个游戏JVM。
PASS以scope为准，选定C4字段不代表完整重置；排除比较的JVM诊断仍存于原始轨迹。

EN: review_acceptance.py validates 47 manually reviewed files containing three
criteria each, with inputs, expected/actual values, owners and evidence paths.
Missing evidence fails validation; file presence never determines functional PASS.
FAIL/BLOCKED require a missing condition and next experiment.

繁體：review_acceptance.py檢查47份人工審閱、每份三條驗收；須有輸入、
預期／實際值、責任及證據。檔案存在不等於功能通過；缺口須附下一實驗。

简体：审阅程序检查47份、每份三条验收；须有输入、预期／实际值、责任及证据。
文件存在不等于功能通过；缺口须附下一实验。
