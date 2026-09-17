from spawn_fixture import region


def ownership(t):
    regions=[region('all',-16,16),region('zone_b',-4,4,2),region('zone_a',-4,4,2)]
    t.call('Reset',dict(scene='gameplay',seed=11,config=dict(spawn_regions=regions),
        actors=[dict(key=f'z{i}',species='zombie_r',x=x,z=-12.5)
            for i,x in enumerate((-8.5,-4,3.999,4))]))
    def counts():
        return {r['region_id']:r['species']['zombie_r']['alive']
            for r in t.call('GetSpawnConfig')['spawn']['regions']}
    first=counts();assert first==dict(all=2,zone_a=2,zone_b=0),first
    ids=[a['actor_uuid'] for a in t.world['actors']]
    regions[1]['priority']=3
    t.call('SetSpawnConfig',dict(expected_tick=0,config=dict(spawn_regions=regions)))
    second=counts();assert second==dict(all=2,zone_a=0,zone_b=2),second
    assert t.world['tick']==0 and ids==[a['actor_uuid'] for a in t.world['actors']]
    return dict(episode_id=t.world['episode_id'],tie=first,priority=second,actors=t.world['actors'])


def overflow(t):
    r=region('score',-16,16);r['cap']['zombie_r']=2
    t.call('Reset',dict(scene='gameplay',seed=11,config=dict(initial_potions=1,
        summon_z=3,enabled_species=['witch_r','zombie_r'],world_cap=dict(zombie_r=2),
        spawn_regions=[r],global_spawn_rate=dict(zombie_r=1200)),
        actors=[dict(key='witch',species='witch_r',x=.5,z=-12.5)]))
    f=t.acquire();t.call('SetConfig',dict(mode='SPRINT'));t.cast(f,'SUMMON',(0,-1,0),10)
    spawn=t.call('GetSpawnConfig')['spawn'];stats=spawn['regions'][0]['species']['zombie_r']
    assert stats['world_alive']>=3 and stats['remaining']==0,spawn
    ids={a['actor_uuid'] for a in t.world['actors'] if a['species']=='zombie_r'}
    cursor=t.events()[-1]['event_seq'];t.step(20);events=t.events(cursor)
    attempts=[e for e in events if e['event_type']=='SPAWN_ATTEMPT']
    assert len(attempts)==20 and all(e['payload']['code']=='CAP_REACHED' for e in attempts),attempts
    assert ids=={a['actor_uuid'] for a in t.world['actors'] if a['species']=='zombie_r'}
    result=dict(episode_id=t.world['episode_id'],stats=stats,spawn=spawn,events=events,
        actors=t.world['actors']);t.release_actors();return result
