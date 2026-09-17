import json
import time
from pathlib import Path
from storage_probe import StorageProbe

p=StorageProbe();result={}
def environment(mode):
    state=p.read();lease=p.client.call(state,'AcquireEnvironment',dict(job_id='storage-play',mode=mode))
    assert lease['code']=='OK',lease
    return state,lease['env_session_id']
try:
    state,env=environment('MANUAL')
    assert p.client.call(state,'ReleaseEnvironment',dict(mode='PLAY'),env)['code']=='OK'
    p.wait(lambda s:s['mode']=='PLAY');p.keys.focus();p.menu(0)
    p.wait(lambda s:s.get('lease') is not None);p.keys.tap('g');p.view()
    previous=p.read()['receipt'].get('input_id');slot=p.find('minecraft:apple')
    view=p.view();where=next(s for s in view['slots'] if s['slot']==slot)
    p.click_at(where['x']+10,where['y']+10,view)
    state=p.wait(lambda s:s.get('receipt',{}).get('input_id')!=previous and s['receipt']['code']=='OK')
    p.wait(lambda s:p.count('minecraft:apple')==1);time.sleep(.5)
    assert p.count('minecraft:apple')==1
    events=p.control_call('GetEvents')['events']
    tx=[e for e in events if e['event_type']=='STORAGE' and e['payload']['item']['item_id']=='minecraft:apple']
    assert len(tx)==1,tx
    result=dict(receipt=state['receipt'],event=tx[0],mode=state['mode'],inventory_count=1)
    p.keys.tap('g');p.view(lambda v:not v['open']);p.menu(2)
    p.wait(lambda s:not s.get('lease') and not s['env_session_id'])
    state,env=environment('TRAINING')
    assert p.client.call(state,'ReleaseEnvironment',dict(mode='FROZEN'),env)['code']=='OK'
    p.wait(lambda s:s['mode']=='FROZEN');print('NATIVE_STORAGE_PLAY_ONCE_WITHOUT_F7_PASS')
finally:
    Path('fan-out/native-storage-play.json').write_text(json.dumps(result,indent=2));p.close('native-storage-play')
