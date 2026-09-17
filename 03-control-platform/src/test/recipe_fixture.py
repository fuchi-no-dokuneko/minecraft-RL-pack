def reset(t):
    stock=[dict(item_id=item,count=count) for item,count in [('minecraft:oak_log',3),
        ('minecraft:crossbow',1),('minecraft:tnt',1)]]
    t.call('Reset',dict(scene='gameplay',actors=[dict(key='r',species='human_r',x=.5,z=-12.5)],
        config=dict(initial_stock=stock,day_minutes=600)))
    frame=t.acquire('human_r')
    for item in stock:
        t.step(1,[dict(frame,operation=dict(action_type='storage',args=dict(
            operation='withdraw',human_r_uuid=frame['actor_uuid'],item=item)))])
    return frame


def action(t,frame,operation_id,**args):
    return dict(frame,operation=dict(action_type='player_interact',args=dict(
        operation_id=operation_id,sync_id=t.actor('human_r')['player_screen']['sync_id'],**args)))


def recipes(t):return {r['recipe_id']:r for r in t.actor('human_r')['player_screen']['recipes']}


def take(t,frame):
    t.step(1,[action(t,frame,'slot_click',slot=0,button=0,slot_action='QUICK_MOVE')])


def count(t,item):
    return sum(s['stack']['count'] for s in t.actor('human_r')['inventory'] if s['stack']['item_id']==item)
