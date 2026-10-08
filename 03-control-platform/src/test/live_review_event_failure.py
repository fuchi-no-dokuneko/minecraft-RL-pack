"""A real append failure must quarantine both command and tick mutations."""
import json,sys,time
from pathlib import Path
from uuid import uuid4
from automation_process import AutomationProcess
from mc_contracts.client import Client
from mc_platform.instance_ports import require_port

label,kind=sys.argv[1:];folder=Path('fan-out/event-failure-'+label+'-'+kind);folder.mkdir(exist_ok=True)
require_port(Path.cwd(),25586,False)
p=AutomationProcess(folder,'event_failure',['-Dmc.port=18443','-Dmc.probe.event_failure.kind='+kind],run_name='event-failure-'+label+'-'+kind)
props=p.run/'server.properties';props.write_text(props.read_text().replace('server-port=25566','server-port=25586'))
client=Client();results={};bad=p.run/'domain-events.jsonl'
try:
    p.start('immediate');state=p.wait('event_failure-ready.json')
    world=client.wait_world(state['world_uuid'],state['incarnation'])
    env=client.call(world,'AcquireEnvironment',dict(job_id='event-fault',mode='TRAINING'))['env_session_id']
    reset=client.call(world,'Reset',dict(scene='gameplay',config=dict(initial_potions=1)),env)
    assert reset['code']=='OK',reset
    world=reset['observation'];operation='SetConfig';args=dict(hunger_enabled=False)
    assert client.call(world,'ReplaceMaterials',dict(mapping=[]),env)['code']=='CONFIG_INVALID'
    if kind=='POTION_THROW':
        actor=next(a for a in world['actors'] if a['species']=='witch_r')
        lease=client.call(world,'AcquireActor',dict(actor_uuid=actor['actor_uuid'],controller_id='probe'),env)['actor_session_id']
        frame=dict(actor_uuid=actor['actor_uuid'],actor_session_id=lease,operation=dict(action_type='cast_potion',args=dict(potion_kind='COMMAND',launch_direction=dict(x=0,y=1,z=0))))
        operation='Step';args=dict(expected_tick=world['tick'],n_ticks=1,actions=[frame])
    (p.run/'event-failure-arm').touch();key=str(uuid4())
    reply=client.call(world,operation,args,env,key);results['reply']=reply
    print('EVENT_FAILURE_ACTUAL',json.dumps(reply),flush=True)
    assert reply['code']=='OUTCOME_UNKNOWN' and reply['sampling']=='discard',reply
    assert reply['restart_required'] and not reply['state_valid']
    assert p.process.poll() is None,'JVM crashed instead of quarantine'
    assert client.call(world,operation,args,env,key)==reply
    current=next(w for w in client.worlds() if w['world_uuid']==world['world_uuid'])
    assert not current['ready'] and current['episode_status']=='ABORTED'
    from event_fault_recovery import verify
    verify(p,client,kind,results)
    results['status']='PASS';print('EVENT_WRITE_FAILURE_QUARANTINE_PASS',kind,flush=True)
except Exception as e:results.update(status='FAIL',error=repr(e));raise
finally:
    if bad.is_dir():bad.rmdir()
    p.close();client.close();(folder/'result.json').write_text(json.dumps(results,indent=2))
