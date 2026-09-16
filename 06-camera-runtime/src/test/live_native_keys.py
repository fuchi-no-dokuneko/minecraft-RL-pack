import json
import time
from pathlib import Path
from native_keys import Keys
from native_ready import wait_view
from mc_contracts.client import Client

path=Path('06-camera-runtime/data/uat/input-state.json')
trace=[]
def state():
    s=json.loads(path.read_text());trace.append(s);return s
def wait(predicate):
    end=time.monotonic()+8
    while time.monotonic()<end:
        s=state()
        if predicate(s):return s
        time.sleep(.1)
    raise AssertionError(trace[-1])
k=Keys();c=Client()
try:
    wait_view()
    k.focus();k.move(500,400);k.button(1,True);time.sleep(.1);k.button(1,False);time.sleep(.3);k.tap('F6');time.sleep(.4);k.move(960,130);k.button(1,True);time.sleep(.1);k.button(1,False)
    s=wait(lambda s:s.get('lease') is not None)
    actor_id=s['lease']['actor_uuid']
    a=lambda s:next(a for a in s['actors'] if a['actor_uuid']==actor_id)
    assert a(s)['species']=='witch_r'
    before=a(s)
    time.sleep(.5);k.key('w',True);time.sleep(.4)
    local=json.loads(Path('06-camera-runtime/data/uat/input-local.json').read_text());print('INPUT_LOCAL',local,flush=True)
    assert state()['tick']==s['tick']
    k.key('Shift_L',True);k.tap('F7');time.sleep(.8);k.key('Shift_L',False);k.key('w',False);time.sleep(.3)
    s=state();after=a(s)
    assert sum((x-y)**2 for x,y in zip(before['position'],after['position']))>.01
    for x in (1080,1100,1120):
        k.move(x,540);time.sleep(.35)
        local=json.loads(Path('06-camera-runtime/data/uat/input-local.json').read_text())
        if abs(local['frame']['look']['yaw']-after['yaw'])>1:break
    old=state()['tick'];k.tap('F7');wait(lambda s:s['tick']==old+1)
    turned=a(state());assert abs(turned['yaw']-after['yaw'])>1
    inventory=turned['skills']['potions']['SUMMON']
    k.tap('3');k.button(3,True);time.sleep(.1);k.button(3,False);time.sleep(.2);k.tap('F7')
    s=wait(lambda s:a(s)['skills']['potions']['SUMMON']==inventory-1)
    assert s['lease']['actor_uuid']==actor_id
    result=c.call(s,'GetEvents')
    assert result['code']=='OK'
    Path('fan-out/native-keyboard-events.json').write_text(json.dumps(result,indent=2))
    print('NATIVE_WASD_MOUSE_AND_SUMMON_PASS',before['position'],after['position'],turned['yaw'])
finally:
    k.key('w',False);k.key('Shift_L',False);k.button(3,False);k.close();c.close()
    Path('fan-out/native-keyboard-states.json').write_text(json.dumps(trace,indent=2))
