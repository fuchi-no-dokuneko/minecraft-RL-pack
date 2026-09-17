def selection(t):
    positions=[('left',-2.5),('right',3.5),('far',7.5),('dead',.5)]
    actors=[dict(key=key,species='zombie_r',x=x,z=-12.5,dead=key=='dead') for key,x in positions]
    t.call('Reset',dict(scene='gameplay',seed=11,actors=actors))
    left,right,far,dead=t.world['actors'];snapshot=t.world['snapshot_id']
    query=dict(snapshot_id=snapshot,species='zombie_r',point=[.5,64,-12.5])
    nearest=t.call('NearestSpeciesToPoint',query)
    tie=min(left['actor_uuid'],right['actor_uuid'])
    assert nearest['actor_uuid']==tie and nearest['distance']==3
    assert nearest['snapshot_id']==snapshot
    raised=t.call('NearestSpeciesToPoint',dict(query,point=[.5,68,-12.5]))
    assert raised['distance']==5 and raised['actor_uuid']==tie
    region=dict(dimension_id='minecraft:overworld',xmin=-3,xmax=3,ymin=64,ymax=65,zmin=-13,zmax=-12)
    scoped=t.call('NearestSpeciesToPoint',dict(query,region=region))
    assert scoped['actor_uuid']==left['actor_uuid'] and scoped['distance']==3
    errors=[]
    cases=[('NearestSpeciesToPoint',dict(query,species='witch_r'),'EMPTY_SET'),
        ('NearestSpeciesToPoint',dict(query,region=dict(region,ymax=64,ymin=63)),'EMPTY_SET'),
        ('NearestSpeciesToPoint',dict(query,region=dict(region,dimension_id='minecraft:the_nether')),'DIMENSION_MISMATCH'),
        ('DistanceBetween',dict(snapshot_id=snapshot,actor_a_uuid=left['actor_uuid'],actor_b_uuid=dead['actor_uuid']),'ACTOR_DEAD'),
        ('DistanceBetween',dict(snapshot_id=snapshot,actor_a_uuid=left['actor_uuid'],actor_b_uuid=right['actor_uuid'],dimension_id='minecraft:the_nether'),'DIMENSION_MISMATCH')]
    for operation,args,code in cases:
        result=t.call(operation,args,code=code)
        assert result['distance'] is None and result['snapshot_id']==snapshot
        errors.append(result)
    return dict(nearest=nearest,vertical=raised,scoped=scoped,errors=errors)
