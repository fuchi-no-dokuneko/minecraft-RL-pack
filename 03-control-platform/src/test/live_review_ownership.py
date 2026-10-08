import asyncio,json,sys
from pathlib import Path
from uuid import uuid4
from automation_process import AutomationProcess
from link_hold_proxy import HoldProxy
from mc_contracts.client import Client
from mc_platform.instance_ports import require_port


async def run():
    name='ownership-native-'+sys.argv[1];folder=Path('fan-out')/name;folder.mkdir(exist_ok=True)
    for port in (25586,18445):require_port(Path.cwd(),port,False)
    p=AutomationProcess(folder,'event_failure',['-Dmc.port=18445'],run_name=name)
    props=p.run/'server.properties'
    props.write_text(props.read_text().replace('server-port=25566','server-port=25586'))
    proxy=HoldProxy();await proxy.start();client=Client();pending=None;result={}
    try:
        p.start('immediate');state=await asyncio.to_thread(p.wait,'event_failure-ready.json')
        world=await asyncio.to_thread(client.wait_world,state['world_uuid'],state['incarnation'])
        async def call(op,args,env='',key=None):
            return await asyncio.to_thread(client.call,world,op,args,env,key)
        env=(await call('AcquireEnvironment',dict(job_id=name,mode='TRAINING')))['env_session_id']
        proxy.gate.clear();key=str(uuid4())
        pending=asyncio.create_task(call('ReleaseEnvironment',dict(mode='PLAY'),env,key))
        await asyncio.wait_for(proxy.blocked.wait(),2)
        # Confirm the release request is in flight while its transport is held.
        status=await asyncio.to_thread(client.http.get,f"/api/operations/{world['world_uuid']}/{key}")
        assert status.json()['status']=='RUNNING',status.text
        step=dict(expected_tick=world['tick'],n_ticks=1,actions=[])
        rejected=await call('Step',step,env)
        assert rejected['code']=='BUSY',rejected
        proxy.gate.set();released=await pending
        assert released['code']=='OK' and released['observation']['mode']=='PLAY',released
        old=await call('Step',step,env)
        assert old['code']=='CONTROL_CONFLICT',old
        observed=await call('Observe',{})
        assert observed['observation']['mode']=='PLAY'
        result=dict(status='PASS',release_request=key,rejected=rejected,old_session=old,
            final_mode=observed['observation']['mode'])
        print('NATIVE_RELEASE_EXCLUDES_OLD_STEP_PASS',flush=True)
    except Exception as e:result.update(status='FAIL',error=repr(e));raise
    finally:
        proxy.gate.set()
        if pending:await asyncio.gather(pending,return_exceptions=True)
        await asyncio.to_thread(p.close);await proxy.close();client.close()
        (folder/'result.json').write_text(json.dumps(result,indent=2))

asyncio.run(run())
