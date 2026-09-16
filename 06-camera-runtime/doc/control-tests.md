# GUI checks / GUI 驗收 / GUI 验收

EN: Two native worlds and the UAT renderer must be READY. Run each fixture, then its GUI driver from the repository root. The drivers activate only the Minecraft XWayland window using the desktop window manager and send keyboard/mouse input. They read actual platform snapshots and events; no game mock is used. Preserve the right-hand monitor.

繁體：兩個原生世界及 UAT 客戶端就緒後，依序執行夾具與 GUI 驅動。測試透過桌面管理器啟用 Minecraft 視窗，送出鍵鼠事件並查閱真實狀態；保留右方螢幕。

简体：两个原生世界及 UAT 客户端就绪后，依次运行夹具与 GUI 驱动。测试通过桌面管理器启用 Minecraft 窗口，发送键鼠事件并读取真实状态；保留右侧屏幕。

```bash
PYTHONPATH=03-control-platform/src/test 03-control-platform/.local-tool-app/venv/bin/python 06-camera-runtime/src/test/native_input_fixture.py
PYTHONPATH=06-camera-runtime/src/test 06-camera-runtime/.local-tool-app/venv/bin/python 06-camera-runtime/src/test/live_native_keys.py
```

EN: Release via F6 before the human fixture, using the same interpreter commands with `native_human_fixture.py` and `live_native_human.py`. Human checks include native melee, jump, cannon use, GUI release and a program takeover rejecting the old lease.

繁體：先以 F6 釋放，再以相同指令執行人類夾具及驅動。驗證近戰、跳躍、TNT、GUI 釋放與程式接管；舊租約拒絕。

简体：先以 F6 释放，再用相同命令运行人类夹具及驱动。验证近战、跳跃、TNT、GUI 释放与程序接管；旧租约拒绝。

EN: Local evidence is `fan-out/native-keyboard-{states,events}.json`, `native-human-{states,events,handoff}.json` and the corresponding logs. `live_act_switch.py` tests eight concurrent transaction/handoff cases on B. No old transaction executed after takeover. This does not complete every control or player capability acceptance case.

繁體：證據保存在 fan-out 的鍵鼠狀態、事件、交接 JSON 及日誌。B 世界八組並行交易交接通過，舊交易未於交接後執行；其他控制及玩家能力驗收仍未齊。

简体：证据保存在 fan-out 的键鼠状态、事件、交接 JSON 及日志。B 世界八组并行交易交接通过，旧交易未于交接后执行；其他控制及玩家能力验收仍未齐。
