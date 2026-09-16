# Native child cleanup / 原生子程序回收 / 原生子进程回收

EN: API provision now retains a daemon waiter for each owned JVM. Two native API-start/CLI-stop cycles returned zero, removed the PID and released port 25565; stops took 1.93 and 1.99 seconds. Before the fix, the stopped JVM remained a zombie under the platform process. Run `src/test/live_instance_reaping.py` from the repository with the platform ready and instance A stopped. Evidence: `fan-out/instance-reaping.json`, `fan-out/instance-zombie-before-fix.json`. This checks process cleanup; world persistence and complete restart recovery have separate acceptance cases.

繁體：API 建立實例後由等待執行緒回收其 JVM。兩次原生 API 啟動／CLI 停止皆退出零、PID 消失且釋放 25565 埠，停止耗時 1.93 與 1.99 秒。修正前停止的 JVM 成為平台子殭屍程序。平台就緒及 A 停止後，於專案根目錄執行上述測試。證據存於上述 fan-out 路徑；本案例只驗證程序回收，持久化及完整重啟復原另行驗收。

简体：API 建立实例后由等待线程回收其 JVM。两次原生 API 启动／CLI 停止均退出零、PID 消失且释放 25565 端口，停止耗时 1.93 与 1.99 秒。修正前停止的 JVM 成为平台子僵尸进程。平台就绪及 A 停止后，在项目根目录运行上述测试。证据保存在上述 fan-out 路径；本案例只验证进程回收，持久化及完整重启恢复另行验收。
