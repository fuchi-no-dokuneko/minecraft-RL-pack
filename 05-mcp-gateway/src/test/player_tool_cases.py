from uuid import uuid4
from boat_fixture import reset as boat_reset
from recipe_fixture import reset as recipe_reset,count


async def boat(p):
    t=p.world;p.frame,entity=boat_reset(t,wide=True);t.call('SetConfig',dict(mode='SPRINT'))
    before=t.actor('human_r');tick=t.world['tick']
    rejected=await p.call(dict(operation_id='interact_entity',entity_uuid=str(uuid4())),code='ENTITY_UNKNOWN')
    assert rejected['actual_ticks']==0;t.call('Observe')
    assert t.actor('human_r')==before and t.world['tick']==tick
    first=await p.call(dict(operation_id='interact_entity',entity_uuid=entity['entity_uuid']))
    request=p.trace[-1]['request']
    for _ in range(2):assert await p.call({},request=request)==first
    assert t.actor('human_r')['vehicle_uuid']==entity['entity_uuid']
    x=t.actor('human_r')['position'][0]
    await p.call(dict(world_dx=1,world_dz=0),tool='actor_move',ticks=20)
    assert t.actor('human_r')['position'][0]>x+1
    await p.call(dict(operation_id='dismount'));assert not t.actor('human_r').get('vehicle_uuid')
    events=t.events();linked=[e for e in events if e['payload'].get('request_id')==request['request_id'] and e['event_type']=='PLAYER_INTERACT']
    assert len(linked)==1
    return dict(episode_id=t.world['episode_id'],tick=t.world['tick'],mount_events=linked,actor=t.actor('human_r'))


async def recipes(p):
    t=p.world;t.release_actors();p.frame=recipe_reset(t)
    sync=t.actor('human_r')['player_screen']['sync_id']
    first=await p.call(dict(operation_id='fill_recipe',recipe_id='minecraft:oak_planks',craft_all=True,sync_id=sync))
    request=p.trace[-1]['request'];assert await p.call({},request=request)==first
    await p.call(dict(operation_id='slot_click',sync_id=sync,slot=0,button=0,slot_action='QUICK_MOVE'))
    assert count(t,'minecraft:oak_planks')==12 and count(t,'minecraft:oak_log')==0
    before=t.actor('human_r');tick=t.world['tick']
    result=await p.call(dict(operation_id='fill_recipe',recipe_id='minecraft:oak_planks',craft_all=True,sync_id=sync),code='INSUFFICIENT_RESOURCE')
    assert result['actual_ticks']==0;t.call('Observe');assert t.world['tick']==tick and t.actor('human_r')==before
    events=[e for e in t.events() if e['event_type']=='PLAYER_INTERACT' and e['payload']['operation_id']=='fill_recipe']
    assert len(events)==1
    return dict(episode_id=t.world['episode_id'],tick=t.world['tick'],fill_events=events,inventory=t.actor('human_r')['inventory'])
