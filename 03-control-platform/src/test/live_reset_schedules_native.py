"""Native regression: pristine chunks, dirty queues, saved queues and legacy data."""
import json,time
from pathlib import Path
from automation_process import AutomationProcess

out=Path('fan-out/reset-schedules-native');out.mkdir(exist_ok=True)
probe=AutomationProcess(out,probe='reset_schedules');results={}
try:
    for phase in ('immediate','save','resume'):
        name=probe.start(phase);deadline=time.monotonic()+240
        while not (probe.run/name).exists():
            failure=probe.run/'reset_schedules-result.json'
            if failure.exists():
                value=json.loads(failure.read_text())
                assert value.get('status')!='FAIL',value
            assert probe.process.poll() is None,('PROBE_EXIT',probe.process.returncode)
            assert time.monotonic()<deadline,('PROBE_TIMEOUT',phase)
            time.sleep(.25)
        result=probe.wait(name);results[phase]=result
        (out/(phase+'-result.json')).write_text(json.dumps(result,indent=2))
        if phase!='save':assert result['status']=='PASS',result
        else:assert result['baseline']
        probe.close();print('NATIVE_RESET_SCHEDULES',phase,'PASS',flush=True)
    results['status']='PASS'
except Exception as error:results.update(status='FAIL',error=repr(error));raise
finally:
    probe.close()
    Path('fan-out/reset-schedules-native-result.json').write_text(json.dumps(results,indent=2))
