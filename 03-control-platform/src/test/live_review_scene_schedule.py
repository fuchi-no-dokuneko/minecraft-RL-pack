"""Baseline schedules and block events survive overlays and clean reload."""
import json,sys
from pathlib import Path
from automation_process import AutomationProcess
from mc_platform.instance_ports import require_port

label=sys.argv[1];folder=Path('fan-out/review-scene-schedule-'+label);folder.mkdir(exist_ok=True)
require_port(Path.cwd(),25566,False)
p=AutomationProcess(folder,'scene_schedule',['-Dmc.port=18443'],run_name='scene-schedule-'+label)
results={}
try:
    for phase in ('immediate','save','resume'):
        result=p.wait(p.start(phase));results[phase]=result
        assert result['status']=='PASS',result
        p.close();print('SCENE_SCHEDULE_UNDO',phase,'PASS',flush=True)
    results['status']='PASS'
except Exception as e:results.update(status='FAIL',error=repr(e));raise
finally:p.close();(folder/'result.json').write_text(json.dumps(results,indent=2))
