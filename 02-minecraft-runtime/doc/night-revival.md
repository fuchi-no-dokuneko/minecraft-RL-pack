# Night revival / 夜間復活 / 夜间复活

EN: Requirement25.1–25.3 passes native skeleton/zombie cases. Six scenarios
also exercise the shared potion and schedule service. Every revived species
has one living game entity, full health, life_index2 and empty equipment.
Potion drops remain on the ground when pickup is disabled.

繁體：第25.1–25.3項通過原生骷髏與殭屍案例；六組場景同時驗證藥水與排程
共用服務。各復活物種只有一個存活實體、滿血、life_index2且無裝備；停用
拾取時，死亡產生的靈魂石保留於地面。

简体：第25.1–25.3项通过原生骷髅与僵尸案例；六组场景同时验证药水与调度
共用服务。各复活物种只有一个存活实体、满血、life_index2且无装备；停用
拾取时，死亡产生的灵魂石保留于地面。

| Case / 案例 / 案例 | Native result / 原生結果 / 原生结果 |
|---|---|
| Night CD / 夜間CD / 夜间CD | DEAD at39; revived40 |
| Wait for night / 等候入夜 / 等候入夜 | WAIT_NIGHT at20; revived60 |
| Potion before CD / 藥水先復活 / 药水先复活 | potion hit34; no extra revive40 |
| Same tick / 同tick / 同tick | schedule and potion40; one revive per death |
| Blocked position / 位置受阻 / 位置受阻 | rejected40; blocker moves; revived51 |
| Species switch / 物種開關 / 物种开关 | disabled40; enabled46; revived47 |

EN: The blocked case uses a real Human R occupying the death position, then
native movement clears it. The disabled case preserves its DEAD record until
re-enabled. In the same-tick race, the scheduled transition precedes potion
collision; the potion finds no unconsumed target. No duplicate life is created.

繁體：受阻案例由真正的人類R佔據死亡位置，再透過原生移動讓開。停用案例
保留DEAD紀錄至重新啟用。同tick競合時，排程先完成轉移，藥水碰撞時沒有
未消耗目標；沒有重複生命副本。

简体：受阻案例由真正的人类R占据死亡位置，再通过原生移动让开。停用案例
保留DEAD记录至重新启用。同tick竞争时，调度先完成转移，药水碰撞时没有
未消耗目标；没有重复生命副本。

```bash
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_revival_clock.py
```

EN: Evidence: `fan-out/revival-clock-result.json` and `revival-clock-trace.json`.
Other species' potion revival and MCP flow are separate acceptance cases.
繁體：上述結果與軌跡保存證據；其他物種的藥水復活及MCP流程另行驗證。
简体：上述结果与轨迹保存证据；其他物种的药水复活及MCP流程另外验证。
