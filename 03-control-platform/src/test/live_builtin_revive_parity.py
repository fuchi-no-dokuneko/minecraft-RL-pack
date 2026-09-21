import json
from pathlib import Path
from gameplay_probe import GameplayProbe
from revive_parity_case import options


t=GameplayProbe('b','builtin-revive-parity');out={}
try:
    t.call('Reset',dict(scene='gameplay',seed=11,**options(False),
        task_definition=dict(stop_spec=dict(castle_success=False,tick_limit=2000))))
    t.acquire('human_r');before=t.world.copy();t.call('SetConfig',dict(mode='SPRINT'))
    for _ in range(150):
        t.step(1)
        if t.world['actors'][1]['life_state']=='ALIVE':break
    events=t.events();choices=[e for e in events if e['event_type']=='BUILTIN_POTION_DECISION']
    assert len(choices)==1 and choices[0]['payload']['potion_kind']=='REVIVE',choices
    target=t.world['actors'][1];prior=before['actors'][1]
    assert target['actor_uuid']==prior['actor_uuid'] and target['life_index']==2
    assert target['entity_uuid']!=prior['entity_uuid'] and target['health']==target['max_health']
    assert t.world['actors'][0]['skills']['potions']['REVIVE']==0
    out.update(status='PASS',before=before,after=t.world.copy(),events=events,
        scope='Same successful REVIVE fixture; native AI chooses launch timing and trajectory')
    print('BUILTIN_REVIVE_COMMON_FIXTURE_PASS')
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    t.close();Path('fan-out/builtin-revive-parity-result.json').write_text(json.dumps(out,indent=2))
