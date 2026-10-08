"""Native entity failures and quarantined shutdown must retain terrain undo."""
import json,sys,time
from pathlib import Path
from uuid import uuid4
from automation_process import AutomationProcess
from mc_contracts.client import Client
from mc_platform.instance_ports import require_port

label,kind=sys.argv[1:];name='native-fault-'+label+'-'+kind
folder=Path('fan-out')/name;folder.mkdir(exist_ok=True)
require_port(Path.cwd(),25586,False)
p=AutomationProcess(folder,'event_failure',['-Dmc.port=18443','-Dmc.probe.fault_undo=true','-Dmc.probe.event_failure.kind='+kind],run_name=name)
props=p.run/'server.properties';props.write_text(props.read_text().replace('server-port=25566','server-port=25586'))
client=Client();results={};bad=p.run/'domain-events.jsonl'
try:
    p.start('immediate');state=p.wait('event_failure-ready.json')
    world=client.wait_world(state['world_uuid'],state['incarnation'])
    env=client.call(world,'AcquireEnvironment',dict(job_id=name,mode='TRAINING'))['env_session_id']
    reset=client.call(world,'Reset',dict(scene='gameplay'),env);assert reset['code']=='OK',reset
    world=reset['observation']
    assert client.call(world,'ReleaseEnvironment',dict(mode='FROZEN'),env)['code']=='OK'
    (p.run/'native-fault-prepare').touch()
    fixture=p.wait('native-fault-ready.json');assert fixture['status']=='PASS',fixture
    world=client.wait_world(state['world_uuid'],state['incarnation'])
    env=client.call(world,'AcquireEnvironment',dict(job_id=name,mode='TRAINING'))['env_session_id']
    (p.run/'event-failure-arm').touch();key=str(uuid4())
    operation='Step' if kind=='SOUL_PICKUP' else 'SetConfig'
    args=dict(expected_tick=0,n_ticks=1,actions=[]) if operation=='Step' else dict(hunger_enabled=False)
    reply=client.call(world,operation,args,env,key);results['reply']=reply
    print('NATIVE_FAULT_RESULT',json.dumps(reply),flush=True)
    assert p.process.poll() is None,'NATIVE_ENTITY_TICK_CRASHED_JVM'
    assert reply['code']=='OUTCOME_UNKNOWN' and reply.get('state_valid') is False,reply
    assert reply['sampling']=='discard' and reply['restart_required']
    assert client.call(world,operation,args,env,key)==reply
    time.sleep(.3);frozen=client.call(world,'Observe')
    assert frozen['observation']['tick']==reply['observation']['tick'] and not frozen['state_valid']
    bad.rmdir();p.close();(p.run/'event_failure-ready.json').unlink()
    p.start('resume');restored=p.wait('native-fault-restored.json');results['restored']=restored
    assert restored['status']=='PASS',restored
    results['status']='PASS';print('NATIVE_FAULT_QUARANTINE_UNDO_PASS',kind,flush=True)
except Exception as error:results.update(status='FAIL',error=repr(error));raise
finally:
    if bad.is_dir():bad.rmdir()
    p.close();client.close();(folder/'result.json').write_text(json.dumps(results,indent=2))
