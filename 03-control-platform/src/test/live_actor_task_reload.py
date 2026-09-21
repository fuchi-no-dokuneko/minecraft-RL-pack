import json
from pathlib import Path
from mc_platform.instances import InstanceManager
from live_session import LiveWorld

t=LiveWorld('a','actor-task-checkpoint-before');out={}
try:
    definition=dict(exploration=.02,success=10,stop_spec=dict(tick_limit=100,castle_success=False),
        environment=dict(actor_kind='human_r',scene='gameplay',step_ticks=1,
            observation_fields=['x','health','souls'],actions=[{},dict(operation=dict(
                action_type='drop_souls',args=dict(amount=1)))]))
    t.call('Reset',dict(scene='gameplay',actors=[dict(key='r',species='human_r',x=-8,z=-12,souls=5)],
        config=dict(pickup_species=[]),task_definition=definition))
    old=t.world.copy();out['before']=old;t.close();t=None
    manager=InstanceManager(Path.cwd());manager.stop('a');started=manager.start('a',25565,'full')
    print('ACTOR_TASK_RELOAD_STARTING',started['incarnation'],flush=True)
    t=LiveWorld('a','actor-task-checkpoint-after');out['after']=t.world.copy()
    assert t.world['incarnation']==old['incarnation']+1 and t.world['episode_id']==old['episode_id']
    assert t.world['task_definition']==old['task_definition']==definition
    frame=t.acquire('human_r');action=definition['environment']['actions'][1]
    t.step(1,[dict(frame,**action)])
    assert t.actor('human_r')['skills']['soul_balance']==4 and t.world['ground_souls']==1
    out.update(status='PASS',result=t.world.copy());print('NATIVE_SHARED_ACTOR_TASK_CHECKPOINT_PASS')
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    if t:t.close()
    Path('fan-out/actor-task-reload-result.json').write_text(json.dumps(out,indent=2))
