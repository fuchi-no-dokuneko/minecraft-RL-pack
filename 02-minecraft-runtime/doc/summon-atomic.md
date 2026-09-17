# Summoning / 召喚 / 召唤

EN: Requirement24.1–24.3 passes seven native Minecraft scenarios. With z=3,
open ground or exactly three legal cells produces three enabled R monsters
at the potion impact tick. Two cells, no cells, or no enabled candidate
produce zero monsters; the successful throw still costs one potion.

繁體：第24.1–24.3項通過七組原生Minecraft案例。z=3時，空地或恰好三格
合法位置在藥水命中tick生成三個啟用R怪物；只有兩格、沒有位置或沒有
啟用候選時，生成數為零。投擲已成功，仍消耗一瓶藥水。

简体：第24.1–24.3项通过七组原生Minecraft案例。z=3时，空地或恰好三格
合法位置在药水命中tick生成三个启用R怪物；只有两格、没有位置或没有
启用候选时，生成数为零。投掷已成功，仍消耗一瓶药水。

EN: Space shortages use actual stone blocks around the impact area. The
three-cell fixture creates monsters at (1.5,64,-12.5), (2.5,64,-12.5) and
(3.5,64,-12.5). No partial spawn occurs in the two-cell case. Empty candidates
return NO_CANDIDATE; insufficient cells return NO_SPAWN_SPACE.

繁體：空間不足以命中區域的真實石塊構成；三格案例生成位置為
(1.5,64,-12.5)、(2.5,64,-12.5)、(3.5,64,-12.5)。兩格案例沒有部分生成；
空候選回傳NO_CANDIDATE，位置不足回傳NO_SPAWN_SPACE。

简体：空间不足以命中区域的真实石块构成；三格案例生成位置为
(1.5,64,-12.5)、(2.5,64,-12.5)、(3.5,64,-12.5)。两格案例没有部分生成；
空候选返回NO_CANDIDATE，位置不足返回NO_SPAWN_SPACE。

EN: Every case retries the same Step request three times and gets the same
result, one throw and one impact. Seed11 replays species, positions and
impact ticks exactly. A zombie-only configuration produces three zombies.
Native entity queries verify the created actor identities; soul balance7
remains unchanged. These are API/game integration cases, without a GUI claim.

繁體：各案例同一Step重送三次，回覆相等且只投擲、命中一次；seed11重播
物種、位置與tick相等。僅啟用殭屍時生成三隻殭屍；原生查詢核對身份，
靈魂石餘額7保持不變。本次為接口與遊戲整合案例，沒有GUI驗收宣稱。

简体：各案例同一Step重发三次，回复相等且只投掷、命中一次；seed11重放
物种、位置与tick相等。仅启用僵尸时生成三只僵尸；原生查询核对身份，
灵魂石余额7保持不变。本次为接口与游戏集成案例，没有GUI验收宣称。

```bash
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_summon_atomic.py
```

EN: Evidence: `fan-out/summon-atomic-result.json` and `summon-atomic-trace.json`.
繁體：上述結果及完整請求軌跡保存證據。
简体：上述结果及完整请求轨迹保存证据。
