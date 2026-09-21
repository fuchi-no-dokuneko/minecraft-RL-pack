import json
from pathlib import Path
from live_session import LiveWorld

worlds=[];out={}
try:
    worlds=[LiveWorld(n,'registry-job-'+n) for n in ('a','b')];a,b=worlds
    for t in worlds:t.call('Reset',dict(scene='castle_smoke',seed=11))
    before=a.call('Observe')['observation'];f=b.acquire();rows=[]
    for index in range(10):
        observed=b.call('Observe')['observation']
        result=b.step(1,[dict(f,move=dict(world_dx=1,world_dz=0))])
        assert result['tick_start']==observed['tick'] and result['tick_end']==observed['tick']+1
        assert result['world_uuid']==observed['world_uuid']==b.world['world_uuid']
        assert result['observation']['episode_id']==b.world['episode_id']
        rows.append(dict(observed=observed,result=result))
    after=a.call('Observe')['observation']
    for key in ('tick','episode_id','actors','day_cycle','occupancy','effective_config'):
        assert after[key]==before[key],key
    events=b.call('GetEvents')['events'];ids={r['result']['request_id'] for r in rows}
    applied=[e for e in events if e['event_type']=='ACTOR_ACTION' and e['payload'].get('request_id') in ids]
    assert len(applied)==10,applied
    out=dict(status='PASS',paused_world_before=before,paused_world_after=after,
        independent_world=b.world,queries_and_actions=rows,events=applied)
    print('NATIVE_PAUSED_JOB_TEN_QUERIES_TEN_ACTIONS_ISOLATION_PASS')
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    for t in worlds:t.close()
    Path('fan-out/registry-job-isolation-result.json').write_text(json.dumps(out,indent=2))
