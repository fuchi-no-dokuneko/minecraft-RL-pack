# Reload evidence / 重載證據 / 重载证据

EN: The native world-B clean-restart case passed at tick 1199. Actor UUIDs, entity UUIDs, life indices, health, enchanted inventory, equipment attributes, animation, patrols, soul balances, deaths, ledgers, occupancy and settings matched. Two advancements retained progress. Tick 1200 refilled potions and revived the zombie; tick 1210 expired the region effect. Old actor leases were rejected. Reset restored stock, materials and opening player state. World A stayed at tick 0 with its actors and GUI intact.

繁體：世界B在 tick1199 的正常重啟案例通過。角色與實體身份、生命次數、生命值、附魔背包、裝備加成、動畫、巡邏、靈魂石、死亡、帳本、佔領及設定相等；兩項成就保留。tick1200 補給與復活、1210 區域效果到期符合預期。舊租約被拒，Reset 恢復庫存、材料及人物基準。世界A保持 tick0 與原生畫面。

简体：世界B在 tick1199 的正常重启案例通过。身份、生命、附魔背包、装备加成、动画、巡逻、灵魂石、死亡、账本、占领及设置相等；两项成就保留。tick1200 补给与复活、1210 效果到期正确。旧租约被拒，Reset 恢复基准；世界A保持 tick0 与原生画面。

EN: The first wider comparison found attack damage 6→1 and lost limb state. The fix restores native equipment modifiers before READY and saves animation. Raw failure evidence is retained. Java gameplay RNG tests match Java Random and continue from saved stream state; vanilla AI RNG is outside that claim.

繁體：首次擴大比較發現攻擊值6變1、肢體狀態遺失；修正於READY前同步裝備並恢复動畫，原失敗紀錄保留。玩法亂數與Java原序列及保存後續接相等，此結果不包含原版AI亂數。

简体：首次扩大比较发现攻击值6变1、肢体状态丢失；修复后通过，保留原失败记录。玩法随机序列及续接通过，不包含原版AI随机状态。

EN / 繁 / 简: Evidence / 證據 / 证据 under `fan-out/`:

- `checkpoint-native-complete.log`, `checkpoint-before.json`, `checkpoint-after.json`, `checkpoint-after-timers.json`, `checkpoint-result.json`.
- `checkpoint-equipment-before-fix.json`, `checkpoint-random.log`, `checkpoint-world-a-isolation.json`.

EN: Broader persistence remains partial; see `checkpoint.md` for exclusions.
繁體：完整持久化仍屬部分完成，缺口見 `checkpoint.md`。
简体：完整持久化仍为部分完成，缺口见 `checkpoint.md`。
