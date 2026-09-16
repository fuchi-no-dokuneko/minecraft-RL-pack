import json,subprocess,time
from pathlib import Path
from native_probe import Probe
from native_ready import wait_view

p=Probe()
def witch(state):return next(a for a in state['actors'] if a['species']=='witch_r')
try:
    wait_view();p.keys.focus();p.click(500,400);time.sleep(.3);p.menu(0)
    state=p.wait(lambda s:s.get('lease') is not None);before=state['tick']
    assert witch(state)['health']<witch(state)['max_health']
    p.keys.tap('r');time.sleep(.2);assert p.read()['tick']==before
    state=p.step();assert witch(state)['self_ability']['drinking']
    reply=p.client.call(state,'SetCamera',dict(camera_id='uat',mode='fixed',actor_uuid=witch(state)['actor_uuid'],
        pose=dict(x=.5,y=68.5,z=-15.5,yaw=0,pitch=45,fov=50,width=1920,height=1080)),state['env_session_id'])
    assert reply['code']=='OK'
    state=p.step(10);assert witch(state)['self_ability']['drinking']
    time.sleep(.5)
    subprocess.run(['/mnt/agnet/AI-agent/Common-script/pc-capscreen',
        '/mnt/agnet/AI-agent-media/process-cache/minecraft-seven-modules/native-witch-drinking.png'],check=True)
    for _ in range(3):state=p.step(10)
    assert not witch(state)['self_ability']['drinking']
    assert witch(state)['health']==witch(state)['max_health']
    events=p.client.call(state,'GetEvents')['events']
    starts=[e for e in events if e['event_type']=='SELF_ABILITY_STARTED']
    assert len(starts)==1
    Path('fan-out/native-self-events.json').write_text(json.dumps(events,indent=2))
    p.menu(2);p.wait(lambda s:not s.get('lease'))
    print('NATIVE_KEYBOARD_WITCH_HEALING_AND_TICK_QUOTA_PASS')
finally:p.close('native-self')
