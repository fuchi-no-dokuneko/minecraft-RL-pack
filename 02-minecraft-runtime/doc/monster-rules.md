# Monster rules / 怪物規則 / 怪物规则

EN: `species_attributes` is an opening configuration keyed by the four R species. Values optionally override vanilla `max_health`, `attack_damage` and `armor` base attributes. The chosen vanilla species must support the attribute; invalid values are rejected before Reset changes the world. Empty configuration preserves defaults. Runtime changes return RESET_REQUIRED. EntityType remains the original species.

繁體：species_attributes為四種R物種的開局設定，可覆寫原版生命、攻擊與防禦基礎值；物種須原本具有該屬性，非法值於Reset修改世界前拒絕。空設定保持原版值，運行變更須Reset，EntityType保持原物種。

简体：species_attributes可覆盖四种R物种的开局基础属性，须为原物种支持的属性；非法值在Reset前拒绝。空设置保留原版，运行修改须Reset，EntityType不变。

EN: Actor observations expose attribute bases, effective values, sorted modifiers, burning state and `night_damage_add`. The latter is added at the damage entry, separate from vanilla attack attributes. `summon_weights` has positive weights for skeleton_r, zombie_r and creeper_r; disabled species are filtered before weighted selection. Native tests passed attribute overrides, weighted seeded summons, sunlight immunity, lava damage, night stages/health ratios and melee damage. Full vanilla parity and other night damage sources remain unverified.

繁體：快照列出基礎值、有效值、排序modifier、燃燒及夜間傷害增量；增量於傷害入口加算。召喚權重為骷髏、殭屍、苦力怕三個正數，先排除停用物種再抽樣。屬性覆寫、種子權重召喚、陽光免傷、熔岩傷害、夜間階數與生命比例及近戰已實測通過；完整原版對照與其他傷害來源仍待驗證。

简体：快照列出属性分项、燃烧及夜间伤害增量。召唤权重为三个正数，先排除停用物种再抽样。属性、召唤、阳光、熔岩、夜间阶数与生命比例及近战实测通过；完整对照及其他伤害来源仍待验证。

EN: Potion impacts retain the launch request ID. Each COMMAND target links to its source event, and native creeper explosions emit their actor/life/position. Shared input and physics remain subject to the world tick quota.

繁體：藥水命中保留發射請求，指揮目標連結來源事件，苦力怕爆炸記錄身份生命及位置；輸入與物理仍依世界tick配額。

简体：药水命中保留发射请求，指挥目标与爆炸具有来源事件；输入及物理依世界tick配额。
