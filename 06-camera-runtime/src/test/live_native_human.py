import json
import time
from pathlib import Path
from native_probe import Probe
from native_ready import wait_view

p=Probe()
def actor(s,kind):return next(a for a in s['actors'] if a['species']==kind)
try:
    wait_view()
    p.keys.focus();p.click(500,400);time.sleep(.3);p.menu(0)
    state=p.wait(lambda s:s.get('lease') is not None)
    assert actor(state,'human_r')['inventory'][0]['stack']['item_id']=='mc:tnt_cannon'
    time.sleep(.3)
    before=actor(state,'human_s')['health']
    p.button(1);state=p.step()
    assert actor(state,'human_s')['health']<before,(state['code'],state.get('feedback'))
    base=actor(state,'human_r')['position'][1]
    p.keys.key('space',True);time.sleep(.2);state=p.step(10);p.keys.key('space',False)
    assert actor(state,'human_r')['position'][1]>base+.1
    p.button(3);state=p.step()
    result=p.client.call(state,'GetEvents')
    events=result['events']
    assert any(e['event_type']=='PLAYER_ATTACK' for e in events)
    assert any(e['event_type']=='TNT_FIRED' for e in events),(state['code'],state.get('feedback'))
    Path('fan-out/native-human-events.json').write_text(json.dumps(result,indent=2))
    old=state['lease'];tick=state['tick']
    time.sleep(.4);assert p.read()['tick']==tick
    p.menu(1);state=p.wait(lambda s:not s.get('lease') and not s.get('env_session_id'))
    env=p.client.call(state,'AcquireEnvironment',dict(job_id='after-native',mode='TRAINING'))['env_session_id']
    new=p.client.call(state,'AcquireActor',dict(actor_uuid=old['actor_uuid'],controller_id='program'),env)
    args=dict(expected_tick=tick,n_ticks=1,actions=[old])
    rejected=p.client.call(state,'Step',args,env);assert rejected['code']=='CONTROL_CONFLICT'
    fresh=dict(old,actor_session_id=new['actor_session_id']);args['actions']=[fresh]
    accepted=p.client.call(state,'Step',args,env);assert accepted['code']=='OK'
    p.client.call(state,'ReleaseActor',dict(fresh,next_mode='EXTERNAL_WAIT'),env)
    p.client.call(state,'ReleaseEnvironment',dict(mode='FROZEN'),env)
    Path('fan-out/native-human-handoff.json').write_text(json.dumps(dict(rejected=rejected,accepted=accepted),indent=2))
    print('NATIVE_HUMAN_ATTACK_JUMP_TNT_RELEASE_HANDOFF_PASS',tick)
finally:p.close('native-human')
