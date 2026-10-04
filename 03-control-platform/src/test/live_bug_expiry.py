import json
import signal
import time
from pathlib import Path
from mc_contracts.client import Client
from mc_contracts.process import owned

client=Client();rows=[];paused=None
try:
    worlds={}
    for name in ['a','b']:
        spec=json.loads(Path(f'02-minecraft-runtime/data/{name}/instance.json').read_text())
        w=client.wait_world(spec['world_uuid'],spec['incarnation'],180)
        lease=client.call(w,'AcquireEnvironment',dict(job_id='expiry-test',mode='TRAINING'))
        assert lease['code']=='OK';w.update(lease['observation']);env=lease['env_session_id']
        result=client.call(w,'Reset',dict(scene='castle_smoke'),env);assert result['code']=='OK'
        w.update(result['observation']);actor=w['actors'][0]['actor_uuid']
        result=client.call(w,'AcquireActor',dict(actor_uuid=actor,controller_id='expiry-test'),env)
        assert result['code']=='OK';w.update(result['observation']);worlds[name]=(w,env,actor)
    paused=owned(Path('02-minecraft-runtime/data/a/instance.json'));assert paused
    paused.send_signal(signal.SIGSTOP)
    time.sleep(6)
    w,env,actor=worlds['b']
    result=client.call(w,'Observe');rows.append(result)
    assert result['code']=='OK' and not result['observation']['actors'][0]['actor_session_id']
    lease=client.call(w,'AcquireEnvironment',dict(job_id='recovered-b',mode='TRAINING'));assert lease['code']=='OK'
    result=client.call(w,'AcquireActor',dict(actor_uuid=actor,controller_id='recovered-b'),lease['env_session_id'])
    assert result['code']=='OK';rows.append(result)
    client.call(w,'ReleaseActor',dict(actor_uuid=actor,actor_session_id=result['actor_session_id'],next_mode='EXTERNAL_WAIT'),lease['env_session_id'])
    client.call(w,'ReleaseEnvironment',dict(mode='FROZEN'),lease['env_session_id'])
    Path('fan-out/mc186-expiry-result.json').write_text(json.dumps(dict(status='PASS',rows=rows),indent=2))
    print('BUG_04_NATIVE_WORLD_ISOLATION_PASS')
finally:
    if paused and paused.is_running():paused.send_signal(signal.SIGCONT)
    client.close()
