import json
from pathlib import Path
from live_session import LiveWorld
from mc_contracts.client import Client

out={};a=b=None;client=Client()
try:
    a=LiveWorld('a','portal-reload-before');b=LiveWorld('b','portal-reload-isolation')
    a.call('Observe');b.call('Observe');out['before']=a.world.copy();out['other_before']=b.world.copy()
    old=a.actor('human_r');assert old['dimension_id']=='minecraft:the_nether'
    a.close();a=None
    stopped=client.http.delete('/api/instances/a');stopped.raise_for_status();out['stop']=stopped.json()
    started=client.http.post('/api/instances',json=dict(name='a',port=25565,composition='control'))
    started.raise_for_status();out['start']=started.json()
    for _ in range(10):b.step(1)
    out['other_after']=b.world.copy()
    assert b.world['tick']==out['other_before']['tick']+10
    assert b.world['episode_id']==out['other_before']['episode_id']
    a=LiveWorld('a','portal-reload-after');a.call('Observe');out['after']=a.world.copy()
    assert a.world['incarnation']==out['before']['incarnation']+1
    assert a.world['episode_id']==out['before']['episode_id'] and a.world['tick']==out['before']['tick']
    new=a.actor('human_r')
    for key in ('actor_uuid','entity_uuid','life_index','dimension_id','position','health','inventory'):
        assert old[key]==new[key],(key,old[key],new[key])
    frame=a.acquire('human_r');a.step(1,[frame]);out['stepped']=a.actor('human_r')
    assert out['stepped']['dimension_id']=='minecraft:the_nether'
    out['status']='PASS';print('NATIVE_NETHER_RELOAD_AND_OTHER_WORLD_TEN_STEPS_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    Path('fan-out/portal-reload-result.json').write_text(json.dumps(out,indent=2))
    for t in (a,b):
        if t:t.close()
    client.close()
