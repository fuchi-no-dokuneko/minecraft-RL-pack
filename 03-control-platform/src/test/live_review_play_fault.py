"""PLAY faults must reach Registry without a command revealing quarantine."""
import json,sys,time
from pathlib import Path
from automation_process import AutomationProcess
from mc_contracts.client import Client
from mc_platform.instance_ports import require_port

label=sys.argv[1];name='play-fault-'+label
folder=Path('fan-out')/name;folder.mkdir(exist_ok=True)
require_port(Path.cwd(),25586,False)
p=AutomationProcess(folder,'event_failure',['-Dmc.port=18443',
    '-Dmc.probe.event_failure.kind=SOUL_PICKUP'],run_name=name)
props=p.run/'server.properties'
props.write_text(props.read_text().replace('server-port=25566','server-port=25586'))
client=Client();result={};bad=p.run/'domain-events.jsonl'
try:
    p.start('immediate');state=p.wait('event_failure-ready.json')
    world=client.wait_world(state['world_uuid'],state['incarnation'])
    env=client.call(world,'AcquireEnvironment',dict(job_id=name,mode='TRAINING'))['env_session_id']
    reset=client.call(world,'Reset',dict(scene='gameplay'),env)
    assert reset['code']=='OK',reset
    world=reset['observation']
    assert client.call(world,'ReleaseEnvironment',dict(mode='FROZEN'),env)['code']=='OK'
    (p.run/'native-fault-prepare').touch()
    assert p.wait('native-fault-ready.json')['status']=='PASS'
    env=client.call(world,'AcquireEnvironment',dict(job_id=name,mode='TRAINING'))['env_session_id']
    (p.run/'event-failure-arm').touch()
    released=client.call(world,'ReleaseEnvironment',dict(mode='PLAY'),env)
    assert released['code']=='OK',released
    p.wait('event-failure-mutated.json')
    deadline=time.monotonic()+8
    while True:
        current=next(w for w in client.worlds() if w['world_uuid']==world['world_uuid'])
        result['registry']={k:current.get(k) for k in ('world_uuid','incarnation','episode_id',
            'tick','ready','mode','state_valid','fault','episode_status','connected')}
        assert p.process.poll() is None,'JVM exited'
        if current.get('episode_status')=='ABORTED':break
        if time.monotonic()>=deadline:raise AssertionError(result)
        time.sleep(.2)
    assert not current['ready'] and current['state_valid'] is False
    assert current['mode']=='FROZEN' and current['connected']
    assert current['fault']=='WORLD_MUTATION_FAILED'
    result['status']='PASS';print('AUTONOMOUS_PLAY_FAULT_NOTIFICATION_PASS',flush=True)
except Exception as error:result.update(status='FAIL',error=repr(error));raise
finally:
    if bad.is_dir():bad.rmdir()
    p.close();client.close()
    (folder/'result.json').write_text(json.dumps(result,indent=2))
