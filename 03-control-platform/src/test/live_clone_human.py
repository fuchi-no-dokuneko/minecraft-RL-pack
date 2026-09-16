from uuid import uuid4
from advancement_fixture import AdvancementWorld

t=AdvancementWorld('b','clone-human-native')
table=dict(item_id='minecraft:crafting_table',count=1)
try:
    t.call('Reset',dict(scene='gameplay',actors=[
        dict(key='r',species='human_r',x=-3,z=-12),dict(key='s',species='human_s',x=8,z=-12),
        dict(key='w',species='witch_r',x=-14,z=-14)],config=dict(initial_stock=[table],initial_potions=0)))
    source=t.actor('human_r');frame=t.control(source['actor_uuid']);t.item(frame,table)
    assert t.query(source['actor_uuid'],'minecraft:story/root')['done']
    key=str(uuid4());args=dict(source_actor_uuid=source['actor_uuid'],position=dict(x=-1,y=64,z=-12))
    first=t.call('CloneHuman',args,request_id=key)
    for _ in range(2):assert t.call('CloneHuman',args,request_id=key)==first
    clone=first['actor'];assert clone['actor_uuid']!=source['actor_uuid']
    assert clone['inventory']==[] and clone['health']==20 and clone['life_index']==1
    assert not t.query(clone['actor_uuid'],'minecraft:story/root')['done']
    other=t.call('CloneHuman',dict(source_actor_uuid=t.actor('human_s')['actor_uuid'],position=dict(x=10,y=64,z=-12)))['actor']
    assert other['species']=='human_s' and other['inventory']==[] and other['health']==20
    new=t.control(clone['actor_uuid']);t.step(61)
    t.step(1,[dict(new,operation=dict(action_type='attack',args=dict(target_actor_uuid=source['actor_uuid'])))])
    actors={a['actor_uuid']:a for a in t.world['actors']}
    assert actors[source['actor_uuid']]['health']<20 and actors[clone['actor_uuid']]['health']==20
    assert actors[clone['actor_uuid']]['inventory']==[]
    count=len(actors)
    t.call('CloneHuman',dict(source_actor_uuid=t.actor('witch_r')['actor_uuid'],position=dict(x=5,y=64,z=-12)),code='ACTOR_KIND_UNSUPPORTED')
    t.call('CloneHuman',dict(source_actor_uuid=source['actor_uuid'],position=dict(x=10,y=64,z=-12)),code='BLOCKED_POSITION')
    t.call('Observe');assert len(t.world['actors'])==count
    events=t.call('GetEvents')['events'];assert len([e for e in events if e['event_type']=='HUMAN_CLONED'])==2
    t.call('ReleaseActor',dict(new,next_mode='EXTERNAL_WAIT'));t.leases.remove(new)
    t.call('Reset');assert len(t.world['actors'])==3
    print('CLONE_HUMAN_TEMPLATE_IDENTITY_RETRY_RESET_PASS')
finally:t.close()
