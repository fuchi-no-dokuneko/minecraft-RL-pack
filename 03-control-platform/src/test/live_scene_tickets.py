import json
from pathlib import Path
from reset_probe import ResetProbe
from mc_contracts.client import Client

t=ResetProbe('a','scene-tickets-trace');out={};path=Path('fan-out/scene-tickets-result.json')
client=Client();other_id=json.loads(Path('02-minecraft-runtime/data/b/instance.json').read_text())['world_uuid']
other=client.wait_world(other_id)
before=client.call(other,'Observe')['observation']
try:
    blocks=[dict(x=x,y=64,z=0,block='minecraft:stone') for x in (-33,32)]
    t.call('Reset',dict(scene='gameplay',actors=[dict(key='r',species='human_r',x=15.5,z=-14.5)],
        config=dict(scene_blocks=blocks)))
    state=t.world.copy();required={tuple(p) for p in state['required_chunks']}
    assert {(-3,0),(2,0)}<=required and len(required)==6
    assert state['ready_chunks']==state['required_chunks']
    assert state['chunk_loading']['forced_chunks']==6
    frame=t.acquire('human_r');t.call('SetConfig',dict(mode='SPRINT'))
    t.step(100,[dict(frame,move=dict(world_dx=1,world_dz=0))])
    actor=t.actor('human_r')
    assert abs(actor['position'][0]-15.7)<1e-6 and actor['body']['horizontal_collision'],actor
    out['border']=actor;out['loaded']=state
    t.release_actors();t.call('Reset',dict(scene='castle_smoke'))
    assert len(t.world['required_chunks'])==4 and t.world['ready_chunks']==t.world['required_chunks']
    assert t.world['chunk_loading']['forced_chunks']==4
    after=client.call(other,'Observe')['observation']
    for k in ('world_uuid','incarnation','episode_id','tick','required_chunks','ready_chunks','effective_config'):
        assert before[k]==after[k],k
    out.update(status='PASS',reset=t.world,other_before=before,other_after=after)
    print('NATIVE_REQUIRED_CHUNKS_BORDER_RELEASE_ISOLATION_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:path.write_text(json.dumps(out,indent=2));t.close();client.close()
