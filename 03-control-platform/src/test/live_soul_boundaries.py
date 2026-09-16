import math
from gameplay_probe import GameplayProbe

t=GameplayProbe('b','soul-boundaries-native')
try:
    for distance,eligible in [(9.9,True),(10,True),(10.1,False)]:
        t.call('Reset',dict(scene='gameplay',actors=[dict(key='r',species='human_r',x=-4.5,z=-12.5)],
            config=dict(initial_soul_stones=[dict(x=-4.5+distance,y=64,z=-12.5,count=5)])))
        orb=next(e for e in t.entities() if 'soul_count' in e)
        assert orb['soul_count']==5 and orb['attraction']['eligible'] is eligible
        if eligible:
            assert math.isclose(orb['attraction']['distance'],distance,abs_tol=1e-9)
            assert orb['attraction']['target_actor_uuid']==t.actor('human_r')['actor_uuid']
    t.call('Reset',dict(scene='gameplay',actors=[dict(key='left',species='human_r',x=-.5,z=-12.5),
        dict(key='right',species='human_r',x=1.5,z=-12.5)],
        config=dict(initial_soul_stones=[dict(x=.5,y=64,z=-12.5,count=5)])))
    expected=min(a['actor_uuid'] for a in t.world['actors'])
    orb=next(e for e in t.entities() if 'soul_count' in e)
    assert orb['attraction']['target_actor_uuid']==expected
    for actor in t.world['actors']:
        lease=t.call('AcquireActor',dict(actor_uuid=actor['actor_uuid'],controller_id='soul-uat'))
        t.leases.append(dict(actor_uuid=actor['actor_uuid'],actor_session_id=lease['actor_session_id']))
    t.call('SetConfig',dict(mode='SPRINT'));t.step(100)
    assert t.world['ground_souls']==0
    assert sum(a['skills']['soul_balance'] for a in t.world['actors'])==5
    assert t.identities()[expected]['skills']['soul_balance']==5
    pickups=[e for e in t.events() if e['event_type']=='SOUL_PICKUP']
    assert len(pickups)==1 and pickups[0]['payload']['amount']==5
    print('SOUL_3D_RADIUS_BOUNDARY_AND_COMPETING_PICKUP_PASS')
finally:t.close()
