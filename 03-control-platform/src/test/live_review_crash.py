"""Native disk-save, SIGKILL, and unclean recovery across two dimensions."""
import json,sys
from pathlib import Path
from automation_process import AutomationProcess
from mc_platform.instance_ports import require_port

label=sys.argv[1] if len(sys.argv)>1 else 'before'
folder=Path('fan-out/review-crash-'+label);folder.mkdir(exist_ok=True)
require_port(Path.cwd(),25586,False)
probe=AutomationProcess(folder,probe='crash_undo',properties=['-Dmc.port=18443'],run_name='crash-undo-'+label)
props=probe.run/'server.properties'
props.write_text(props.read_text().replace('server-port=25566','server-port=25586'))
results={}
try:
    for phase in ('save','mutate','resume','reset'):
        name=probe.start(phase);result=probe.wait(name)
        results[phase]=result
        assert result['status']=='PASS',result
        if phase in ('mutate','resume'):
            if phase=='mutate':assert result['persisted']
            probe.process.kill();assert probe.process.wait(20)==-9
        probe.close();print('CRASH_UNDO',phase,'PASS',flush=True)
    results['status']='PASS'
except Exception as error:results.update(status='FAIL',error=repr(error));raise
finally:
    probe.close();(folder/'result.json').write_text(json.dumps(results,indent=2))
