# Replay result / 重播結果 / 重放结果

EN: MC164 passes three native1000-tick runs: PLAY, one1000-tick SPRINT batch and four250-tick SPRINT batches. All1001 selected-state records per run match, including paths, AI inputs, follow range, items, motion and domain events. Position/velocity tolerance is0.000001 block.

繁體：MC164三輪原生1000tick通過：PLAY、單段1000tick及四段250tick SPRINT。每輪1001筆狀態相等，包括尋路、AI輸入、索敵距離、物品、運動與事件；位置速度容差百萬分之一格。

简体：MC164三轮原生1000tick通过：PLAY、单段1000tick及四段250tick SPRINT。每轮1001笔状态相等，包括寻路、AI输入、索敌距离、物品、运动与事件；位置速度容差百万分之一格。

EN: Each run has167 damage events, seven deaths, seven revivals, three potion throws/hits, eight refills, one birth and one100-block TNT flight. Expected phase/refill/revival/birth ticks and human update quotas pass. PLAY took49.942s; SPRINT took19.414s and20.337s. These short diagnostics are not capacity acceptance.

繁體：每輪167筆傷害、七次死亡、七次復活、三次投藥命中、八次補給、一次出生及100格TNT飛行。指定事件tick及人類更新配額通過。耗時49.942、19.414、20.337秒；不作容量驗收。

简体：每轮167笔伤害、七次死亡、七次复活、三次投药命中、八次补给、一次出生与100格TNT飞行。指定事件tick与人类更新配额通过；耗时49.942、19.414、20.337秒，不作容量验收。

EN: Reproduce via [system-replay.md](system-replay.md). Evidence: fan-out/system-replay contains result, launch, console, three traces and matching search diagnostics; mc164-system-replay.log exits0. Earlier failures remain in system-replay-world-random and system-replay-step-input-clearing. Fixes isolate native spawn RNG and preserve built-in input at Step boundaries. The MC164 recheck follows the native player input fix; C4 now passes100runtime/100rebuild cycles; see reset-c4.md.

繁體：重現見連結；fan-out/system-replay含結果、啟動、日誌、三輪軌跡及搜尋對照，執行日誌退出碼零。原失敗保留於上述兩目錄。修正隔離生成亂數並保留內建AI跨Step輸入；此次為玩家輸入修正後重驗；C4已通過百次運行期及百次重建，見reset-c4.md。

简体：重现见链接；证据含结果、启动、日志、三轮轨迹与搜索对照，运行日志退出码零。旧失败保留于两个目录。修正隔离生成随机数并保留内建AI跨Step输入；此次为玩家输入修正后重验；C4已通过百次运行期及百次重建，见reset-c4.md。
