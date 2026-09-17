# Potion supply / 藥水補給 / 药水补给

EN: Requirement 21.1–21.3 passes the native cases below. Actual PLAY ran
through three game minutes. Its refill event ticks and inventory values equal
SPRINT. Frozen observation does not advance the clock or change the Actor.

繁體：第21.1–21.3項通過以下原生案例。實際PLAY運行三個遊戲分鐘，補給事件
tick及庫存與SPRINT相等；凍結觀察不推進時鐘或改變角色。

简体：第21.1–21.3项通过以下原生案例。实际PLAY运行三个游戏分钟，补给事件
tick及库存与SPRINT相等；冻结观察不推进时钟或改变角色。

| Case / 案例 / 案例 | Actual / 實際 / 实际 |
|---|---|
| Initial 0; period 1200; cap 2 / 初值0；週期1200；上限2 / 初值0；周期1200；上限2 | tick1199: 0; 1200: 1; 2400: 2; 3600: 2 |
| PLAY and SPRINT / 定速與加速 / 定速与加速 | refill ticks 1200, 2400, 3600 |
| Death; period 20 / 死亡；週期20 / 死亡；周期20 | death26; revive104; next refill124 |
| COMMAND, REVIVE, SUMMON | 3 requests each; 1 projectile; 1 bottle consumed |
| Empty inventory / 空庫存 / 空库存 | INSUFFICIENT_RESOURCE; tick and Actor unchanged |

EN: Death preserves potion inventory and blocks refills; revival retains it
and sets the next refill to revival tick plus one period. The tested victim
refilled only at ticks 20 and 124. The seven-soul balance stayed seven across
supply, casting, death and revival. Each repeated cast returns its original
result, with one matching projectile UUID and one throw event.

繁體：死亡保留藥水並停止發放，復活保留庫存及重設下一補給為復活tick加一
週期；目標僅於20及124補給。七粒靈魂石經補給投擲死亡復活仍為七粒。
各投擲重送回傳原結果，只有一個對應投射物及事件。

简体：死亡保留药水并停止发放，复活保留库存及重设下一补给为复活tick加一
周期；目标仅于20及124补给。七粒灵魂石经补给投掷死亡复活仍为七粒。
各投掷重发返回原结果，只有一个对应投射物及事件。

```bash
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_refill_boundaries.py
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_potion_retry.py
```

EN: Evidence: `fan-out/refill-boundaries-result.json`, `potion-retry-result.json`
and their traces. This does not complete command pathing or all revival races.
繁體：證據為上述結果及請求軌跡；指揮尋路及全部復活競合仍另行驗證。
简体：证据为上述结果及请求轨迹；指挥寻路及全部复活竞争仍另行验证。
