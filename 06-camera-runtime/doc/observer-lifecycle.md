# Observer lifecycle / 觀察端生命週期 / 观察端生命周期

EN: Native observer isolation passed with both clients stopped, UAT/train connected, then both stopped again. Server region snapshots measured observer counts0,2,0. Each replay produced61 scene snapshots over600 ticks and234 identical domain events; natural spawning made30 attempts,3 successes and27 rejections. Actor state, positions, damage, revival, replenishment, day/night and occupancy matched; position tolerance is0.000001 block.

繁體：兩端關閉、UAT／train開啟、再關閉三次原生對照通過；伺服器快照實測觀察者數0、2、0。各跑600tick、61個快照及234筆相等事件，生成嘗試30次、成功3、拒絕27。角色、位置、傷害、復活、補給、日夜及佔領相等，位置容差百萬分之一格。

简体：两端关闭、UAT／train开启、再关闭三次原生对照通过；服务器快照实测观察者数0、2、0。各跑600tick、61个快照及234笔相等事件，生成尝试30次、成功3、拒绝27。角色、位置、伤害、复活、补给、日夜及占领相等，位置容差百万分之一格。

EN: Additional cases matched solo-player sleep through update100 (episode tick182), corpse presence at death tick42 and absence at tick72, and actual Nether travel/return. Raw requests retain identities; comparison normalizes episode/entity/session/request identifiers. The removal case tests native dead-body removal; full vanilla monster inheritance remains requirement15.

繁體：單人睡眠第100次更新（回合tick182）、死亡tick42的屍體至tick72移除，以及原生地獄往返亦相等。原始請求保留識別，比較只正規化運行識別。此處驗證屍體移除，完整原版怪物繼承仍歸需求15。

简体：单人睡眠第100次更新（回合tick182）、死亡tick42的尸体至tick72移除，以及原生地狱往返亦相等。原始请求保留标识，比较只规范运行标识。此处验证尸体移除，完整原版怪物继承仍归需求15。

```bash
06-camera-runtime/start.sh --stop
06-camera-runtime/start.sh --context train --stop
PYTHONPATH=03-control-platform/src/test:06-camera-runtime/src/test \
06-camera-runtime/.local-tool-app/venv/bin/python \
06-camera-runtime/src/test/live_observer_lifecycle.py
```

EN: Requires full worldB on25566. The test restores visible UAT and stops train. Evidence: `fan-out/observer-lifecycle-{off,on,off-again}.json`, `observer-lifecycle-result.json`, `mc117-acceptance.json` and traces. Requirement39 also uses the three-actor/six-mode and death/revival evidence from MC114; see [dimensions.md](dimensions.md).

繁體：需要25566的完整世界B；結束恢復UAT並停止train。上述紀錄保留實測值，需求39另引用MC114三角色六視角及死亡復活證據。

简体：需要25566的完整世界B；结束恢复UAT并停止train。上述记录保留实测值，需求39另引用MC114三角色六视角及死亡复活证据。
