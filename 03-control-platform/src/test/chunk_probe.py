import json
import time
from pathlib import Path
import psutil
from reset_probe import ResetProbe
from mc_contracts.client import Client


def restart(name,distance,other):
    c=Client();old=c.http.get(f'/api/instances/{name}').json()
    response=c.http.delete(f'/api/instances/{name}');response.raise_for_status()
    start=time.perf_counter()
    spec=dict(name=name,port=old['port'],composition=old['composition'],
        view_distance=distance,simulation_distance=distance)
    response=c.http.post('/api/instances',json=spec);response.raise_for_status();started=response.json()
    before=other.world.copy();steps=[other.step(1) for _ in range(10)]
    assert other.world['incarnation']==before['incarnation'] and other.world['episode_id']==before['episode_id']
    assert other.world['tick']==before['tick']+10
    world=c.wait_world(started['world_uuid'],started['incarnation'],timeout=180)
    assert started['world_uuid']==old['world_uuid'] and started['incarnation']==old['incarnation']+1
    assert started['pid']!=old['pid']
    c.close()
    return dict(previous=old,start=started,ready=world,ready_seconds=time.perf_counter()-start,other_steps=steps)


def measure(name,distance):
    t=ResetProbe(name,'chunks-'+str(distance)+'-trace')
    try:
        t.call('Reset',dict(scene='gameplay',actors=[dict(key='r',species='human_r',x=-8.5,z=-14.5),
            dict(key='s',species='human_s',x=8.5,z=-14.5)]))
        instance=json.loads(Path(f'02-minecraft-runtime/data/{name}/instance.json').read_text())
        process=psutil.Process(instance['pid']);samples=[]
        for _ in range(5):
            t.call('Observe');value=t.world['chunk_loading']
            assert value['view_distance']==value['simulation_distance']==distance,value
            assert value['required_chunks']==value['ready_chunks']==4
            samples.append(dict(chunks=value,rss_bytes=process.memory_info().rss,tick=t.world['tick']))
            time.sleep(.5)
        return dict(world=t.world.copy(),samples=samples)
    finally:t.close()
