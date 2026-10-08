"""Separate renderer cold readiness from strict content/fence regressions."""
import json
from pathlib import Path
from uuid import uuid4


def warm(t,camera,names):
    rows=[]
    try:
        for name in names:
            for attempt in range(3):
                key=str(uuid4())
                result=t.client.call(t.world,'Observe',dict(observation=dict(camera,camera_id=name)),t.env,key)
                obs=result['observation'];assert obs['tick']==t.world['tick']
                rows.append(dict(camera=name,attempt=attempt,request_id=key,code=result['code'],
                    sampling=result.get('sampling'),reason=result.get('reason'),timings=result.get('timings'),
                    episode_id=obs['episode_id'],tick=obs['tick'],snapshot_id=obs['snapshot_id']))
                if result['code']=='OK':
                    frame=result['frame'];assert result['sampling']=='accept'
                    for field in ('world_uuid','incarnation','episode_id','tick','snapshot_id'):
                        assert frame[field]==obs[field]
                    assert frame['captured_ns']>frame['resource_ready_ns']
                    break
                assert result['code']=='OBSERVATION_UNAVAILABLE' and result['sampling']=='discard',result
            else:raise AssertionError('RENDERER_NOT_READY '+name)
    finally:Path('fan-out/review-frame-warmup.json').write_text(json.dumps(rows,indent=2))
