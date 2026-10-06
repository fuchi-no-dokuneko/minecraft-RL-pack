"""Three real potion effects; elevated clear foreground, no camera actor."""
from demo_capture import Demo,operation

for kind in ['REVIVE','SUMMON','COMMAND']:
    t=Demo(kind.lower())
    try:
        if kind=='REVIVE':
            actors=[dict(key='caster',species='witch_r',x=.5,z=-15)]
            actors += [dict(key='dead-'+str(i),species=s,x=-3+i*2,z=-9,dead=True)
                for i,s in enumerate(['skeleton_r','zombie_r','creeper_r','witch_r'])]
            direction=dict(x=0,y=-.6,z=.8)
        elif kind=='SUMMON':
            actors=[dict(key='caster',species='witch_r',x=.5,z=-14.5)]
            direction=dict(x=0,y=-.6,z=.8)
        else:
            actors=[dict(key=s,species=s,x=x,z=z) for s,x,z in [
                ('witch_r',.5,-12.5),('skeleton_r',-1.5,-12.5),
                ('zombie_r',2.5,-12.5),('creeper_r',.5,-10.5)]]
            direction=dict(x=0,y=-1,z=0)
        t.call('Reset',dict(scene='gameplay',seed=11,actors=actors,
            config=dict(pickup_species=[],day_minutes=600)))
        t.call('SetConfig',dict(mode='SPRINT'));frame=t.acquire()
        t.view((-3,73,-15.5),(-3,64,-10),fov=75)
        t.begin();t.mark(kind+' before: potion stock and role identity',3)
        before=t.identities()
        t.animate(20,[operation(frame,'cast_potion',potion_kind=kind,launch_direction=direction)])
        assert t.actor()['skills']['potions'][kind]==0
        if kind=='REVIVE':
            restored=[a for a in t.world['actors'] if a['actor_uuid']!=frame['actor_uuid']]
            assert len(restored)==4 and t.world['ground_souls']==4
            assert all(a['life_index']==2 and a['health']==a['max_health'] and
                a['entity_uuid']!=before[a['actor_uuid']]['entity_uuid'] for a in restored)
        elif kind=='SUMMON':assert len(t.world['actors'])==4
        else:
            for _ in range(30):
                if any(e['event_type']=='CREEPER_EXPLODE' for e in t.events()):break
                t.animate(5)
            assert sum(e['event_type']=='CREEPER_EXPLODE' for e in t.events())==1
        t.mark(kind+' after: actual game effect and consumed potion',5)
    finally:t.finish()
