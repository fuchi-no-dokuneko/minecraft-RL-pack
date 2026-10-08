"""A real incompatible Fabric Driver must never enter the world Registry."""
import json,sys,time
from pathlib import Path
from automation_process import AutomationProcess
from mc_contracts.client import Client
from mc_contracts.protocol import identity
from mc_platform.instance_ports import require_port

label=sys.argv[1];name='protocol-native-'+label
folder=Path('fan-out')/name;folder.mkdir(exist_ok=True)
require_port(Path.cwd(),25586,False)
p=AutomationProcess(folder,'event_failure',['-Dmc.port=18443',
    '-Dmc.probe.protocol_mismatch=true'],run_name=name)
props=p.run/'server.properties'
props.write_text(props.read_text().replace('server-port=25566','server-port=25586'))
client=Client();result={}
try:
    p.start('immediate');state=p.wait('event_failure-ready.json')
    deadline=time.monotonic()+15
    while 'PROTOCOL_MISMATCH' not in (folder/'immediate.log').read_text(errors='replace'):
        assert p.process.poll() is None
        assert time.monotonic()<deadline,'No incompatible-registration rejection'
        time.sleep(.2)
    assert not any(w['world_uuid']==state['world_uuid'] for w in client.worlds())
    result['rejected']=dict(world_uuid=state['world_uuid'],version=999,registered=False)
    p.close();p.properties.remove('-Dmc.probe.protocol_mismatch=true')
    (p.run/'event_failure-ready.json').unlink()
    p.start('resume');state=p.wait('event_failure-ready.json')
    world=client.wait_world(state['world_uuid'],state['incarnation'])
    assert world['ready'] and world['contract']==identity()
    result['accepted']={k:world[k] for k in ('world_uuid','incarnation','contract','ready')}
    result['status']='PASS';print('NATIVE_PROTOCOL_REJECTION_AND_COMPATIBLE_RESTART_PASS',flush=True)
except Exception as error:result.update(status='FAIL',error=repr(error));raise
finally:
    p.close();client.close();(folder/'result.json').write_text(json.dumps(result,indent=2))
