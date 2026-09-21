def invalid(t):
    before=t.world.copy();cases=[]
    for value in [dict(exploration='1'),dict(success=True),dict(extra=1),
                  dict(stop_spec=dict(tick_limit=1.5)),dict(stop_spec=dict(actor_uuid='bad'))]:
        reply=t.call('Reset',dict(task_definition=value),code='CONFIG_INVALID')
        assert reply['actual_ticks']==0
        t.call('Observe')
        assert (t.world['episode_id'],t.world['tick'])==(before['episode_id'],before['tick'])
        assert t.world['task_definition']==before['task_definition']
        cases.append(dict(input=value,result=reply))
    reply=t.call('Reset',dict(task_definition=dict(stop_spec=dict(tick_limit=7)),
        stop_spec=dict(tick_limit=8)),code='CONFIG_INVALID')
    cases.append(dict(input='conflicting_stop_specs',result=reply))
    return cases


def rewards(t):
    t.call('Reset',dict(scene='castle_smoke',task_definition=dict(exploration=.5,success=3)))
    frame=t.acquire();frame['move']=dict(world_dx=0,world_dz=1)
    moved=t.step(30,[frame]);assert moved['new_cells']>0,moved
    assert moved['reward_terms']['exploration']==.5*moved['new_cells']
    t.step(20)
    neutral=t.step(10);assert neutral['new_cells']==0 and neutral['reward']==0,neutral
    t.release_actors()
    from castle_goal_fixture import setup,push
    frame=setup(t,'witch_r')
    t.call('Reset',dict(task_definition=dict(exploration=.5,success=3,
        stop_spec=dict(castle_success=True,tick_limit=100))))
    won=t.step(10,[push(frame)])
    if not won['terminated']:won=t.step(90)
    assert won['end_reason']=='SUCCESS' and won['reward_terms']['success']==3,won
    repeat=t.step(1,code='EPISODE_FINISHED')
    t.release_actors()
    return dict(moved=moved,neutral=neutral,success=won,after_terminal=repeat)
