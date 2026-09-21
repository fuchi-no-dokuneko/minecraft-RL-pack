import json,time
from pathlib import Path


def check(view,shots):
    expected={r['entity_uuid']:r for r in view['tnt_entities']}
    actual={r['entity_uuid']:r for r in view['tnt_applied']}
    assert set(expected)==set(actual)=={s['entity_uuid'] for s in shots}
    for shot in shots:
        row=expected[shot['entity_uuid']];applied=actual[shot['entity_uuid']]
        for k in ('entity_id','entity_age','position','fuse'):assert row[k]==applied[k],(k,row,applied)
        assert applied['position']==shot['position']
    return actual


def native(p,state,count):
    result=p.client.call(state,'Observe',{},state['env_session_id'])
    assert result['code']=='OK';obs=result['observation'];shots=obs['tnt_projectiles']
    assert len(shots)==count
    deadline=time.monotonic()+10
    while time.monotonic()<deadline:
        view=json.loads(Path('06-camera-runtime/data/uat/view.json').read_text())
        if all(view[k]==obs[k] for k in ('episode_id','tick')):
            check(view,shots);return view
        time.sleep(.05)
    raise AssertionError(dict(observation=obs,view=view))
