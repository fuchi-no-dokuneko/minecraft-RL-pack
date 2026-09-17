# Spawn results / 生成結果 / 生成结果

EN: Requirements16.1–16.3 pass native Minecraft cases. Caps10 with live
populations10/12/9 report remaining0/0/1 and retain existing actors.
Rate60 times multiplier2 produces120 attempts in1200ticks:31 successes,
89 native-condition rejections. Attempt rate and successful births differ.

繁體：第16.1–16.3項原生案例通過。上限10、人口10／12／9的剩餘名額為
0／0／1，既存角色保留。頻率60乘倍率2，在1200tick嘗試120次，成功31、
原生條件拒絕89次；嘗試頻率與成功出生數分開記錄。

简体：第16.1–16.3项原生案例通过。上限10、人口10／12／9的剩余名额为
0／0／1，既存角色保留。频率60乘倍率2，在1200tick尝试120次，成功31、
原生条件拒绝89次；尝试频率与成功出生数分开记录。

EN: Half-open boundaries include x=-4 and exclude x=4. Equal-priority
regions select zone_a before zone_b; raising zone_b's priority transfers
ownership without moving or deleting actors. SUMMON creates3 zombies with
cap2. The next20 natural attempts reject CAP_REACHED; all3 remain.

繁體：半開邊界包含x=-4、不包含x=4。同優先序由zone_a取得重疊格；
提高zone_b優先序後歸屬切換，角色沒有移動或刪除。上限2仍可召喚3隻
殭屍，後續20次自然生成皆回報CAP_REACHED，原有3隻保留。

简体：半开边界包含x=-4、不包含x=4。同优先级由zone_a取得重叠格；
提高zone_b优先级后归属切换，角色没有移动或删除。上限2仍可召唤3只
僵尸，后续20次自然生成均返回CAP_REACHED，原有3只保留。

EN: A regional item multiplier expires at tick601. PLAY and SPRINT match
all240 attempt events and the successful spawn: left180/right60. Rates
return to120/60. Item-use, expiry, retry and Reset regressions pass.
Persistence and capacity remain separate acceptance work.

繁體：區域物品倍率於tick601到期；PLAY與SPRINT的240次嘗試及成功生成
逐項相等，左180、右60，到期頻率恢復120／60。物品使用、到期、重送與
重置回歸通過；持久化及容量另驗。

简体：区域物品倍率于tick601到期；PLAY与SPRINT的240次尝试及成功生成
逐项相等，左180、右60，到期频率恢复120／60。物品使用、到期、重送与
重置回归通过；持久化及容量另验。

```bash
for test in spawns spawn_effects spawn_boundaries; do
  03-control-platform/.local-tool-app/venv/bin/python "03-control-platform/src/test/live_${test}.py"
done
```

EN: Evidence: `fan-out/spawn-native.json`, `spawn-effects.json`,
`spawn-boundaries-result.json` and `spawn-boundaries-trace.json`.
繁體：上述證據保存請求、設定、回合、tick及實際結果；沒有GUI宣稱。
简体：上述证据保存请求、设置、回合、tick及实际结果；没有GUI宣称。
