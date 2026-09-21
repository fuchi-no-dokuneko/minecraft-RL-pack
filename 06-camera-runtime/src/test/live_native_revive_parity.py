import json,subprocess,time
from pathlib import Path
from native_probe import Probe
from native_ready import wait_view
from revive_parity_case import prepare,summarize,POSE

p=Probe();out=dict(cases=[])
try:
    for blocked in (True,False):
        label='native-revive-parity-'+str(blocked)
        before=prepare(blocked,label);wait_view(episode_id=before['episode_id'])
        p.keys.focus();p.click(500,400);time.sleep(.3);p.menu(0)
        state=p.wait(lambda s:s.get('lease') is not None)
        assert state['lease']['actor_uuid']==before['actors'][0]['actor_uuid'] and state['tick']==0
        time.sleep(.4);p.keys.tap('2');p.button(3);state=p.step()
        receipt=state['receipt'];assert receipt['code']=='OK'
        reply=p.client.call(state,'SetCamera',dict(camera_id='uat',mode='fixed',pose=POSE),state['env_session_id'])
        assert reply['code']=='OK'
        p.step(10);state=p.step(10)
        world=p.client.call(state,'Observe')['observation'];events=p.client.call(state,'GetEvents')['events']
        summary=summarize(before,world,events,blocked)
        throw=next(e for e in events if e['event_type']=='POTION_THROW')
        assert throw['payload']['request_id']==receipt['request_id']
        wait_view(episode_id=world['episode_id'],tick=21)
        capture='/mnt/agnet/AI-agent-media/process-cache/minecraft/mc131-'+label+'.png'
        subprocess.run(['/mnt/agnet/AI-agent/Common-script/pc-capscreen',capture],check=True)
        out['cases'].append(dict(summary=summary,before=before,after=world,events=events,
            receipt=receipt,capture=capture))
        p.menu(len(world['actors']));p.wait(lambda s:not s.get('lease'))
    out['status']='PASS';print('NATIVE_KEYBOARD_REVIVE_BLOCKED_AND_CLEAR_PARITY_PASS')
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    state=p.read()
    if state.get('lease'):
        p.client.call(state,'ReleaseActor',dict(state['lease'],next_mode='EXTERNAL_WAIT'),state['env_session_id'])
        p.client.call(state,'ReleaseEnvironment',dict(mode='FROZEN'),state['env_session_id'])
    p.close('native-revive-parity')
    Path('fan-out/native-revive-parity-result.json').write_text(json.dumps(out,indent=2))
