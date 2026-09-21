import json
from pathlib import Path
from live_session import LiveWorld
from revive_parity_case import options,summarize,native_template


out=dict(cases=[]);t=None
try:
    for blocked in (True,False):
        t=LiveWorld('b','program-revive-parity-'+str(blocked))
        t.call('Reset',dict(scene='gameplay',seed=11,**options(blocked),
            task_definition=dict(stop_spec=dict(castle_success=False,tick_limit=2000))))
        frame=t.acquire()
        if blocked:t.acquire('human_r')
        before=t.world.copy();t.step(21,[dict(frame,**native_template())])
        events=t.call('GetEvents')['events']
        out['cases'].append(dict(summary=summarize(before,t.world,events,blocked),
            before=before,after=t.world.copy(),events=events))
        t.close();t=None
    out['status']='PASS';print('PROGRAM_REVIVE_BLOCKED_AND_CLEAR_PARITY_PASS')
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    if t:t.close()
    Path('fan-out/program-revive-parity-result.json').write_text(json.dumps(out,indent=2))
