# Death drops / 死亡掉落 / 死亡掉落

EN: MC063 passes native cases17.1 and17.2. With drop_count=1, each of the four R species produces zero souls at probability0 and one at probability1. Three further ticks retain exactly one death record and one drop decision per individual.

繁體：MC063原生案例17.1及17.2通過。drop_count為一時，四種R怪物在機率零各掉零粒，機率一各掉一粒。再推進三tick，每個個體仍只有一筆死亡與掉落判定。

简体：MC063原生案例17.1及17.2通过。drop_count为一时，四种R怪物在概率零各掉零粒，概率一各掉一粒。再推进三tick，每个个体仍只有一笔死亡与掉落判定。

EN: A one-health skeleton dies at tick0, revives at tick60 with life_index2 and a new entity_uuid, then dies to a native human melee attack at tick61. Two distinct death_ids produce two souls. Sending the identical lethal Step request three times returns one result; after tick64 there are still only two deaths and two drop decisions.

繁體：一生命值骷髏於tick0死亡，tick60以生命次數二及新實體身份復活，tick61被人類原生近戰殺死。兩個death_id共產兩粒；致死Step同請求重送三次結果相同，tick64仍為兩次死亡與兩次判定。

简体：一生命值骷髅于tick0死亡，tick60以生命次数二及新实体身份复活，tick61被人类原生近战杀死。两个death_id共产两粒；致死Step同请求重发三次结果相同，tick64仍为两次死亡与两次判定。

```bash
03-control-platform/.local-tool-app/venv/bin/python 03-control-platform/src/test/live_death_drops.py
```

EN: Fixtures, requests and events: `death_drop_cases.py`, `fan-out/death-drops-trace.json`, `death-drops-result.json` and `death-drops-run.log`. Requirement17 remains PARTIAL: retrying Step does not directly replay an internal death_id callback; creeper explosion death and ADMIN_REMOVE need dedicated cases. No mocked game state is used.

繁體：夾具、請求與事件見上述測試及fan-out結果。第17項仍為PARTIAL；重送Step未直接重播內部death_id回呼，苦力怕爆炸死亡及管理移除仍需專項案例；未模擬遊戲狀態。

简体：夹具、请求与事件见测试及fan-out结果。第17项仍为PARTIAL；重发Step未直接重放内部death_id回调，苦力怕爆炸死亡与管理移除仍需专项案例；未模拟游戏状态。
