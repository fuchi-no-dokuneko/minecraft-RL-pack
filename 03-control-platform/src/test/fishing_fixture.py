from boat_fixture import act


def reset(t):
    rod=dict(item_id='minecraft:fishing_rod',count=1)
    water=[dict(block='minecraft:water',x=x,y=y,z=z) for x in range(1,15) for z in range(-15,-7) for y in range(61,64)]
    t.call('Reset',dict(scene='gameplay',actors=[dict(key='r',species='human_r',x=.5,z=-11.5,yaw=270,pitch=0)],
        config=dict(initial_stock=[rod],scene_blocks=water)))
    t.call('SetConfig',dict(mode='SPRINT'));f=t.acquire('human_r')
    t.step(1,[dict(f,operation=dict(action_type='storage',args=dict(operation='withdraw',human_r_uuid=f['actor_uuid'],item=rod)))])
    return f


def cast(t,f):return t.step(1,[act(f,'use_item')])


def fish(t):return t.actor('human_r')['body'].get('fishing')


def inventory(t):return [s['stack'] for s in t.actor('human_r')['inventory']]
