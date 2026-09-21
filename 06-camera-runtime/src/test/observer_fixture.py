import copy
from gameplay_probe import cell
from system_compare import canonical


def fixture():
    region=dict(dimension_id='minecraft:overworld',xmin=8,xmax=16,ymin=64,ymax=70,zmin=8,zmax=16)
    actors=[dict(key='w',species='witch_r',x=.5,z=-12.5),
        dict(key='h',species='human_r',x=-4.5,z=-12.5),
        dict(key='s',species='human_s',x=-10.5,z=-12.5),
        dict(key='z',species='zombie_r',x=12.5,z=-12.5,dead=True)]
    config=dict(day_minutes=.05,night_minutes=[.1,.2],refill_minutes=.1,revive_cd_ticks=20,
        initial_potions=1,pickup_species=[],scene_blocks=cell(12,-13),
        species_attributes=dict(witch_r=dict(max_health=200)),
        global_spawn_rate=dict(zombie_r=60),world_cap=dict(zombie_r=5),
        spawn_regions=[dict(region_id='observer',region=region,priority=0,
            multipliers=dict(zombie_r=1),cap=dict(zombie_r=5))])
    return dict(scene='gameplay',seed=11,actors=actors,config=config)


def facts(world):
    row={k:copy.deepcopy(world[k]) for k in ('tick','day_cycle','deaths','ground_souls',
        'spawn','visited_cells','damage_ledger','required_chunks','ready_chunks','weather')}
    fields=('actor_uuid','species','life_index','life_state','controller','position','velocity',
        'health','max_health','skills','inventory','food','exhaustion','simulation_updates',
        'entity_age','yaw','pitch','attributes','limb_animation')
    row['actors']=[{k:copy.deepcopy(a[k]) for k in fields if k in a}
        for a in sorted(world['actors'],key=lambda a:a['actor_uuid'])]
    return canonical(row)


def normalize(value):
    if isinstance(value,dict):
        return {k:normalize(v) for k,v in value.items() if k not in ('request_id','snapshot_id','env_session_id')}
    if isinstance(value,list):return [normalize(v) for v in value]
    return value
