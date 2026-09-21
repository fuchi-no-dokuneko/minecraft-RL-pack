import json
from pathlib import Path
from checkpoint_probe import CheckpointProbe

t=CheckpointProbe('b','task-reload-trace');out={}
path=Path('fan-out/task-reload-result.json')
try:
    task=dict(exploration=.5,success=3,stop_spec=dict(tick_limit=37))
    t.call('Reset',dict(scene='castle_smoke',seed=11,task_definition=task))
    frame=t.acquire();frame['move']=dict(world_dx=0,world_dz=1)
    first=t.step(10,[frame]);assert first['reward']==.5*first['new_cells']
    before=t.world.copy();t=t.restart('task-reload-after-trace')
    assert t.world['episode_id']==before['episode_id'] and t.world['tick']==10
    assert t.world['task_definition']==task
    frame=t.acquire();frame['move']=dict(world_dx=0,world_dz=1)
    second=t.step(10,[frame]);assert second['reward']==.5*second['new_cells'] and second['new_cells']>0
    t.call('Reset');assert t.world['task_definition']==task
    ended=t.step(100);assert ended['actual_ticks']==37 and ended['truncated']
    out.update(status='PASS',before=before,after=t.world,first=first,second=second,ended=ended)
    print('NATIVE_TASK_RELOAD_REWARD_STOP_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:path.write_text(json.dumps(out,indent=2));t.close()
