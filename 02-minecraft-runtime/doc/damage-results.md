# Native damage results / 原生傷害結果 / 原生伤害结果

EN: PASS for six native ledger cases and the existing potion regression. Requirement 34 remains partial; newer status-effect results are in [effect-results.md](effect-results.md).

繁體：六個原生帳本案例與既有藥水回歸通過。第34項仍為部分覆蓋；新增持續效果結果見effect-results.md。

简体：六个原生账本案例与药水回归通过；第34项仍为部分覆盖，新增持续效果结果见effect-results.md。

| Case / 案例 | Actual / 實際 / 实际 |
|---|---|
| Melee / 近戰 / 近战 | attack 10; health 5 → 0; damage 5; death true |
| Arrow / 箭矢 | damage 8; bow snapshot retained after selecting sword |
| Splash / 噴濺 / 喷溅 | harming potion; source and self damage; total 18 |
| TNT | shooter + ally total 31.481221199035645; cannon retained |
| Region pages / 區域分頁 / 区域分页 | immutable old snapshot; disjoint totals; Reset zero |
| Revival / 復活 / 复活 | same actor; life 1 and 2; two damage-5 deaths |
| MCP + GUI | 24 native lava events; total 94.464111328125; same snapshot pages |

EN: Health values are widened from native float to double before subtraction and JSON output. Event loss equals before-minus-after and totals equal event sums under strict checks. Game damage calculations are unchanged. First failures remain under `fan-out/damage-ledger-before-*-fix` and earlier batch folders.

繁體：原生float生命值先轉double再相減及輸出；扣血差值與事件總和使用嚴格相等檢查，遊戲傷害結算未改。初次失敗保留於上述目錄。

简体：原生float生命值先转double再相减和输出；严格核对差值及总和，不改游戏结算，保留初次失败。

Evidence / 證據 / 证据:

- `fan-out/damage-ledger-final-20260917/result.json`
- `fan-out/damage-melee-native.json`, `damage-arrow-native.json`, `damage-potion-native.json`
- `fan-out/damage-tnt-native.json`, `damage-pages-native.json`, `damage-lives-native.json`
- `fan-out/mcp-damage-tool.json`, `damage-monitor-uat.json`, `damage-monitor-uat.png`
- `fan-out/damage-platform-tests.log`: 29 passed.

EN: Reproduce with `run_gameplay_batch.py --case damage-melee --case damage-arrow --case damage-potion --case damage-tnt --case damage-pages --case damage-lives --case potions --output fan-out/<new-run>` using platform Python. The native world B is reset by each case. `damage_gui_fixture.py` supplies the MCP and browser fixture.

繁體：用平台Python執行上述批次；每案例重置世界B。GUI夾具供MCP與瀏覽器查詢。

简体：用平台Python执行批次，每案例重置世界B；GUI夹具供MCP与浏览器查询。
