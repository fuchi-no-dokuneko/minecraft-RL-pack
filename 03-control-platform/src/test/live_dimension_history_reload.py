import json,sys
from pathlib import Path
from live_session import LiveWorld
from dimension_region_probe import occupancy
from mc_contracts.client import Client

t=None;client=Client();out={}
try:
    if len(sys.argv)>1 and sys.argv[1]=='resume':
        out=json.loads(Path('fan-out/dimension-history-reload.json').read_text())
        out.pop('error',None);out['resumed_existing_instance']=True
    else:
        t=LiveWorld('a','dimension-history-before');t.call('Observe')
        out['world_before']=t.world.copy();out['before']=occupancy(t)
        assert out['before']['the_nether']['species']['human_r']['current_count']==1
        t.close();t=None
        stopped=client.http.delete('/api/instances/a',timeout=60);stopped.raise_for_status()
        started=client.http.post('/api/instances',json=dict(name='a',port=25565,composition='control'),timeout=60)
        started.raise_for_status();out['start']=started.json()
    t=LiveWorld('a','dimension-history-after');t.call('Observe');out['world_after']=t.world.copy()
    out['after']=occupancy(t)
    assert t.world['incarnation']==out['world_before']['incarnation']+1
    assert t.world['tick']==out['world_before']['tick']
    for dimension in out['before']:
        assert out['before'][dimension]['species']==out['after'][dimension]['species']
    t.call('Reset',dict(scene='castle_smoke'));out['reset']=occupancy(t)
    assert all(s['current_count']==s['visited_count']==0 for s in out['reset']['the_nether']['species'].values())
    assert out['reset']['overworld']['species']['witch_r']['current_count']==1
    out['status']='PASS';print('DIMENSION_OCCUPANCY_RELOAD_AND_RESET_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    Path('fan-out/dimension-history-reload.json').write_text(json.dumps(out,indent=2))
    if t:t.close()
    client.close()
