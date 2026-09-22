"""Exercise the capacity worker on the eight-module native control profile."""
import json,threading,time
from pathlib import Path
from mc_contracts.client import Client
from mc_rl.capacity_worker import worker

instance=dict(json.loads(Path('02-minecraft-runtime/data/a/instance.json').read_text()),name='a')
client=Client()
try:
    world=client.wait_world(instance['world_uuid'])
    assert world['composition']=='control'
    rejected=client.call(world,'SetCamera',dict(camera_id='control-probe',mode='fixed',
        pose=dict(x=0,y=70,z=0,yaw=0,pitch=45,fov=50)))
    assert rejected['code']=='FEATURE_DISABLED',rejected
finally:client.close()
clock=[time.perf_counter()]
barrier=threading.Barrier(1,action=lambda:clock.__setitem__(0,time.perf_counter()))
config=dict(model='none',seed=11,observation='structured',step_ticks=10,action=0,
    warmup_seconds=0,measurement_seconds=2)
path=Path('fan-out/mc167-control-worker.jsonl')
result=worker(instance,config,path,barrier,clock)
assert not result.get('error'),result
rows=[json.loads(line) for line in path.read_text().splitlines()]
steps=[r for r in rows if r['kind']=='step']
assert steps and all(r['actual_ticks']==10 for r in steps)
assert not any(r['kind'] in ('error','cleanup_error') for r in rows)
metadata=json.loads(path.with_suffix('.metadata.json').read_text())
assert 'camera' not in metadata['world']['modules']
out=dict(status='PASS',world_uuid=instance['world_uuid'],composition='control',
    camera_result=rejected['code'],valid_transitions=len(steps),resources_monitored=False)
Path('fan-out/mc167-control-entry-result.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out),flush=True)
