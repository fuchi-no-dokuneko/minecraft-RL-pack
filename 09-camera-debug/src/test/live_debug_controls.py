import json,time
from debug_probe import DATA,config,wait,save,screenshot
from native_keys import Keys
from debug_recording import start,stop

keys=Keys();out={};recording=None
try:
    config();baseline=wait();keys.focus()
    keys.tap('F10');out['hidden']=wait(enabled=False,status=None)
    keys.tap('F10');out['shown']=wait()
    keys.tap('F12');time.sleep(.3);out['next_page']=wait()
    assert out['next_page']['page']==1,out['next_page']
    keys.key('Shift_L',True)
    try:keys.tap('F12')
    finally:keys.key('Shift_L',False)
    time.sleep(.3);out['next_actor']=wait()
    assert out['next_actor']['actor_uuid']!=baseline['actor_uuid']
    assert out['next_actor']['page']==0
    config(page=0,actor_uuid=baseline['actor_uuid']);wait(actor=baseline['actor_uuid'])
    recording='debug-controls-'+str(int(time.time()));start(recording)
    time.sleep(4);out['recording']=stop(recording);recording=None
    out['image']=screenshot('debug-controls')
    assert out['recording']['debug_ready_frames']>=20
    out['status']='PASS'
finally:
    if recording:stop(recording)
    keys.close();save('controls',out)
