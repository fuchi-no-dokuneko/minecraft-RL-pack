# Observer isolation / 觀察端隔離 / 观察端隔离

EN: Camera startup reads `server_address` and `control_url` from `config/config.yaml`. `MC_SERVER_ADDRESS` overrides the game address for one launch. Each UAT/train context keeps its own process and frame directory. The train worker hides its window after joining; the UAT display remains visible.

繁體：啟動從config/config.yaml讀取遊戲及平台地址；MC_SERVER_ADDRESS只覆寫該次啟動的遊戲地址。UAT與train各自保存程序及影格；訓練視窗登入後隱藏，UAT畫面維持。

简体：启动从config/config.yaml读取游戏及平台地址；MC_SERVER_ADDRESS覆盖单次游戏地址。UAT与train拥有独立程序与影格目录，训练窗口登入后隐藏，UAT画面保留。

```bash
MC_SERVER_ADDRESS=127.0.0.1:25566 06-camera-runtime/start.sh --context train
06-camera-runtime/start.sh --context train --stop
```

EN: The native test requires B running with full composition and train stopped. It executes the same seeded 600-tick scene before connection, during native rendering and after disconnection. It compares 61 selected-state snapshots and all domain events per run. Actors, day/night, refill, revival, summons, natural spawning, damage and occupancy are covered. Runtime identifiers are retained in raw requests and normalized for comparison; position/velocity tolerance is 0.000001 block.

繁體：測試要求B使用完整組合且train已停止；同種子場景在連線前、渲染中及斷線後各運行600tick，比較61個選定快照及全部領域事件。涵蓋角色、日夜、補給、復活、召喚、自然生成、傷害及佔領；原始請求保留識別，位置速度容差百萬分之一格。

简体：B需运行完整组合且train停止；连接前、渲染中及断开后分别运行600tick，比较61个选定快照与全部事件。覆盖角色、日夜、补给、复活、召唤、生成、伤害及占领；原始请求保留标识，位置速度容差百万分之一格。

```bash
PYTHONPATH=03-control-platform/src/test:06-camera-runtime/src/test \
06-camera-runtime/.local-tool-app/venv/bin/python 06-camera-runtime/src/test/live_observer_parity.py
```

EN: Evidence uses `fan-out/observer-*`. The test stops its train worker and leaves B frozen. Full sleep, dimension and despawn matrices remain separate requirements; the completed case is recorded in [observer-results.md](observer-results.md).

繁體：證據在fan-out/observer-*；測試停止訓練觀察端並凍結B。完整睡眠、維度及消失矩陣另驗；完成案例見observer-results.md。

简体：证据在fan-out/observer-*；结束后停止训练观察端并冻结B。完整睡眠、维度与消失矩阵另验，完成案例见observer-results.md。
