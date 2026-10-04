from live_session import LiveWorld
from bug_scene_config import settings

t=LiveWorld('a','mc185-scene')
try:
    actors=[dict(key=k,species=k,x=x,z=18.5) for k,x in [('human_r',30.5),('human_s',33.5)]]
    t.call('Reset',dict(scene='gameplay',config=settings(),actors=actors))
    state=t.world
    assert state['effective_config']['world_region']==settings()['world_region']
    assert state['required_chunks']==state['ready_chunks']
    assert [3,3] in state['required_chunks']
    assert state['castle_template']['placement_origin']==[32,80,32]
    assert state['simulation_settings']==dict(play_tick_rate=30,random_tick_speed=0,
        world_border=dict(center_x=32,center_z=32,size=32))
    assert 1900<=state['castle_blocks']<=2100
    for actor in state['actors']:
        assert actor['position'][1]==80 and actor['max_health']==24
        assert {row['slot'] for row in actor['inventory']}=={0,40}
    box=dict(dimension_id='minecraft:overworld',xmin=31,xmax=32,ymin=73,ymax=81,zmin=19,zmax=20)
    records=t.call('GetRegionSnapshot',dict(region=box,fields=['blocks'],required_fields=['blocks']))['records']
    blocks=[r['state']['block_id'] for r in records if r['kind']=='block']
    assert blocks==['minecraft:air','minecraft:bedrock']+['minecraft:andesite']*5+['minecraft:air'],blocks
    lease=t.acquire('human_r')
    frame=dict(lease,operation=dict(action_type='player_interact',args=dict(operation_id='use_item',hand='OFF_HAND')))
    t.step(10,[frame]);human=t.actor('human_r')
    assert human['body']['active_hand']=='OFF_HAND' and human['body']['blocking']
    assert next(x for x in human['inventory'] if x['slot']==0)['stack']['item_id']=='minecraft:iron_sword'
    t.step(1,[dict(lease,operation=dict(action_type='player_interact',args=dict(operation_id='use_item',hand='BAD')))],code='CONFIG_INVALID')
    t.call('Reset');assert t.world['effective_config']['foundation']['top_y']==79
    assert all(a['position'][1]==80 and a['health']==24 for a in t.world['actors'])
    print('BUG_07_16_NATIVE_PASS')
finally:t.close()
