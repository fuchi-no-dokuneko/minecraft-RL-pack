# Shared revival / 共用復活 / 共用复活

EN: Requirement02.2 passes for native keyboard, generated MCP potion tool and
ActorEnv. The common occupied-position rule in Locations/LifeService is used by
all three. The clear and occupied fixtures produce identical codes, event ticks,
life indices, health and impact positions. No game or controller is mocked.

繁體：02.2以原生鍵鼠、產生的MCP藥水工具及ActorEnv通過。三者共用
Locations及LifeService的位置規則；空位與受阻案例的結果碼、事件tick、
生命次數、生命值及命中位置相等，未模擬遊戲或控制端。

简体：02.2以原生键鼠、生成的MCP药水工具及ActorEnv通过。三者共用
Locations及LifeService的位置规则；空位与受阻案例的结果码、事件tick、
生命次数、生命值及命中位置相等，未模拟游戏或控制端。

| Case / 案例 | Result / 結果 / 结果 |
|---|---|
| Occupied / 受阻 | BLOCKED_POSITION; life1; health0; no revival |
| Clear / 空位 | OK; life2; health26; revival tick4 |
| Both / 兩者 / 两者 | throw tick1; hit tick4; observation tick21 |
| Position difference / 位置差 | Native/Gym/MCP: 0 blocks |

EN: Start world B with the full composition and visible UAT client. Run in order
from repository root; Gym/MCP replay the actual native ActionFrame vector.
This preserves Minecraft's sine-table aiming instead of approximating it.

```sh
PYTHONPATH=03-control-platform/src/test 06-camera-runtime/.local-tool-app/venv/bin/python 06-camera-runtime/src/test/live_native_revive_parity.py
04-rl-toolkit/.local-tool-app/venv/bin/python 04-rl-toolkit/src/test/live_revive_parity.py
05-mcp-gateway/.local-tool-app/venv/bin/python 05-mcp-gateway/src/test/live_revive_parity.py
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/compare_revive_parity.py
```

繁體：使用完整組合世界B與可見UAT客戶端，依序執行；重放原生實際向量。
简体：使用完整组合世界B与可见UAT客户端，依序执行；重放原生实际向量。

EN: Evidence: `fan-out/revive-source-parity-result.json` and the three
`*-revive-parity-result.json` files. Inspected native screenshots are
`fan-out/mc131-native-revive-parity-True.png` and `-False.png`.
The fixed camera is inside the border at z=-15.5, above the actors at y71;
pitch62/FOV52 keeps its view forward of the nearby border. Earlier obstructed
captures remain in `fan-out/mc131-initial-views/`.

繁體：鏡頭位於邊界內及角色上方，視錐朝向場內；已檢視清楚畫面。
简体：镜头位于边界内及角色上方，视锥朝向场内；已检查清楚画面。
