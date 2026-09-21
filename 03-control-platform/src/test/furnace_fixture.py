from recipe_fixture import action

CASES=[('furnace','raw_iron','iron_ingot_from_smelting_raw_iron','iron_ingot',200),
       ('blast_furnace','raw_iron','iron_ingot_from_blasting_raw_iron','iron_ingot',100),
       ('smoker','beef','cooked_beef_from_smoking','cooked_beef',100)]


def screen(t):return t.actor('human_r')['player_screen']


def slot(t,index):
    return next((s['stack'] for s in screen(t)['slots'] if s['slot']==index),None)


def reset(t,kind='furnace',ingredient='raw_iron',opened=True):
    if t.leases:t.release_actors()
    stock=[dict(item_id='minecraft:'+item,count=n) for item,n in [(ingredient,2),('coal',1),('oak_log',1)]]
    t.call('Reset',dict(scene='gameplay',actors=[dict(key='r',species='human_r',x=.5,z=-12.5)],
        config=dict(initial_stock=stock,day_minutes=600,scene_blocks=[dict(block='minecraft:'+kind,x=0,y=64,z=-11)])))
    f=t.acquire('human_r')
    for item in stock:t.step(1,[dict(f,operation=dict(action_type='storage',args=dict(
        operation='withdraw',human_r_uuid=f['actor_uuid'],item=item)))])
    t.step(1,[dict(f,look=dict(yaw=0,pitch=36.8))])
    if opened:t.step(1,[action(t,f,'interact_block',x=0,y=64,z=-11,face='NORTH')])
    return f


def fuel(t,f):
    s=next(s['slot'] for s in screen(t)['slots'] if s['stack']['item_id']=='minecraft:coal')
    t.step(1,[action(t,f,'slot_click',slot=s,button=0,slot_action='QUICK_MOVE')])
