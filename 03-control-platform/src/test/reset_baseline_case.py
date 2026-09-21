import copy,time
from recipe_fixture import action

SWORD=dict(item_id='minecraft:iron_sword',count=1,components={
    'minecraft:damage':7,'minecraft:enchantments':{'levels':{'minecraft:sharpness':2}}})
BLOCKS=[dict(x=0,y=64,z=-12,block='minecraft:chest',items=[dict(slot=0,stack=SWORD)]),
    dict(x=2,y=64,z=-12,block='minecraft:furnace',items=[
        dict(slot=0,stack=dict(item_id='minecraft:raw_iron',count=2)),
        dict(slot=1,stack=dict(item_id='minecraft:coal',count=1))]),
    dict(x=3,y=64,z=-10,block='minecraft:water')]


def setup(t):
    t.call('Reset',dict(scene='gameplay',seed=11,actors=[
        dict(key='r',species='human_r',x=.5,z=-14.5,souls=20),
        dict(key='w',species='witch_r',x=-12.5,z=-14.5)],config=dict(
            scene_blocks=BLOCKS,pickup_species=[],initial_potions=1,day_minutes=600)))


def capture(t):
    t.call('Observe');state=copy.deepcopy(t.world)
    for key in ('snapshot_id','incarnation','episode_id','command_seq','connected','load_kind'):
        state.pop(key,None)
    state['render_state'].pop('world_time')
    # JVM caches/counters are diagnostics; required/ready/forced chunks stay compared.
    for key in ('completed_loads','chunk_holders'):state['chunk_loading'].pop(key)
    for actor in state['actors']:
        for key in ('entity_id','entity_uuid'):actor.pop(key,None)
    region=dict(dimension_id='minecraft:overworld',xmin=-1,ymin=63,zmin=-13,xmax=4,ymax=67,zmax=-9)
    fields=['blocks','containers','scheduled_updates','light'];end=time.monotonic()+10
    while True:
        page=t.call('GetRegionSnapshot',dict(region=region,fields=fields,page_size=256))
        if all(page['coverage'][f]=='COMPLETE' for f in fields):break
        assert time.monotonic()<end,'LIGHT_NOT_READY'
        time.sleep(.05)
    assert page['tick']==t.world['tick']==0
    assert page['next_cursor'] is None
    rows=[{k:v for k,v in row.items() if k not in ('native_trigger_tick','sub_tick_order')} for row in page['records']]
    return dict(state=state,region=rows)


def dirty(t):
    f=t.acquire('human_r');w=t.acquire('witch_r');t.call('SetConfig',dict(mode='SPRINT'))
    t.step(1,[action(t,f,'interact_block',x=0,y=64,z=-12,face='NORTH')])
    slots=t.actor('human_r')['player_screen']['slots']
    assert next(s['stack'] for s in slots if s['slot']==0)==SWORD,slots
    t.step(1,[action(t,f,'slot_click',slot=0,button=0,slot_action='QUICK_MOVE')])
    t.step(1,[action(t,f,'close_container')])
    t.step(20,[dict(f,operation=dict(action_type='drop_souls',args=dict(amount=2))),
        dict(w,operation=dict(action_type='cast_potion',args=dict(potion_kind='SUMMON',launch_direction=dict(x=0,y=-1,z=0))))])
    assert len(t.world['actors'])==5 and t.world['ground_souls']==2
    t.call('ReplaceMaterials',dict(mapping={'minecraft:stone_bricks':'minecraft:deepslate_tiles'}))
    t.call('AddSpawnEffect',dict(region_id='score',multiplier=2,duration_ticks=1200))
    t.step(200);t.release_actors()
