def preconditions(t):
    t.call('Reset');before=t.world.copy();result=[]
    for limit in (0,-1,1.5,'7',True,9223372036854775808):
        reply=t.call('Reset',dict(stop_spec=dict(tick_limit=limit)),code='CONFIG_INVALID')
        assert reply['actual_ticks']==0 and t.world['episode_id']==before['episode_id']
        result.append(dict(input=limit,result=reply))
    actor=t.actor()['actor_uuid']
    t.call('Reset',dict(stop_spec=dict(castle_success=False,actor_uuid=actor,tick_limit=7)))
    episode=t.world['episode_id']
    layout=[dict(key='witch_r',species='witch_r',x=.5,z=-14.5,dead=True)]
    reply=t.call('Reset',dict(actors=layout),code='SCENE_START_TERMINAL')
    assert reply['actual_ticks']==0 and t.world['episode_id']==episode
    result.append(dict(input=layout,result=reply))
    layout[0].update(dead=False,z=.5)
    t.call('Reset',dict(actors=layout));t.call('Reset')
    reply=t.step(10)
    assert reply['actual_ticks']==7 and reply['end_reason']=='TIME_LIMIT'
    result.append(dict(input='retained_castle_disabled_at_center',result=reply))
    reply=t.call('Reset',dict(stop_spec={}),code='SCENE_START_TERMINAL')
    assert reply['actual_ticks']==0
    t.call('Reset',dict(scene='castle_smoke',stop_spec=dict(tick_limit=13)))
    return result
