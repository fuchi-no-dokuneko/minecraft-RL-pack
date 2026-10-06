"""Film a real MCP/Gym/loaded-policy/native handoff without changing episodes."""
import json,os,subprocess,time
from pathlib import Path
from live_session import LiveWorld
from debug_probe import config,wait,MEDIA
from native_probe import Probe
from native_ready import wait_view
from uat_recording import camera
import debug_recording

folder=Path('fan-out/uat20261006-run/castle-learning')
score=json.loads((folder/'result.json').read_text());assert score['policy_pass']
t=LiveWorld('b','uat-handoff-camera');world=t.world
try:
    t.call('Reset',dict(scene='castle_smoke',seed=11));actor=t.actor()['actor_uuid']
    config(actor_uuid=actor)
    camera(t,(-3,75,-15),(-3,64,-9),75)
    wait(t.world)
finally:t.close()
name='controller-handoff-'+str(time.time_ns());destination=MEDIA/'recordings'/name
debug_recording.start(name)
p=None;out=dict(status='RUNNING')
try:
    env=dict(os.environ,MC_UAT_MODEL=str(folder/'model'),MC_UAT_PAUSE='3',MC_UAT_LOOK='{"yaw":0,"pitch":8}')
    with Path('fan-out/uat-handoff-worker.log').open('w') as log:
        subprocess.run(['05-mcp-gateway/.local-tool-app/venv/bin/python',
            '05-mcp-gateway/src/test/live_gym_handoff.py'],env=env,stdout=log,stderr=subprocess.STDOUT,check=True)
    ticket=json.loads(Path('fan-out/gym-handoff-worker.json').read_text())['ticket']
    wait_view(episode_id=ticket['episode_id']);p=Probe();p.menu(0)
    state=p.wait(lambda s:s.get('lease') is not None)
    assert state['episode_id']==ticket['episode_id'] and state['tick']==40
    assert state['lease']['actor_uuid']==ticket['actor_uuid']
    after=p.step(1);assert after['tick']==41
    old=json.loads(Path('fan-out/gym-handoff-ticket.json').read_text())
    refused=p.client.call(after,'Step',dict(expected_tick=41,n_ticks=1,actions=[]),old['old_env_session_id'])
    assert refused['code']=='CONTROL_CONFLICT'
    result=p.client.call(after,'Observe');assert result['observation']['tick']==41
    out.update(status='PASS',ticket=ticket,native=after,old_session=refused,
        events=p.client.call(after,'GetEvents'),world=result['observation'])
    wait(result['observation']);time.sleep(5)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    try:out['recording']=debug_recording.stop(name)
    except Exception as error:out.update(status='FAIL',recording_error=repr(error))
    destination.mkdir(parents=True,exist_ok=True)
    (destination/'game-evidence.json').write_text(json.dumps(out,indent=2))
    if p:
        try:
            if p.read().get('lease'):p.menu(1);p.wait(lambda s:not s.get('lease'))
        finally:p.close('uat-native-handoff')
    print('HANDOFF_FILM',name,out['status'],flush=True)
    assert out['status']=='PASS',out.get('error',out.get('recording_error'))
