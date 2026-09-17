def reset(t,wide=False):
    boat=dict(item_id='minecraft:oak_boat',count=1)
    water=[dict(block='minecraft:water',x=x,y=63,z=z) for x in (range(-13,13) if wide else range(1,6)) for z in (range(-15,-9) if wide else range(-14,-10))]
    t.call('Reset',dict(scene='gameplay',actors=[dict(key='r',species='human_r',x=-14.5 if wide else .5,z=-12.5,yaw=270,pitch=30),
        dict(key='s',species='human_s',x=14 if wide else 12,z=-12.5)],config=dict(initial_stock=[boat,dict(item_id='minecraft:iron_sword',count=1)],scene_blocks=water)))
    f=t.acquire('human_r')
    t.step(1,[dict(f,operation=dict(action_type='storage',args=dict(operation='withdraw',human_r_uuid=f['actor_uuid'],item=boat)))])
    t.step(1,[act(f,'use_item')])
    entity=next(e for e in t.entities() if e.get('entity_type')=='minecraft:boat')
    return f,entity


def act(frame,operation_id,**args):
    return dict(frame,operation=dict(action_type='player_interact',args=dict(operation_id=operation_id,**args)))
