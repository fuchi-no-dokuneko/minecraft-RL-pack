# Death events / 死亡事件 / 死亡事件

EN: Requirements17.1–17.3 pass native death, revival, retry, explosion and
Reset cases. Death records now include species. Successful Reset records
ADMIN_REMOVE in the old episode with soul_drop_count=0. Failed validation
leaves actors intact. Full C4 remains incomplete.

繁體：第17.1–17.3項通過原生死亡、復活、重送、爆炸與Reset案例。
死亡紀錄補上物種；成功Reset在舊回合記錄ADMIN_REMOVE及零掉落。
驗證失敗保留角色；完整C4仍未完成。

简体：第17.1–17.3项通过原生死亡、复活、重送、爆炸与Reset案例。
死亡记录补上物种；成功Reset在旧回合记录ADMIN_REMOVE及零掉落。
验证失败保留角色；完整C4仍未完成。

EN: Four species at probability0/1, count1 yield0/4 souls. A skeleton's
two lives produce two death IDs and decisions. Retried killing Step submits
once; subsequent ticks do not resample. A commanded creeper explodes at
tick12: probability0/1, count3 yield0/3 souls, one death and one decision.
The witch survives.

繁體：四物種在機率0／1、掉落量1時合計產出0／4粒。骷髏兩次生命產生
不同死亡ID及兩筆判定；致死Step重送只提交一次，後續tick不重新抽樣。
苦力怕在tick12爆炸；機率0／1、掉落量3時產出0／3粒，僅一筆死亡及
判定，女巫存活。

简体：四物种在概率0／1、掉落量1时合计产出0／4粒。骷髅两次生命产生
不同死亡ID及两笔判定；致死Step重送只提交一次，后续tick不重新抽样。
苦力怕在tick12爆炸；概率0／1、掉落量3时产出0／3粒，仅一笔死亡及
判定，女巫存活。

EN: Six-species Reset, retried three times, produces six removals and zero
deaths/drops. New baseline: one witch, balance5, tick0. Restart preserves
death species and selected state. PLAY/Reset/freeze/retry regression passes.

繁體：六物種Reset重送三次，只有六筆移除、零死亡及掉落；新基準為
女巫一名、餘額5、tick0。重啟保留死亡物種及選定狀態；PLAY／Reset／
凍結／重送回歸通過。

简体：六物种Reset重送三次，只有六笔移除、零死亡及掉落；新基准为
女巫一名、余额5、tick0。重启保留死亡物种及选定状态；PLAY／Reset／
冻结／重送回归通过。

```bash
for test in death_events death_drops reset_boundary checkpoint; do
  03-control-platform/.local-tool-app/venv/bin/python "03-control-platform/src/test/live_${test}.py"
done
```

EN: Evidence: fan-out/death-events-result.json, death-events-trace.json,
death-drops-result.json, reset-boundary-result.json, checkpoint-result.json.
No GUI acceptance claim.
繁體：上述證據保存請求及實際結果；沒有GUI驗收宣稱。
简体：上述证据保存请求及实际结果；没有GUI验收声明。
