import json
from pathlib import Path
from checkpoint_probe import CheckpointProbe
from stop_baseline_cases import preconditions

t=CheckpointProbe('b','stop-baseline-trace');result={'cases':[]}
path=Path('fan-out/stop-baseline-result.json')

def bounded(args,limit):
    t.call('Reset',args);episode=t.world['episode_id']
    reply=t.step(limit+3)
    assert reply['actual_ticks']==limit and reply['truncated'] and not reply['terminated'],reply
    assert reply['end_reason']=='TIME_LIMIT' and t.world['tick']==limit
    result['cases'].append(dict(reset=args,episode_id=episode,reply=reply))

try:
    bounded(dict(scene='castle_smoke',seed=11,stop_spec=dict(tick_limit=7)),7)
    for args in ({},dict(seed=12),dict(config=dict(day_minutes=20))):bounded(args,7)
    bounded(dict(stop_spec=dict(tick_limit=13)),13);bounded({},13)
    result['preconditions']=preconditions(t)
    for args in (dict(stop_spec={}),dict(scene='castle_smoke')):
        t.call('Reset',args);reply=t.step(10)
        assert reply['actual_ticks']==10 and not reply['truncated'] and not reply['terminated']
    t.call('Reset',dict(scene='castle_smoke',stop_spec=dict(tick_limit=7)));t.step(2)
    before=t.world.copy();t=t.restart('stop-baseline-reload-trace')
    assert t.world['episode_id']==before['episode_id'] and t.world['tick']==2
    assert t.world['incarnation']==before['incarnation']+1
    bounded({},7)
    result.update(status='PASS',world_uuid=t.world['world_uuid'],incarnation=t.world['incarnation'])
    print('NATIVE_STOP_BASELINE_RESET_CONFIG_SEED_RELOAD_PASS',flush=True)
except Exception as error:result.update(status='FAIL',error=repr(error));raise
finally:path.write_text(json.dumps(result,indent=2));t.close()
