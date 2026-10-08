"""Final Reset write failure must quarantine, then recover on process restart."""
import json,sys,time
from pathlib import Path
from uuid import uuid4
from automation_process import AutomationProcess
from mc_contracts.client import Client
from mc_platform.instance_ports import require_port

label=sys.argv[1];folder=Path('fan-out/review-reset-failure-'+label);folder.mkdir(exist_ok=True)
require_port(Path.cwd(),25586,False)
p=AutomationProcess(folder,'reset_failure',['-Dmc.port=18443'],run_name='reset-failure-'+label)
props=p.run/'server.properties';props.write_text(props.read_text().replace('server-port=25566','server-port=25586'))
client=Client();result={};block=p.run/'world/data/mc_reset_undo.nbt.tmp'
try:
    (p.run/'reset_failure-ready.json').unlink(missing_ok=True)
    p.start('immediate');initial=p.wait('reset_failure-ready.json')
    world=client.wait_world(initial['world_uuid'],initial['incarnation'])
    lease=client.call(world,'AcquireEnvironment',dict(job_id='reset-fault',mode='TRAINING'))['env_session_id']
    key=str(uuid4());args=dict(config=dict(drop_count=9))
    reply=client.call(world,'Reset',args,lease,key);result['failure']=reply
    print('RESET_FAILURE_ACTUAL',json.dumps(reply),flush=True)
    assert reply['code']=='OUTCOME_UNKNOWN' and reply['sampling']=='discard',reply
    assert reply['restart_required'] and not reply['state_valid'],reply
    time.sleep(2)
    current=next(w for w in client.worlds() if w['world_uuid']==world['world_uuid'])
    assert not current['ready'] and current['episode_status']=='ABORTED',current
    denied=client.call(current,'Observe');assert denied['code']=='WORLD_UNAVAILABLE',denied
    result['retry']=client.call(world,'Reset',args,lease,key);assert result['retry']==reply
    p.process.kill();assert p.process.wait(20)==-9;p.close();block.rmdir()
    (p.run/'reset_failure-ready.json').unlink()
    p.start('resume');restored=p.wait('reset_failure-ready.json');result['restored']=restored
    assert restored['ready'] and restored['tick']==0 and restored['load_kind']=='UNCLEAN_RESET'
    assert restored['effective_config']['drop_count']==initial['effective_config']['drop_count']
    result['status']='PASS';print('RESET_WRITE_FAILURE_QUARANTINE_RESTART_PASS',flush=True)
except Exception as e:result.update(status='FAIL',error=repr(e));raise
finally:
    if block.is_dir():block.rmdir()
    p.close();client.close();(folder/'result.json').write_text(json.dumps(result,indent=2))
