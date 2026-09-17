def state(t,boat):
    t.call('Observe');entity=next(e for e in t.entities() if e['entity_uuid']==boat)
    actor=t.actor('human_r');assert actor['vehicle_uuid']==boat
    return dict(tick=t.world['tick'],boat=dict(position=entity['position'],motion=entity['nbt']['Motion'],
        rotation=entity['nbt']['Rotation'],age=entity['entity_age']),actor={k:actor[k] for k in
        ('position','velocity','yaw','entity_age','simulation_updates','food','exhaustion','health')})


def equal(a,b):
    if isinstance(a,dict):return a.keys()==b.keys() and all(equal(a[k],b[k]) for k in a)
    if isinstance(a,list):return len(a)==len(b) and all(equal(x,y) for x,y in zip(a,b))
    if isinstance(a,float) or isinstance(b,float):return abs(a-b)<=1e-6
    return a==b
