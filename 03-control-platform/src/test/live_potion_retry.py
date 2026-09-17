import json
from pathlib import Path
from uuid import uuid4
from gameplay_probe import GameplayProbe

t=GameplayProbe('b','potion-retry-trace');cases=[];path=Path('fan-out/potion-retry-result.json')
try:
    for kind in ('COMMAND','REVIVE','SUMMON'):
        t.call('Reset',dict(scene='gameplay',seed=11,actors=[dict(key='witch',species='witch_r',x=.5,z=-14.5,souls=7)],
            config=dict(initial_potions=1,potion_cap=2,pickup_species=[])))
        f=t.acquire();t.call('SetConfig',dict(mode='SPRINT'));key=str(uuid4())
        args=dict(expected_tick=0,n_ticks=1,actions=[dict(f,operation=dict(action_type='cast_potion',args=dict(
            potion_kind=kind,launch_direction=dict(x=0,y=-.6,z=.8))))])
        results=[t.call('Step',args,request_id=key) for _ in range(3)]
        assert results[0]==results[1]==results[2]
        a=t.actor();assert t.world['tick']==1 and a['skills']['potions'][kind]==0
        assert a['skills']['soul_balance']==7
        throws=[e for e in t.events() if e['event_type']=='POTION_THROW']
        assert len(throws)==1 and throws[0]['payload']['request_id']==key
        entities=[e for e in t.entities() if e['entity_uuid']==throws[0]['payload']['entity_uuid']]
        assert len(entities)==1,throws
        before=t.world['actors'];bad=t.step(1,args['actions'],code='INSUFFICIENT_RESOURCE')
        t.call('Observe');assert t.world['tick']==1 and t.world['actors']==before
        cases.append(dict(kind=kind,episode_id=t.world['episode_id'],request_id=key,actor=a,
            event=throws[0],projectile=entities[0],retries=3,rejected=bad));t.release_actors()
    path.write_text(json.dumps(dict(status='PASS',world_uuid=t.world['world_uuid'],cases=cases),indent=2))
    print('THREE_NATIVE_POTIONS_ONE_PROJECTILE_RETRY_RESOURCE_PASS',flush=True)
except Exception as error:
    path.write_text(json.dumps(dict(status='FAIL',error=repr(error),cases=cases),indent=2));raise
finally:t.close()
