# Replay / 重現 / 重现

EN: Run at repository root. Native tests reset their named test worlds;
restart/expiry/endpoint cases deliberately stop or pause owned test instances.
繁體：於專案根目錄執行。原生測試會重置測試世界；故障案例會停止或暫停測試程序。
简体：在项目根目录执行。原生测试会重置测试世界；故障案例会停止或暂停测试进程。

```sh
02-minecraft-runtime/build.sh build --offline
06-camera-runtime/build.sh build --offline
03-control-platform/test.sh -q
03-control-platform/start.sh
02-minecraft-runtime/start.sh a --port 25565
02-minecraft-runtime/start.sh b --port 25566
```

EN: Use `03-control-platform/.local-tool-app/venv/bin/python` for scripts in
`03-control-platform/src/test/`: `live_bug_transactions.py`,
`live_bug_scene.py`, `live_bug_template.py`, `live_bug_natural.py`,
`live_bug_play_monitor.py`, `live_bug_restart.py`, `live_bug_expiry.py`,
`live_bug_timeout.py`. Run them sequentially.

```sh
04-rl-toolkit/.local-tool-app/venv/bin/python \
  04-rl-toolkit/src/test/live_bug_reset_identity.py
PYTHONPATH=03-control-platform/src/main:01-contracts-sdk/.local-tool-app/generated \
  05-mcp-gateway/.local-tool-app/venv/bin/python \
  05-mcp-gateway/src/test/live_bug_endpoint.py
cd 07-webui
node_modules/.bin/esbuild src/test/map_scope.ts --bundle \
  --platform=node --outfile=.local-tool-app/map-test.cjs
node .local-tool-app/map-test.cjs
```

EN: Source tests and configuration are committed. Full state traces and media
remain local, excluded from Git. Read the result files linked in the report.
繁體：原始碼及測試設定納入Git；完整狀態軌跡與影片保留本機，不提交。
简体：源码及测试配置纳入Git；完整状态轨迹与视频保留本机，不提交。
