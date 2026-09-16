# Live actor input / 即時角色輸入 / 即时角色输入

EN: `AcquireEnvironment(mode=MANUAL)` preserves PLAY or FROZEN. `Act` accepts `frame` (the shared ActionFrame) and `duration_ticks`. It requires the environment and actor leases. PLAY submits at the next simulation boundary; the reply includes `applied_tick` and `input_end_tick`. Expiry clears that actor's inputs. FROZEN returns `STEP_REQUIRED`; submit the same frame with Step. A second pending live submission returns BUSY. No console command endpoint is added.

繁體：MANUAL 環境接管保留 PLAY／FROZEN。Act 接收共用 frame 與 duration_ticks，檢查世界和角色租約，回覆生效及輸入結束 tick。到期清除該角色輸入；凍結時回覆 STEP_REQUIRED，需透過 Step 提交。尚待提交的即時輸入回覆 BUSY。

简体：MANUAL 环境接管保留 PLAY／FROZEN。Act 接收共用 frame 与 duration_ticks，检查世界和角色租约，返回生效及输入结束 tick。到期清除该角色输入；冻结时返回 STEP_REQUIRED，需通过 Step 提交。尚待提交的即时输入返回 BUSY。

EN: Native test passed: independent human/witch movement, four-tick expiry, three events at their applied ticks, revoked lease rejection, FROZEN rejection without mutation, then Step(10). Keyboard/mouse evidence: `06-camera-runtime/doc/controls.md`. Eight concurrent transaction/handoff cases passed in `fan-out/act-switch-results.json`.

繁體：原生測試通過：人類及女巫獨立移動、四 tick 到期、三筆事件時點、舊租約拒絕、凍結無變更及 Step(10)。鍵鼠操作另列證據。

简体：原生测试通过：人类及女巫独立移动、四 tick 到期、三笔事件时点、旧租约拒绝、冻结无变更及 Step(10)。键鼠操作另列证据。

```
PYTHONPATH=03-control-platform/src/test 03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_play_actions.py
```

EN: Evidence: `fan-out/play-actions.json`, `play-actions-native.log`. A captured 22-byte unfinished build artifact reproduced a missing-mod startup; the launcher now checks staged JAR contents and integrity before atomic installation. It does not inspect versions.

繁體：啟動競態的 22 位元組未完成 JAR 已保存，啟動器在原子安裝前檢查必要內容及完整性，不檢查版本。

简体：启动竞态的 22 字节未完成 JAR 已保存，启动器在原子安装前检查必要内容及完整性，不检查版本。
