import json,time
from pathlib import Path
from live_session import LiveWorld


def prepare():
    before={};instances={}
    for name in ('a','b'):
        t=LiveWorld(name,'registration-before-'+name)
        try:
            t.call('Reset',dict(scene='gameplay',seed=11,actors=[
                dict(key='registration-w',species='witch_r',x=.5,z=-12.5),
                dict(key='registration-r',species='human_r',x=4.5,z=-12.5)],config=dict(
                    initial_stock=[dict(item_id='minecraft:iron_sword',count=1)])))
            t.call('Observe');assert all(a['controller']=='BUILTIN' for a in t.world['actors'])
            if name=='b':t.call('SetCamera',dict(camera_id='uat',mode='tracking',
                actor_uuid=t.actor('human_r')['actor_uuid'],offset=[-3,4,0],fov=50))
            before[name]=t.world.copy()
            instances[name]=json.loads(Path('02-minecraft-runtime/data',name,'instance.json').read_text())
        finally:t.close()
    return before,instances


def events(client,cursor,ids):
    found={};deadline=time.monotonic()+15
    with client.http.stream('GET','/api/events',params=dict(cursor=cursor)) as response:
        response.raise_for_status()
        for line in response.iter_lines():
            assert time.monotonic()<deadline,('REGISTRATION_EVENTS_MISSING',list(found))
            if not line.startswith('data: '):continue
            value=json.loads(line[6:]);wid=value.get('world_uuid')
            if value['event_type']=='WORLD_REGISTERED' and wid in ids:
                found[wid]=value
                if len(found)==len(ids):return found
    raise AssertionError('REGISTRATION_STREAM_ENDED')
