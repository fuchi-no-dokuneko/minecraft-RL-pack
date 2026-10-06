import json,time
from pathlib import Path


def ready(t,actor,contexts):
    expected={}
    for context in contexts:
        expected[context]=t.call('SetCamera',dict(camera_id=context,mode='top_down',
            actor_uuid=actor,resource_pack_id='vanilla'))['view']['camera']
    deadline=time.monotonic()+180
    for context in contexts:
        path=Path(f'06-camera-runtime/data/{context}/view.json')
        while time.monotonic()<deadline:
            try:
                v=json.loads(path.read_text())
                if (all(v.get(k)==t.world[k] for k in ('world_uuid','incarnation','episode_id','tick'))
                    and v.get('camera')==expected[context] and v.get('available') and v.get('rendered_ns')):break
            except (OSError,ValueError):pass
            time.sleep(.1)
        else:raise AssertionError(('OBSERVER_NOT_READY',context))


def presence(t):
    region=dict(dimension_id='minecraft:overworld',xmin=-16,xmax=16,ymin=63,ymax=100,zmin=-16,zmax=16)
    r=t.call('GetRegionSnapshot',dict(region=region,fields=['living_entities'],required_fields=['living_entities'],page_size=256))
    assert r['next_cursor'] is None
    return [v['entity_uuid'] for v in r['records'] if v.get('entity_type')=='minecraft:player' and 'actor' not in v]
