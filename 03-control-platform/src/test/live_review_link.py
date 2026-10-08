import asyncio,json,sys
from pathlib import Path
from automation_process import AutomationProcess
from link_drop_proxy import DropProxy
from link_native_case import exercise
from live_session import LiveWorld
from mc_contracts.client import Client
from mc_platform.instance_ports import require_port


async def run():
    label=sys.argv[1];folder=Path('fan-out/review-link-'+label);folder.mkdir(exist_ok=True)
    for port in (25586,18445):require_port(Path.cwd(),port,False)
    p=AutomationProcess(folder,'event_failure',['-Dmc.port=18445'],run_name='link-stall-'+label)
    props=p.run/'server.properties';props.write_text(props.read_text().replace('server-port=25566','server-port=25586'))
    (p.run/'event_failure-ready.json').unlink(missing_ok=True)
    proxy=DropProxy();await proxy.start();client=Client();other=None;result={}
    try:
        p.start('immediate');state=await asyncio.to_thread(p.wait,'event_failure-ready.json')
        other=await asyncio.to_thread(LiveWorld,'a','link-other-world')
        result=await exercise(client,state,proxy,other)
        print('NATIVE_WORLD_LINK_STALL_RECOVERY_PASS',json.dumps(result),flush=True)
    except Exception as e:result.update(status='FAIL',error=repr(e));raise
    finally:
        if other:await asyncio.to_thread(other.close)
        await asyncio.to_thread(p.close);await proxy.close();client.close()
        (folder/'result.json').write_text(json.dumps(result,indent=2))

asyncio.run(run())
