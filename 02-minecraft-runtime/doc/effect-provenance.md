# Effect sources / 效果來源 / 效果来源

EN: Status-effect damage carries the original actor/life, attack tick and weapon components. Splash potions and tipped arrows copy their launch record into each applied effect. Lingering clouds inherit the potion record. Events add `effect_id` and `effect_amplifier`; native timing and health calculations stay unchanged.

繁體：持續效果保留來源角色生命次數、出手tick及武器資料。噴濺藥水與藥水箭把發射紀錄交給效果，滯留雲繼承藥水紀錄；帳本附effect_id及effect_amplifier，生命與效果時間沿用原生結算。

简体：持续效果保留来源角色生命次数、出手tick及武器资料。喷溅药水、药水箭与滞留云传递发射记录，账本附效果ID及强度；生命与时间沿用原生结算。

EN: A stronger effect takes over provenance. A same-strength extension uses the extending application. A rejected shorter/weaker application cannot steal the active source. Native hidden effects retain their own source and recover it when the stronger effect expires. The active and hidden chain is stored alongside native effect NBT, including actor checkpoints.

繁體：較強效果取得來源；同強度延長使用新的施加來源，未生效的較短或較弱效果不覆蓋現有來源。被遮蓋效果保留自身來源，到期恢復時接續；來源鏈連同原生效果NBT保存。

简体：较强效果及同强度延长更新来源；未生效效果不覆盖当前来源。隐藏效果保留来源并在恢复时接续，来源链随原生NBT保存。

EN: Evidence is read only while that effect applies its native tick update to the same victim; unrelated environmental damage is not attributed to an active poison. Missing provenance remains PENDING. Fire provenance and complete native effect/player matrices remain pending.

繁體：只在該效果對同一受害者執行原生更新時讀取來源，避免將其他環境傷害錯歸中毒。缺發射紀錄、燃燒来源及完整效果／玩家矩陣仍待完成。

简体：仅在该效果更新同一受害者时读取来源，避免误归其他环境伤害。缺发射记录、燃烧来源及完整效果／玩家矩阵待完成。

```bash
02-minecraft-runtime/build.sh build
02-minecraft-runtime/start.sh b --stop
02-minecraft-runtime/start.sh b --port 25566 --composition control
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_effect_sources.py
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_effect_reload.py
```

EN: Tests use native inventory, throwing and bow actions. They reset B; the reload case also restarts B. Evidence uses `fan-out/effect-*`.

繁體：測試透過原生背包、投擲及弓箭重置B；重載案例另重啟B，證據位於fan-out/effect-*。

简体：测试使用原生背包、投掷与弓箭，重置并在重载案例重启B，证据位于fan-out/effect-*。
