import json,math

def prepare(t,pickup=(),home=(-10.5,-12.5)):
    frame=t.prepare()
    t.call('Reset',dict(actors=[dict(key='traveler',species='human_r',x=3.5,z=-12.5,souls=5),
        dict(key='home',species='human_s',x=home[0],z=home[1])],config=dict(pickup_species=list(pickup))))
    t.step(100,[frame]);actor=t.actor('human_r');assert actor['dimension_id']=='minecraft:the_nether'
    before=actor['position']
    t.step(10,[dict(frame,move=dict(world_dx=0,world_dz=1))]);actor=t.actor('human_r')
    assert math.dist(before,actor['position'])>.6,'MOVE_AWAY_FROM_PORTAL_BLOCKED'
    return frame,actor

def orbs(t,dimension,position):
    x,y,z=map(math.floor,position)
    region=dict(dimension_id=dimension,xmin=x-2,ymin=max(0,y-2),zmin=z-2,xmax=x+3,ymax=y+4,zmax=z+3)
    page=t.call('GetRegionSnapshot',dict(region=region,fields=['items'],required_fields=['items']))
    assert page['next_cursor'] is None
    return [r for r in page['records'] if 'soul_count' in r or 'mc_soul' in json.dumps(r.get('nbt',{}).get('Tags',[]))]
