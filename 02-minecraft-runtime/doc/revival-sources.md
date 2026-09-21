# Shared revival / 共用復活 / 共用复活

EN: Native keyboard, Gym, MCP, direct API, loaded-policy deployment and built-in
witch AI all passed the same successful REVIVE fixture. Health26, life1→2,
logical identity, new entity identity, one potion spent and one throw/hit/revival
match across all six sources. Built-in AI selects its own timing and trajectory.

繁體：原生鍵鼠、Gym、MCP、直接API、載入策略部署及女巫內建AI均通過
相同復活案例。生命26、次數1→2、邏輯身份、新實體身份、一瓶消耗及
各一次投擲／命中／復活相等。內建AI自行選擇時點與軌跡。

简体：原生键鼠、Gym、MCP、直接API、加载策略部署及女巫内建AI均通过
相同复活案例。生命26、次数1→2、逻辑身份、新实体身份、一瓶消耗及
投掷／命中／复活次数相等。内建AI自行选择时点与轨迹。

| External case / 外部案例 / 外部案例 | Result / 結果 / 结果 |
|---|---|
| Occupied / 受阻 | BLOCKED_POSITION; life1; health0; no revival |
| Clear / 空位 | OK; life2; health26; revival tick4 |
| Five sources / 五來源 / 五来源 | throw tick1; hit tick4; observation tick21 |
| Impact difference / 命中差異 / 命中差异 | 0 blocks |

EN: Five external adapters replay the actual native ActionFrame. Built-in AI
calls the same gameplay service, with its own decision timing. The deployment
fixture exports/loads a constant-action DQN to test that adapter; this is not
learned skill evidence. Castle learning has a separate policy evaluation.

繁體：五個外部適配器重放原生實際ActionFrame；內建AI使用共用玩法服務。
部署夾具匯出再載入固定動作DQN，僅驗證適配器；城堡學習另有策略評估。

简体：五个外部适配器重放原生实际ActionFrame；内建AI使用共用玩法服务。
部署夹具导出再加载固定动作DQN，仅验证适配器；城堡学习另有策略评估。

EN / 繁 / 简: With full world B and visible UAT / 使用完整世界B及可見UAT /
使用完整世界B及可见UAT:

```sh
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/run_source_parity.py
```

EN / 繁 / 简: Evidence / 證據 / 证据:
`fan-out/six-source-run/run.json`, `fan-out/six-source-revive-result.json`,
`fan-out/revive-source-parity-result.json` and per-source traces.
Inspected screenshots / 已檢視截圖 / 已检查截图:
`fan-out/mc140-native-revive-True.png` and `-False.png`.
Camera / 鏡頭 / 镜头: x−2,y71,z−15.5,pitch62,FOV52,1920×1080.
