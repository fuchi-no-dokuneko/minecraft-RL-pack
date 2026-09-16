from live_session import LiveWorld

t=LiveWorld('b','container-identity-native')
try:
    t.call('Reset',dict(scene='gameplay',actors=[dict(key='r',species='human_r',x=.5,z=-12.5)],
        config=dict(scene_blocks=[dict(block='minecraft:chest',x=0,y=64,z=-11)])))
    frame=t.acquire('human_r')
    def operation(name,**args):return dict(frame,operation=dict(action_type='player_interact',args=dict(operation_id=name,**args)))
    t.step(1,[operation('interact_block',x=0,y=64,z=-11,face='NORTH')])
    screen=t.actor('human_r')['player_screen'];assert screen['sync_id']!=0
    old=screen['sync_id'];assert screen['type']=='minecraft:generic_9x3'
    t.step(1,[operation('close_container')]);before=t.world['tick'];inventory=t.actor('human_r')['inventory']
    rejected=t.step(1,[operation('slot_click',sync_id=old,slot=0,button=0,slot_action='PICKUP')],code='STALE_SCREEN')
    assert rejected['actual_ticks']==0
    t.call('Observe');assert t.world['tick']==before and t.actor('human_r')['inventory']==inventory
    print('NATIVE_STALE_CONTAINER_REJECTED_WITHOUT_STEP')
finally:t.close()
