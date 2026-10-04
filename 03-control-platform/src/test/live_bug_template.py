from live_session import LiveWorld
from bug_scene_config import settings

t=LiveWorld('a','mc187-template')
try:
    config=settings()
    config['castle_template'].update(template_id='inline',blocks=[[0,0,0],[0,1,0]],
        entrance=[0,0,-3],center=[0,0,-2],material='minecraft:diamond_block')
    config['target_region'].update(zmin=30,zmax=31)
    t.call('Reset',dict(scene='gameplay',config=config,stop_spec=dict(castle_success=True,tick_limit=500),
        actors=[dict(key='witch',species='witch_r',x=32.5,z=29.5)]))
    assert t.world['castle_blocks']==2
    box=dict(dimension_id='minecraft:overworld',xmin=32,xmax=33,ymin=80,ymax=82,zmin=32,zmax=33)
    result=t.call('GetRegionSnapshot',dict(region=box,fields=['blocks'],required_fields=['blocks']))
    assert [r['state']['block_id'] for r in result['records'] if r['kind']=='block']==['minecraft:diamond_block']*2
    lease=t.acquire()
    result=t.step(20,[dict(lease,move=dict(world_dx=0,world_dz=1,jump=False,sprint=False,sneak=False))])
    assert result['terminated'] and result['end_reason']=='SUCCESS',result
    assert result['actual_ticks']<20 and 30<=t.actor()['position'][2]<31
    assert t.world['effective_config']['map_width']==1024
    print('BUG_07_INLINE_TEMPLATE_DYNAMIC_TARGET_PASS',result['actual_ticks'])
finally:t.close()
