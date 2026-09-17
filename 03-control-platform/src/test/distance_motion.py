import math


def motion(t):
    t.call('Reset',dict(scene='gameplay',seed=11,actors=[
        dict(key='a',species='human_r',x=-10.5,z=-12.5),
        dict(key='b',species='human_r',x=-7.5,z=-8.5)]))
    a,b=t.world['actors'];snapshot=t.world['snapshot_id']
    pair=dict(actor_a_uuid=a['actor_uuid'],actor_b_uuid=b['actor_uuid'])
    initial=t.call('DistanceBetween',dict(pair,snapshot_id=snapshot))
    assert initial['distance']==5 and initial['snapshot_id']==snapshot
    same=t.call('DistanceBetween',dict(pair,actor_b_uuid=a['actor_uuid']))
    assert same['distance']==0
    lease=t.acquire('human_r');t.call('SetConfig',dict(mode='SPRINT'))
    t.step(2,[dict(lease)])
    t.step(1,[dict(lease,move=dict(world_dx=0,world_dz=0,jump=True))])
    actors={v['actor_uuid']:v for v in t.world['actors']}
    p=actors[a['actor_uuid']]['position'];q=actors[b['actor_uuid']]['position']
    assert p[1]>64 and q[1]==64,(p,q)
    assert p[0::2]==[-10.5,-12.5] and q[0::2]==[-7.5,-8.5],(p,q)
    raised=t.call('DistanceBetween',dict(pair,snapshot_id=t.world['snapshot_id']))
    assert raised['position_a']==p and raised['position_b']==q
    expected=math.sqrt(25+(p[1]-q[1])**2)
    assert raised['distance']>5 and math.isclose(raised['distance'],expected,abs_tol=1e-9)
    reverse=t.call('DistanceBetween',dict(actor_a_uuid=b['actor_uuid'],actor_b_uuid=a['actor_uuid']))
    assert reverse['distance']==raised['distance']
    old=t.call('DistanceBetween',dict(pair,snapshot_id=snapshot))
    assert old['distance']==5 and old['snapshot_id']==snapshot and old['tick']==0
    t.release_actors()
    return dict(initial=initial,jumping=raised,same=same,reverse=reverse,retained=old)
