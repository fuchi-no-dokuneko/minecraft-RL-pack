import json,math
from pathlib import Path
from portal_fixture import PortalWorld

t=PortalWorld('a','portal-return-trace');out={}
try:
    t.call('Observe');a=t.actor('human_r');out['before']=a
    assert a['dimension_id']=='minecraft:the_nether'
    frame=t.acquire('human_r');t.call('SetConfig',dict(mode='SPRINT'))
    # Vanilla refreshes the portal cooldown while the player remains inside.
    t.step(10,[dict(frame,move=dict(world_dx=0,world_dz=-1))]);t.step(20,[frame])
    assert t.actor('human_r')['body']['portal_cooldown']==0
    entry=json.loads(Path('fan-out/portal-result.json').read_text())
    target=next(v for v in entry['after']['actors'] if v['species']=='human_r')['position']
    for _ in range(100):
        p=t.actor('human_r')['position'];dx=target[0]-p[0];dz=target[2]-p[2]
        length=math.hypot(dx,dz)
        if length<.2:break
        scale=min(1,length*.8)/length
        t.step(1,[dict(frame,move=dict(world_dx=dx*scale,world_dz=dz*scale))])
    out['entry']=t.actor('human_r');t.step(100,[frame]);out['after']=t.actor('human_r')
    assert out['after']['dimension_id']=='minecraft:overworld'
    for key in ('actor_uuid','entity_uuid','life_index'):
        assert out['after'][key]==a[key]
    assert not out['after']['body']['teleport_pending']
    out['events']=t.events();changes=[e for e in out['events'] if e['event_type']=='ACTOR_DIMENSION_CHANGED']
    assert len(changes)==2 and changes[-1]['payload']['dimension_id']=='minecraft:overworld'
    out['status']='PASS';print('NATIVE_PORTAL_ROUND_TRIP_IDENTITY_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    Path('fan-out/portal-return-result.json').write_text(json.dumps(out,indent=2));t.close()
