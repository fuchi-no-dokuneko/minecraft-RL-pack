from live_session import LiveWorld
from lifecycle_probe import LifecycleProbe
from lifecycle_start import start_competing

p=LifecycleProbe();out={};a=b=c=listener=None;old=None
try:
    old=p.api('GET','/api/instances/a');other=p.api('GET','/api/instances/b')
    assert old['running'] and other['running'] and old['pid']!=other['pid']
    a=LiveWorld('a','lifecycle-attach');a.call('Observe');a.step(1)
    out['attached']=a.world.copy();a.close();a=None
    b=LiveWorld('b','lifecycle-isolation');b.call('Reset',dict(scene='castle_smoke',seed=11))
    b.call('SetConfig',dict(mode='SPRINT'));out['other_before']=b.world.copy()
    p.stopped('a',old['pid'],old['port']);listener=p.listener(old['port'])
    conflict=p.api('POST','/api/instances',dict(name='lifecycle-c',port=old['port'],composition='control'),409)
    assert conflict['code']=='PORT_IN_USE'
    assert any(v['pid']==listener.pid and v['name'] for v in conflict['owners'])
    starts=start_competing(p,b,old['port']);out['starts']=starts
    assert listener.poll() is not None
    c=LiveWorld('lifecycle-c','lifecycle-provision');c.step(10);out['provisioned']=c.world.copy()
    assert c.world['world_uuid'] not in {old['world_uuid'],other['world_uuid']}
    c.close();c=None;p.stopped('lifecycle-c',starts[0]['pid'],old['port'])
    spec=dict(name='a',port=old['port'],composition=old['composition'],**old['settings'])
    restarted=p.api('POST','/api/instances',spec);out['restart']=restarted
    for _ in range(10):b.step(1)
    a=LiveWorld('a','lifecycle-reattach');a.call('Observe')
    assert a.world['world_uuid']==old['world_uuid'] and a.world['incarnation']==old['incarnation']+1
    assert a.world['episode_id']==out['attached']['episode_id']
    assert a.world['tick']==out['attached']['tick'];a.step(10)
    out.update(reattached=a.world.copy(),other_after=b.world.copy())
    assert b.world['tick']==20 and b.world['episode_id']==out['other_before']['episode_id']
    assert p.peak<=2
    out['status']='PASS';print('NATIVE_LIFECYCLE_ATTACH_PROVISION_CONCURRENT_START_FORCE_RESTART_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    for t in (a,b,c):
        if t:t.close()
    if listener and listener.poll() is None:listener.terminate();listener.wait()
    p.close(out)
