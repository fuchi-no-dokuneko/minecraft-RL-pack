# Replay result / 重播結果 / 重放结果

EN: MC058 remains FAIL. Three 1000-tick episodes completed. PLAY versus the first SPRINT differs at tick99 in navigation nodes and tick277 in actor position. Clearing the path cache did not remove this drift. Whole-system equivalence failed.

繁體：MC058仍為FAIL。三輪原生1000tick完成；PLAY與首輪SPRINT於tick99尋路節點、tick277角色位置不同。清空尋路快取未消除差異，未通過全系統一致性。

简体：MC058仍为FAIL。三轮原生1000tick完成；PLAY与首轮SPRINT在tick99路径节点、tick277角色位置不同。清空缓存未消除差异，全系统一致性未通过。

EN: Reproduce with [system-replay.md](system-replay.md). `fan-out/system-replay/` contains launch, console, three tick traces, timings, `result.json`, `difference.json` and `diagnosis.json`. Expected: equal selected state and events, position tolerance 0.000001. Actual: differing path lengths, later positions and combat events. Earlier failures remain in `system-replay-before-*`.

繁體：依重播文件執行；證據目錄含啟動、日誌、三輪軌跡、耗時及差異。預期狀態事件相同、位置容差百萬分之一；實際路徑長度、後續位置及戰鬥事件不同。先前失敗保留。

简体：按重放文档运行；证据目录含启动、日志、三轮轨迹、耗时及差异。预期状态事件相同、位置容差百万分之一；实际路径长度、位置及战斗事件不同。保留旧失败。

EN: Independent native loot regression passed at ticks0/10/100 across three resets: five stacks, counts, components and motion match (`fan-out/native-loot-replay-result.json`). All three long runs passed scripted timing checks and kept navigation nodes inside the border. PLAY took 48.433s; SPRINT took 22.044s and 20.580s. These short diagnostic timings are not capacity acceptance.

繁體：獨立掉落回歸三輪在tick0/10/100通過，五堆物品、數量、元件及運動相等。長測三輪指定事件時間及尋路邊界檢查通過。耗時48.433、22.044、20.580秒；短測不作容量驗收。

简体：独立掉落回归三轮在tick0/10/100通过，五堆物品、数量、组件及运动相等。长测指定事件时间及路径边界检查通过。耗时48.433、22.044、20.580秒，不作为容量验收。

EN: Next experiment: record native path-search target candidates, costs and iteration order around tick99, then replay unchanged inputs. Owners: world Reset and actors navigation. Full C4, native RNG persistence and player parity remain open.

繁體：下一實驗記錄tick99附近原生尋路候選、成本及迭代順序，以相同輸入重播；責任為world重置及actors尋路。完整C4、亂數持久化及玩家對照待完成。

简体：下一实验记录tick99附近寻路候选、成本与迭代顺序，以相同输入重放；由world重置及actors寻路负责。完整C4、随机持久化及玩家对照待完成。
