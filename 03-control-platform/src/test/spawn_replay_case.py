import time
from spawn_fixture import region


def run(t,mode):
    regions=[region('left',-16,0),region('right',0,16)]
    regions[0]['multipliers']['zombie_r']=2
    t.call('Reset',dict(scene='gameplay',seed=11,config=dict(spawn_regions=regions,
        global_spawn_rate=dict(zombie_r=60),world_cap=dict(zombie_r=20),
        day_minutes=1/1200,night_minutes=[10]),
        actors=[dict(key='witch',species='witch_r',x=.5,z=-12.5)]))
    t.acquire();t.call('AddSpawnEffect',dict(region_id='left',multiplier=2,duration_ticks=601))
    start=time.monotonic();t.call('SetConfig',dict(mode=mode))
    if mode=='PLAY':
        while t.world['tick']<1200:
            assert time.monotonic()-start<100,'PLAY_TIMEOUT'
            time.sleep(.5);t.call('Observe')
        t.call('SetConfig',dict(mode='FROZEN'))
    else:t.advance(1200)
    elapsed=time.monotonic()-start
    events=[e for e in t.events() if e['tick']<=1200]
    attempts=[e for e in events if e['event_type']=='SPAWN_ATTEMPT']
    counts={r:sum(e['payload']['region_id']==r for e in attempts) for r in ('left','right')}
    assert counts==dict(left=180,right=60),counts
    expired=[e for e in events if e['event_type']=='SPAWN_EFFECT_EXPIRED']
    assert len(expired)==1 and expired[0]['tick']==601,expired
    state=t.call('GetSpawnConfig')['spawn'];assert not state['effects']
    rates={r['region_id']:r['species']['zombie_r']['effective_rate'] for r in state['regions']}
    assert rates==dict(left=120,right=60),rates
    sequence=[dict(tick=e['tick'],type=e['event_type'],payload=e['payload']) for e in events
        if e['event_type'] in ('SPAWN','SPAWN_ATTEMPT')]
    result=dict(mode=mode,episode_id=t.world['episode_id'],elapsed_seconds=elapsed,
        attempts=counts,rates=rates,expired=expired,sequence=sequence,spawn=state)
    t.release_actors();return result
