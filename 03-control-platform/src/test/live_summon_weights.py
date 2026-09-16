from gameplay_probe import GameplayProbe

def run(label,weights,enabled=None):
    t=GameplayProbe('b','summon-weights-'+label)
    try:
        config=dict(summon_weights=weights,summon_z=12,summon_radius=6,day_minutes=600,pickup_species=[])
        if enabled is not None:config['enabled_species']=enabled
        t.call('Reset',dict(scene='gameplay',seed=11,config=config,
            actors=[dict(key='witch',species='witch_r',x=.5,z=-12.5)]))
        f=t.acquire();t.call('SetConfig',dict(mode='SPRINT'));t.cast(f,'SUMMON',(0,-1,0),20)
        events=t.events();hit=next(e for e in events if e['event_type']=='POTION_HIT')
        if enabled==['witch_r']:
            assert hit['payload']['result']['code']=='NO_CANDIDATE'
            assert len(t.world['actors'])==1;return []
        spawned=[e for e in events if e['event_type']=='SPAWN']
        assert len(spawned)==12 and all(e['tick']==hit['tick'] for e in spawned)
        return [(e['payload']['species'],e['payload']['position']) for e in spawned]
    finally:t.close()

equal=dict(skeleton_r=1,zombie_r=1,creeper_r=1)
biased=dict(skeleton_r=1,zombie_r=100,creeper_r=1)
first=run('biased',biased);again=run('replay',biased)
assert first==again
other=run('equal',equal)
assert first!=other
assert sum(s=='zombie_r' for s,p in first)>sum(s=='zombie_r' for s,p in other)
only=run('enabled',equal,['witch_r','zombie_r'])
assert all(s=='zombie_r' for s,p in only)
run('empty',equal,['witch_r'])
print('SUMMON_WEIGHT_SELECTION_REPLAY_ENABLED_FILTER_PASS')
