# Gameplay prototype / 玩法原型 / 玩法原型

EN: Real Fabric tests cover potion inventory, one-shot summon transactions, four-species resurrection, soul transfer conservation, tick refills and repeating night lengths. Revival restores no equipment. `config/content-config/gameplay.yaml` supplies defaults; Reset accepts validated `config` overrides and an `actors` baseline. These results do not establish complete vanilla player parity, persistence, economy or full Reset.

繁體：Fabric 實測涵蓋藥水庫存、召喚重送、四物種復活、靈魂石轉帳守恆、tick 補給與重複夜晚長度。復活不恢復裝備。設定檔提供初值；Reset 接受經驗證的設定與角色基準。完整玩家能力、持久化、經濟及完整重置尚未通過驗收。

简体：Fabric 实测覆盖药水库存、召唤重送、四物种复活、灵魂石转账守恒、tick 补给与重复夜晚长度。复活不恢复装备。配置提供初值；Reset 接受验证后的配置与角色基准。完整玩家能力、持久化、经济及完整重置尚未通过验收。

```bash
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_potions.py
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_revive.py
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_souls.py
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_time.py
```

EN: Evidence is in root `fan-out/live-*.json`; server domain events are in each instance's `domain-events.jsonl`. Actor movement uses vanilla mob speed scaling. Four-start scripted routes passed 20/20 after that correction; earlier DQN smoke evidence predates it.

繁體：證據位於根目錄 `fan-out/live-*.json`；伺服器事件位於各實例的 `domain-events.jsonl`。怪物速度已按原版縮放修正，四起點程式路線通過 20/20；較早的 DQN 更新證據使用修正前版本。

简体：证据位于根目录 `fan-out/live-*.json`；服务器事件位于各实例的 `domain-events.jsonl`。怪物速度已按原版缩放修正，四起点程序路线通过 20/20；较早的 DQN 更新证据使用修正前版本。
