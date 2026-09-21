def verify(t,frame,before,out):
    a=t.actor('human_r');b=t.actor('human_s')
    assert a['dimension_id']=='minecraft:the_nether' and b['dimension_id']=='minecraft:overworld'
    old=next(v for v in before['actors'] if v['species']=='human_r')
    for key in ('actor_uuid','entity_uuid','life_index','actor_session_id'):
        assert old[key]==a[key],key
    assert not a['body']['teleport_pending']
    events=out['events'];changes=[e for e in events if e['event_type']=='ACTOR_DIMENSION_CHANGED']
    assert len(changes)==1 and changes[0]['payload']['actor_uuid']==a['actor_uuid']
    out['distance']=t.call('DistanceBetween',dict(actor_a_uuid=a['actor_uuid'],
        actor_b_uuid=b['actor_uuid']),code='DIMENSION_MISMATCH')
    assert out['distance']['distance'] is None
    out['retained']=t.call('DistanceBetween',dict(snapshot_id=before['snapshot_id'],
        actor_a_uuid=a['actor_uuid'],actor_b_uuid=b['actor_uuid']))
    assert out['retained']['distance']==14 and out['retained']['tick']==0
    out['self']=t.call('DistanceBetween',dict(actor_a_uuid=a['actor_uuid'],actor_b_uuid=a['actor_uuid']))
    assert out['self']['distance']==0 and out['self']['dimension_id']==a['dimension_id']
    region=dict(dimension_id=a['dimension_id'],xmin=-32,ymin=0,zmin=-32,xmax=32,ymax=256,zmax=32)
    args=dict(species='human_r',point=a['position'],region=region)
    out['nearest']=t.call('NearestSpeciesToPoint',args)
    assert out['nearest']['distance']==0 and out['nearest']['actor_uuid']==a['actor_uuid']
    out['empty']=t.call('NearestSpeciesToPoint',dict(args,region=dict(region,
        dimension_id='minecraft:overworld')),code='EMPTY_SET')
    out['attack']=t.step(1,[dict(frame,operation=dict(action_type='attack',
        args=dict(target_actor_uuid=b['actor_uuid'])))],code='DIMENSION_MISMATCH')
    t.call('Observe');assert t.actor('human_r')['simulation_updates']==a['simulation_updates']
    t.step(10,[dict(frame,move=dict(world_dx=0,world_dz=1))])
    out['moved']=t.actor('human_r')
    assert out['moved']['simulation_updates']==a['simulation_updates']+10
    assert out['moved']['position']!=a['position']
