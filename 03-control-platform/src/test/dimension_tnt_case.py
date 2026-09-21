import math

def prepare(t):
    frame=t.prepare();gun=dict(item_id='mc:tnt_cannon',count=1)
    t.call('Reset',dict(config=dict(initial_stock=[gun],tnt_speed_blocks_per_tick=.1,
        tnt_break_blocks=False,tnt_damage_scale=0)))
    t.step(1,[dict(frame,operation=dict(action_type='storage',args=dict(
        operation='withdraw',human_r_uuid=frame['actor_uuid'],item=gun)))])
    t.step(100,[frame]);before=t.actor('human_r')['position']
    assert t.actor('human_r')['dimension_id']=='minecraft:the_nether'
    t.step(10,[dict(frame,move=dict(world_dx=0,world_dz=1))])
    assert math.dist(before,t.actor('human_r')['position'])>.6
    t.step(1,[dict(frame,look=dict(yaw=0,pitch=90),
        operation=dict(action_type='fire_tnt',args={}))])
    return frame

def entities(t,dimension,position):
    x,y,z=map(math.floor,position)
    region=dict(dimension_id=dimension,xmin=x-2,ymin=max(0,y-3),zmin=z-2,
        xmax=x+3,ymax=y+4,zmax=z+3)
    page=t.call('GetRegionSnapshot',dict(region=region,fields=['items'],required_fields=['items']))
    assert page['next_cursor'] is None
    return [r for r in page['records'] if r.get('entity_type')=='minecraft:tnt']
