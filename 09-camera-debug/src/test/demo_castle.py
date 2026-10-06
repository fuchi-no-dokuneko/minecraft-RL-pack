"""Native castle, material replacement, exact ticks and visible reward."""
from demo_capture import Demo

t=Demo('castle')
try:
    t.call('Reset',dict(scene='castle_smoke',seed=11))
    assert 1900<=t.world['castle_blocks']<=2100
    t.view((-7,94,-15.5),(-7,65,0),fov=65)
    t.begin();t.mark('Castle baseline: six-layer foundation and structure',4)
    t.call('ReplaceMaterials',dict(mapping={'minecraft:stone_bricks':'minecraft:deepslate_tiles'}))
    t.mark('Same structure with deepslate',3)
    t.call('ReplaceMaterials',dict(mapping={'minecraft:deepslate_tiles':'minecraft:oak_planks'}))
    t.mark('Same structure with oak',3)
    t.call('Reset',dict(scene='castle_smoke',seed=11))
    a=t.actor();x,y,z=a['position'];t.view((x-1.2,y+3,z-3),(x-1.2,y+1,z+1),fov=65)
    t.mark('Reset restores baseline; FROZEN tick zero',5)
    before=t.world.copy();t.call('Observe')
    assert t.world['tick']==before['tick']==0 and t.world['actors']==before['actors']
    for ticks in [1,10,100]:
        previous=t.world['tick'];reply=t.step(ticks)
        assert reply['actual_ticks']==ticks and t.world['tick']==previous+ticks
        t.mark('Exact Step '+str(ticks),2)
    f=t.acquire();result=t.step(10,[dict(f,move=dict(world_dx=1,world_dz=0))])
    t.mark('Move: real position and accumulated reward',4)
    assert result['reward']==sum(result['reward_terms'].values())
finally:t.finish()
