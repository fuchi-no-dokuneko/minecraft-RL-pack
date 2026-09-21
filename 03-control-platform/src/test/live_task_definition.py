import json
from pathlib import Path
from reset_probe import ResetProbe
from task_definition_cases import invalid,rewards

t=ResetProbe('a','task-definition-trace');out={'bounds':[]}
path=Path('fan-out/task-definition-result.json')
try:
    task=dict(exploration=.5,success=3,stop_spec=dict(tick_limit=7))
    for args in [dict(scene='castle_smoke',seed=11,task_definition=task),{},
                 dict(seed=12),dict(config=dict(day_minutes=20))]:
        t.call('Reset',args)
        assert t.world['task_definition']==task,t.world['task_definition']
        reply=t.step(10)
        assert reply['actual_ticks']==7 and reply['truncated'] and not reply['terminated']
        out['bounds'].append(reply)
    out['invalid']=invalid(t)
    t.call('Reset',dict(stop_spec={}))
    assert t.world['task_definition']==dict(task,stop_spec={})
    assert t.step(10)['actual_ticks']==10
    t.call('Reset',dict(scene='castle_smoke'))
    assert t.world['task_definition']==dict(exploration=.01,success=20,stop_spec={})
    out['rewards']=rewards(t)
    out.update(status='PASS',world_uuid=t.world['world_uuid'],incarnation=t.world['incarnation'])
    print('NATIVE_TASK_CONFIG_REWARD_STOP_RESET_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:path.write_text(json.dumps(out,indent=2));t.close()
