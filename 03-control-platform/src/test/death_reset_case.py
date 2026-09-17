import json
from pathlib import Path
from uuid import uuid4


def run(t):
    kinds=['skeleton_r','zombie_r','witch_r','creeper_r','human_r','human_s']
    t.call('Reset',dict(scene='gameplay',seed=11,config=dict(drop_probability=1,
        drop_count=3,pickup_species=[]),actors=[dict(key=s,species=s,x=-10+4*i,z=-12.5)
        for i,s in enumerate(kinds)]))
    before=dict(t.world);actors={a['actor_uuid']:a for a in before['actors']}
    log=Path('02-minecraft-runtime/data/b/domain-events.jsonl');offset=log.stat().st_size
    key=str(uuid4());args=dict(scene='gameplay',actors=[dict(key='new',species='witch_r',x=.5,z=-12.5,souls=5)])
    result=t.call('Reset',args,request_id=key)
    repeats=[t.client.call(before,'Reset',args,t.env,key) for _ in range(3)]
    assert all(r==result for r in repeats)
    with log.open('rb') as f:
        f.seek(offset);events=[json.loads(line) for line in f if line.strip()]
    removed=[e for e in events if e['event_type']=='ADMIN_REMOVE']
    assert len(removed)==6 and {e['payload']['actor_uuid'] for e in removed}==set(actors),removed
    for e in removed:
        p=e['payload'];a=actors[p['actor_uuid']]
        assert e['episode_id']==before['episode_id'] and e['tick']==before['tick']
        assert p==dict(actor_uuid=a['actor_uuid'],entity_uuid=a['entity_uuid'],life_index=1,
            species=a['species'],reason='RESET',soul_drop_count=0),p
    assert not any(e['event_type'] in ('DEATH','DROP_DECISION') for e in events)
    assert not t.world['deaths'] and t.world['ground_souls']==0 and len(t.world['actors'])==1
    assert t.actor()['skills']['soul_balance']==5 and t.world['tick']==0
    return dict(previous_episode=before['episode_id'],episode_id=t.world['episode_id'],
        request_id=key,retries=3,result=result,repeated=repeats,
        events=events,actors=t.world['actors'],ground_souls=0)
