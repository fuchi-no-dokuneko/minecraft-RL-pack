KINDS=('skeleton_r','zombie_r')


def setup(t,day=20,cd=40,blocker=False):
    actors=[dict(key='caster',species='witch_r',x=-3.5,z=-12.5)]
    actors += [dict(key=k,species=k,x=.5+3*i,z=-12.5,dead=True) for i,k in enumerate(KINDS)]
    if blocker:actors.append(dict(key='blocker',species='human_r',x=.5,z=-12.5))
    t.call('Reset',dict(scene='gameplay',seed=11,actors=actors,config=dict(day_minutes=day/1200,
        night_minutes=[1],revive_cd_ticks=cd,pickup_species=[],initial_potions=1)))
    f=t.acquire();t.call('SetConfig',dict(mode='SPRINT'));return f


def revives(t):return [e for e in t.events() if e['event_type']=='REVIVED']


def alive(t,kinds=KINDS):
    entities=t.entities()
    for kind in kinds:
        a=t.actor(kind);assert a['life_state']=='ALIVE' and a['life_index']==2 and a['health']==a['max_health'],a
        matches=[e for e in entities if e['entity_type']=='minecraft:'+kind.removesuffix('_r') and e['nbt'].get('Health',0)>0]
        assert len(matches)==1 and matches[0]['entity_uuid']==a['entity_uuid'],matches
        assert not matches[0]['equipment'],matches
    ids=[e['payload']['death_id'] for e in revives(t)];assert len(ids)==len(set(ids))


def scheduled(t,day,cd):
    setup(t,day,cd);t.advance(cd-1)
    assert all(t.actor(k)['life_state']=='DEAD' for k in KINDS)
    t.step(1)
    if day>cd:
        assert all(d['schedule']=='WAIT_NIGHT' and d['status']=='DEAD' for d in t.world['deaths'])
        t.advance(day-1);assert not revives(t);t.step(1)
    alive(t);assert [e['tick'] for e in revives(t)]==[max(day,cd)]*2
    result=dict(day=day,cd=cd,events=revives(t),deaths=t.world['deaths']);t.release_actors();return result


def potion(t,cast_at):
    f=setup(t);t.advance(cast_at)
    t.cast(f,'REVIVE',(.8,-.6,0),ticks=10);alive(t)
    hit=next(e for e in t.events() if e['event_type']=='POTION_HIT')
    assert hit['tick']==cast_at+4,hit
    assert [e['tick'] for e in revives(t)]==[min(40,hit['tick'])]*2
    assert len(hit['payload']['result'])==(0 if cast_at==36 else 2)
    assert len(revives(t))==2 and t.world['ground_souls']==2
    result=dict(cast_tick=cast_at+1,hit=hit,events=revives(t),actors=t.world['actors']);t.release_actors();return result
