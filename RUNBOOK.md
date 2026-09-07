# Run / 執行 / 执行

Use the project account on Ubuntu with Java build and graphics prerequisites.
System package installation belongs to the administrator; no sudo is needed below.
以專案帳號執行；系統套件由管理員預先安裝，下列指令不需 sudo。
使用项目账号执行；系统软件包由管理员预装，以下命令不需要 sudo。

```bash
./install-local-build.sh
./server/install-local.sh
./mod/install-local.sh
./tools/certificate.sh
./tools/build-mod.sh build
./client-browser/install-local.sh
./client-observer/install-local.sh
./run-python -m lab.scenario a
./run-python -m lab.scenario b
./labctl start api
```

Open `https://127.0.0.1:18443/` and accept the local self-signed certificate.
開啟上述網址並信任本機自簽憑證；瀏覽器提供附身控制與區域畫面。
打开上述网址并信任本机自签证书；浏览器提供附身控制与区域画面。

```bash
./labctl status a
./labctl stop a
./labctl start a
./run-python -m pytest -q server/src/test
./mod/run-gametest.sh
./run-python tools/test-reference-redstone.py
```

Native observer: run `./client-observer/launch.sh`, then use another terminal:
原生觀察端執行上述啟動腳本，再於另一終端操作：
原生观察端执行上述启动脚本，再在另一终端操作：

First launch: click Continue on the accessibility welcome screen before waiting.
首次啟動先於無障礙歡迎畫面按 Continue，再等待登入。
首次启动先在无障碍欢迎画面按 Continue，再等待登录。

```bash
./run-python tools/wait-observer.py
./run-python -m lab.observer --camera top --output evidence/render/manual
./run-python client-observer/test-native-input.py
./run-python tools/stop-observer.py
```

Finish the native observer before rebuilding. R acquires the human Actor; U
releases it. WASD, Space, Right, J, F and K control move, jump, aim, melee,
shoot and summon. Frozen inputs execute at the next legal Step.
重新建置前先停止原生觀察端。凍結輸入於合法 Step 執行。
重新构建前先停止原生观察端。冻结输入在合法 Step 执行。

Locked rebuild on this Ubuntu installation / 鎖定重建 / 锁定重建:

```bash
./run-python tools/fresh-prepare.py fresh-build/locked
```

This creates a clean Git worktree and venv, verifies cached inputs, builds
offline with uv.lock and strict Gradle verification, then compares the JAR.
建立全新 Git 目錄與 venv，驗證快取、離線鎖定建置並比較 JAR。
创建全新 Git 目录与 venv，验证缓存、离线锁定构建并比较 JAR。

Stop A, B and API after tests with `./labctl stop a`, `./labctl stop b`,
`./labctl stop api`. See the final report for measured results and limitations.
測試後停止三個服務；實測結果與限制詳見結案報告。
测试后停止三个服务；实测结果与限制详见结案报告。
