"""Restore pre-existing container data after overlays, including clean reload."""
import json,sys
from pathlib import Path
from automation_process import AutomationProcess
from mc_platform.instance_ports import require_port

label=sys.argv[1];folder=Path('fan-out/review-scene-undo-'+label);folder.mkdir(exist_ok=True)
require_port(Path.cwd(),25586,False)
p=AutomationProcess(folder,'scene_undo',['-Dmc.port=18443'],run_name='scene-undo-'+label)
props=p.run/'server.properties';props.write_text(props.read_text().replace('server-port=25566','server-port=25586'))
results={}
try:
    for phase in ('immediate','save','resume'):
        name=p.start(phase);result=p.wait(name);results[phase]=result
        assert result['status']=='PASS',result
        p.close();print('SCENE_CONTAINER_UNDO',phase,'PASS',flush=True)
    results['status']='PASS'
except Exception as e:results.update(status='FAIL',error=repr(e));raise
finally:p.close();(folder/'result.json').write_text(json.dumps(results,indent=2))
