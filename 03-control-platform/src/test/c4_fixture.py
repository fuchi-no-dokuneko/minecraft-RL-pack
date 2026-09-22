import copy
from reset_baseline_case import BLOCKS,capture

GUN=dict(item_id='mc:tnt_cannon',count=1)
TABLE=dict(item_id='minecraft:crafting_table',count=1)


def setup(t):
    cage=[dict(x=x,y=y,z=z,block='minecraft:glass') for x in (2,3,4)
        for z in range(-10,-5) for y in range(64,68) if x!=3 or z in (-10,-6)]
    actors=[dict(key='birth',species='human_r',x=-4.5,z=-12.5,souls=100),
        dict(key='buyer',species='human_r',x=5.5,z=-12.5,souls=100),
        dict(key='fighter',species='human_r',x=3.5,z=-8.5),
        dict(key='patrol',species='human_s',x=-14,z=14),
        dict(key='witch',species='witch_r',x=-12,z=-14),
        dict(key='zombie',species='zombie_r',x=3.5,z=-7.5)]
    t.call('Reset',dict(scene='gameplay',seed=11,actors=actors,config=dict(
        initial_stock=[GUN,TABLE],initial_potions=1,pickup_species=[],scene_blocks=BLOCKS[:2]+cage,
        species_attributes=dict(witch_r=dict(max_health=200)),
        day_minutes=.1,night_minutes=[1,2],revive_cd_ticks=20,tnt_break_blocks=False)))


def baseline(t):
    result=capture(t)
    result['advancements']={a['actor_uuid']:{key:t.query(a['actor_uuid'],key) for key in
        ('minecraft:story/root','mc:soul_trade')} for a in t.world['actors'] if a['species'].startswith('human_')}
    return copy.deepcopy(result)


def op(frame,kind,**args):return dict(frame,operation=dict(action_type=kind,args=args))
