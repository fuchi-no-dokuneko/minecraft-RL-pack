# Tick replay / Tick重播 / Tick重放

EN: An isolated native probe runs one PLAY and two SPRINT episodes, 1000 ticks each, using the same seed and fixture. Fixed inputs enter the shared action validator at the server boundary. RPC and rendering have separate tests.

繁體：獨立原生探針使用相同種子及夾具，執行一輪PLAY、兩輪SPRINT，每輪1000tick。固定動作在伺服器邊界交給共用驗證器；本案例測模擬時間，RPC及鏡頭另測。

简体：原生探针以同一种子夹具运行一轮PLAY、两轮SPRINT，各1000tick；固定动作进入共用验证器，RPC与镜头另测。

EN: The fixture includes six species, water-carried souls, human birth, three witch potions, vertical TNT, dead skeleton/zombie revival, day/night and refill. Witch health is explicitly 200 to keep the scheduled caster alive during combat. `system-fixture.json`, `SystemFixture.java` and `SystemInputs.java` define all settings and inputs in the probe source set.

繁體：夾具含六物種、水流靈魂石、人物出生、三種藥水、垂直TNT、骷髏殭屍復活、日夜及補給。女巫生命明示200以完成戰鬥中的排定動作；設定動作見探針檔案。

简体：夹具含六物种、水流灵魂石、出生、三种药水、TNT、复活、日夜及补给；女巫生命明示200，设置与动作见探针源文件。

EN: Each tick records actors, items, motion, goals, paths, events, souls and day/night. Logical actor IDs, life indices, event sequence and gameplay fields are compared. Runtime entity/episode/session/death IDs are excluded; position/velocity tolerance is 0.000001 block. Birth, range, phase and refill ticks are checked. Rejected scripted actions fail the test.

繁體：逐tick保存角色、物品、位置速度、事件、靈魂石與日夜。比較邏輯身份、生命次數、事件次序及玩法欄位；排除運行期識別，位置速度容差百萬分之一格。出生射程日夜補給核對已知tick，腳本動作遭拒即FAIL。

简体：逐tick比较逻辑身份、状态、物品、位置速度与事件；排除运行期标识，位置速度容差百万分之一格。核对已知事件tick，动作遭拒即FAIL。

```bash
02-minecraft-runtime/build.sh remapProbeJar
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_system_replay.py
```

EN: A remains running; B stops while one probe uses port25566, then restarts. Evidence is in `fan-out/system-replay/`; differences include cycle, tick, field and both values. These selected-state comparisons do not certify complete Reset or all player mechanics.

繁體：A保持運行，B暫停供探針使用25566後重啟；證據在fan-out/system-replay，差異列輪次tick欄位及雙方值；完整Reset及全部玩家機制未由此驗收。

简体：A运行、B暂停售服让探针使用25566后重启；证据包含差异位置及双值，不代表完整Reset或所有玩家机制。
