from sleep_probe import SleepProbe
from portal_fixture import PortalWorld
from portal_camera_return import return_portal
from observer_fixture import facts,normalize
from system_compare import canonical


def sleep_case(t):
    t.setup(solo=True);t.enter();rows=[t.sleep_state()]
    assert rows[-1]['sleeping'];t.step(98);rows.append(t.sleep_state())
    assert rows[-1]['sleeping'] and rows[-1]['sleep_ticks']==99
    t.step(1);rows.append(t.sleep_state())
    assert not rows[-1]['sleeping'] and t.world['day_cycle']['phase']=='NIGHT'
    return dict(states=rows,tick=t.world['tick'],phase=t.world['day_cycle'])


def removal_case(t):
    t.release_actors();sword=dict(item_id='minecraft:diamond_sword',count=1)
    t.call('Reset',dict(scene='gameplay',seed=11,actors=[
        dict(key='r',species='human_r',x=2.5,z=-12.5),
        dict(key='z',species='zombie_r',x=.5,z=-12.5)],config=dict(
            day_minutes=600,pickup_species=[],initial_stock=[sword],species_attributes=dict(zombie_r=dict(max_health=5)))))
    t.call('SetConfig',dict(mode='SPRINT'));frame=t.acquire('human_r')
    t.step(1,[dict(frame,operation=dict(action_type='storage',args=dict(
        operation='withdraw',human_r_uuid=frame['actor_uuid'],item=sword)))])
    t.step(40);target=t.actor('zombie_r');entity=target['entity_uuid']
    t.step(1,[dict(frame,operation=dict(action_type='attack',args=dict(target_actor_uuid=target['actor_uuid'])))])
    assert t.actor('zombie_r')['life_state']=='DEAD'
    present=any(v.get('entity_uuid')==entity for v in t.entities());assert present
    rows=[facts(t.world)];t.step(30)
    absent=all(v.get('entity_uuid')!=entity for v in t.entities());assert absent
    rows.append(facts(t.world))
    return dict(rows=rows,corpse_present_at_death=present,corpse_removed=absent)


def portal_case(t,render):
    t.release_actors();frame=PortalWorld.prepare(t)
    actor=t.actor('human_r');rows=[]
    if render:
        for camera in ('uat','train'):
            t.call('SetCamera',dict(camera_id=camera,mode='first_person',actor_uuid=actor['actor_uuid']))
    t.step(100,[frame]);rows.append(t.actor('human_r'))
    assert rows[-1]['dimension_id']=='minecraft:the_nether'
    return_portal(t,frame,rows[-1]['position']);rows.append(t.actor('human_r'))
    assert rows[-1]['dimension_id']=='minecraft:overworld'
    return normalize(canonical(dict(rows=rows,events=t.events())))


def life_cases(render):
    t=SleepProbe('b','observer-life-'+('on' if render else 'off'))
    try:return dict(sleep=sleep_case(t),removal=removal_case(t),portal=portal_case(t,render))
    finally:t.close()
