"""A stale target in another context must not churn a valid frozen view."""
import json,time
from pathlib import Path
from live_session import LiveWorld
from debug_probe import config,wait,save
from observer_readiness import ready

t=LiveWorld('b','debug-stale-camera');result={}
try:
    t.call('Reset',dict(scene='gameplay',actors=[
        dict(key='old',species='human_r',x=.5,z=-12.5)]))
    old=t.actor('human_r')['actor_uuid'];ready(t,old,['uat','train'])
    t.call('Reset',dict(scene='castle_smoke',seed=11))
    actor=t.actor()['actor_uuid'];assert actor!=old
    config(actor_uuid=actor)
    t.call('SetCamera',dict(camera_id='uat',mode='fixed',resource_pack_id='vanilla',
        pose=dict(x=-7,y=94,z=-15.5,yaw=0,pitch=62,fov=65)))
    panel=wait(t.world);rows=[]
    for _ in range(20):
        time.sleep(.1)
        view=json.loads(Path('06-camera-runtime/data/uat/view.json').read_text())
        debug=wait(t.world,timeout=5)
        assert debug['view_seq']==view['view_seq']==panel['view_seq']
        rows.append(dict(view_seq=view['view_seq'],tick=view['tick'],status=debug['status']))
    stale=json.loads(Path('06-camera-runtime/data/train/view.json').read_text())
    assert stale['code']=='ACTOR_UNKNOWN' and not stale['available']
    t.call('Observe');assert t.world['tick']==0
    result=dict(status='PASS',world=t.world,stale=stale,rows=rows)
    print('NATIVE_STALE_CAMERA_FROZEN_VALID_VIEW_STABLE_PASS',flush=True)
except Exception as error:result.update(status='FAIL',error=repr(error));raise
finally:save('stale-camera',result);t.close()
