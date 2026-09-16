# Gameplay UAT / 玩法驗收 / 玩法验收

EN: Eleven native/API/MCP cases passed after correcting two command failures. Native keyboard healing also passed. This is partial requirement coverage, not completion of all 47 requirements.

繁體：修正兩項指揮錯誤後，十一個原生/API/MCP案例通過；原生鍵盤治療亦通過。這是部分需求覆蓋，47項尚未全部完成。

简体：修正两项指挥错误后，十一个原生/API/MCP案例及原生键盘治疗通过；47项尚未全部完成。

| Case / 案例 | Actual result / 實際結果 / 实际结果 |
|---|---|
| COMMAND | Four species targeted; creeper exploded at tick 12, distance 0.947344. Later hit won; expiry tick 42. / 四物種目標、爆炸、後到覆寫與到期通過 / 四物种目标、爆炸、后到覆盖与到期通过 |
| Attributes / 屬性 / 属性 | Zombie base overrides; native type retained. Sun immunity, lava damage, night stages 0/1/2/0, health ratios and melee increment passed. / 屬性與夜間近戰通過 / 属性与夜间近战通过 |
| Summon / 召喚 / 召唤 | Weighted seeded replay, enabled filtering, empty candidates passed. / 權重重放及候選過濾通過 / 权重重放与候选过滤通过 |
| Souls / 靈魂石 / 灵魂石 | 9.9/10/10.1 eligibility true/true/false; competing pickup total 5; native water displacement. / 邊界競爭水流通過 / 边界竞争水流通过 |
| Healing / 治療 / 治疗 | Frozen timer, native duration, cooldown, retry and stock separation passed; R/F7 GUI verified. / 原版計時與鍵盤通過 / 原版计时与键盘通过 |

EN: Evidence is under `fan-out/`: initial results and failures in `gameplay-refinement-20260917/`; corrected commands in `command-path-retest-20260917/`; GUI in `native-self-states.json`, `native-self-events.json`, `native-witch-drinking.png`. Scripts write request/result traces with world, episode and tick. Reproduce native API cases with:

```sh
03-control-platform/.local-tool-app/venv/bin/python \
  03-control-platform/src/test/run_gameplay_batch.py --output fan-out/gameplay-rerun
```

繁體：重跑腳本會重置B世界；原失敗、修正重測與GUI證據分開保存。完整原版能力、受阻尋路、其他三種自身飲用、夜間箭矢/藥水/爆炸及重啟持久化仍待驗證。

简体：脚本重置B世界；原失败、重测与GUI证据分别保存。完整原版能力、受阻寻路、其余饮用、夜间其他伤害及重启持久化待验。

EN: Full vanilla parity, blocked paths, other self abilities/night damage sources and restart persistence remain open. Built-in selection and bounded replay are covered in `02-minecraft-runtime/doc/builtin-witch.md` and `actor-randomness.md`.
