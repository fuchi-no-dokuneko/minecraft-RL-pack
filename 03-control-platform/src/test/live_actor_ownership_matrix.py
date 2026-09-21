import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from threading import Barrier
from uuid import uuid4
from mc_contracts.client import Client
from live_session import LiveWorld

t=LiveWorld('b','actor-ownership-trace');out={}
try:
    kinds=['witch_r','human_r','human_s','skeleton_r','zombie_r','creeper_r']
    t.call('Reset',dict(scene='gameplay',actors=[dict(key=s,species=s,x=-12+i*4,z=-14.5) for i,s in enumerate(kinds)]))
    out['before']=t.world.copy();out['rejections']=[]
    for kind in kinds[2:]:
        reply=t.call('AcquireActor',dict(actor_uuid=t.actor(kind)['actor_uuid'],controller_id='denied'),code='ACTOR_KIND_UNSUPPORTED')
        out['rejections'].append(dict(species=kind,result=reply))
    t.call('Observe');assert t.world['actors']==out['before']['actors'] and t.world['tick']==0
    out['races']=[]
    for kind in kinds[:2]:
        actor=t.actor(kind)['actor_uuid'];barrier=Barrier(2)
        def acquire(owner):
            client=Client()
            try:
                barrier.wait(timeout=5)
                result=client.call(t.world,'AcquireActor',dict(actor_uuid=actor,controller_id=owner),t.env)
                return dict(controller_id=owner,result=result)
            finally:client.close()
        with ThreadPoolExecutor(2) as pool:rows=list(pool.map(acquire,['mcp-race','gym-race']))
        winner=next(r for r in rows if r['result']['code']=='OK')
        losers=[r for r in rows if r['result']['code']=='CONTROL_CONFLICT'];assert len(losers)==1
        assert losers[0]['result']['controller_id']==winner['controller_id']
        frame=dict(actor_uuid=actor,actor_session_id=winner['result']['actor_session_id']);t.leases.append(frame)
        t.step(1,[dict(frame,actor_session_id=str(uuid4()))],code='CONTROL_CONFLICT')
        t.step(1,[dict(frame,move=dict(world_dx=0,world_dz=1))])
        assert t.actor(kind)['actor_session_id']==frame['actor_session_id']
        out['races'].append(dict(species=kind,requests=rows,frame=frame,world=t.world.copy()))
    out.update(status='PASS',events=t.call('GetEvents')['events'],world=t.world)
    print('NATIVE_FOUR_UNSUPPORTED_KINDS_AND_TWO_CONTROLLER_RACES_PASS')
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:t.close();Path('fan-out/actor-ownership-result.json').write_text(json.dumps(out,indent=2))
