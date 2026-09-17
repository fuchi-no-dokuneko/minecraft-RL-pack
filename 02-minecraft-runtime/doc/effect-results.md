# Native effect results / 原生效果結果 / 原生效果结果

EN: Native poison/wither attribution passed six scenarios plus two existing direct-damage regressions. Weapons remained the launch-time item after equipment changes. At tick136, active and hidden poison NBT survived a clean server restart exactly; later damage returned to the original weaker-effect source.

繁體：中毒／凋零來源六個情境及兩個既有直接傷害回歸通過。換裝後保留出手武器；tick136的主動與隱藏中毒NBT經正常重啟完全相等，到期後弱效果扣血恢復原來源。

简体：中毒／凋零来源六个情境及两个直接伤害回归通过。换装后保留出手武器；tick136的主效果与隐藏效果NBT重启后相等，到期恢复弱效果来源。

| Case / 案例 | Measured result / 實測／实测 |
|---|---|
| Splash poison / 噴濺中毒／喷溅中毒 | 7 attributed damage events |
| Lingering poison / 滯留中毒／滞留中毒 | 8 attributed damage events |
| Tipped arrow / 藥水箭／药水箭 | 4 poison events; bow damage component 7 retained |
| Weaker overlap / 弱效果重疊／重叠 | Active and hidden source/attack ticks unchanged |
| Configured wither / 設定凋零／设置凋零 | 6 attributed damage events |
| Restart / 重啟／重启 | 21 stronger events; 2 restored weaker events; Reset clears effects/ledger |
| Existing regressions / 既有回歸／回归 | Instant splash total18; direct arrow total8 |

EN: Evidence: `fan-out/effect-sources-result.json`, `effect-priority-result.json`, `effect-reload-result.json`, `effect-reload-{before,after}.json` and `effect-followup.log`. Requests are in corresponding `*-trace.json` files. Run commands are in [effect-provenance.md](effect-provenance.md); also run `live_effect_priority.py` with platform Python.

繁體：證據及請求位於上述fan-out檔案；重現指令見來源文件，另以平台Python執行live_effect_priority.py。

简体：证据及请求位于上述fan-out文件；重现命令见来源文件，另运行live_effect_priority.py。

EN: The original missing-source failure remains in `effect-before-fix-*`. Initial fixture failures remain in `effect-first/` and `effect-reload-initial/`: Reset preserves actor leases, and poison stops damaging at one health. The corrected fixture releases leases and uses a normal healing potion before checking resumed damage. Fire attribution, full effect combinations and unloaded-cloud persistence remain pending.

繁體：保留原缺來源及兩次夾具失敗。Reset保留租約，中毒生命一時停止扣血；測試改為釋放租約及原生治療後核對。燃燒、完整組合及雲卸載持久化待完成。

简体：保留原缺来源与夹具失败；测试按原生租约与中毒规则修正。燃烧、完整组合与云卸载持久化待完成。
