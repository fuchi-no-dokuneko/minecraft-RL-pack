import time

KINDS={'PHASE_CHANGED','POTION_REFILL','REVIVED'}

def setup(t,day,nights):
    t.release_actors()
    t.call('Reset',dict(scene='gameplay',seed=11,actors=[
        dict(key='witch',species='witch_r',x=-10.5,z=-14.5),
        dict(key='dead',species='zombie_r',x=10.5,z=-14.5,dead=True)],
        config=dict(day_minutes=day,night_minutes=nights,refill_minutes=day,
            initial_potions=0,revive_cd_ticks=10,pickup_species=[])))
    t.acquire()

def events(t,limit):
    result=[]
    for e in t.events():
        if e['event_type'] not in KINDS or e['tick']>limit:continue
        p=e['payload']
        result.append(dict(tick=e['tick'],kind=e['event_type'],payload={k:p[k] for k in
            ('actor_uuid','phase','night_index','inventory','life_index') if k in p}))
    return result

def parity(t,mode):
    setup(t,.025,[.025,.05]);start=time.perf_counter()
    t.call('SetConfig',dict(mode=mode))
    if mode=='PLAY':
        deadline=time.monotonic()+60
        while t.world['tick']<330:
            assert time.monotonic()<deadline,'PLAY_CLOCK_TIMEOUT'
            time.sleep(.2);t.call('Observe')
        t.call('SetConfig',dict(mode='FROZEN'))
    else:t.advance(330)
    rows=events(t,330)
    phases=[(e['tick'],e['payload']['phase']) for e in rows if e['kind']=='PHASE_CHANGED']
    assert phases==[(30,'NIGHT'),(60,'DAY'),(90,'NIGHT'),(150,'DAY'),(180,'NIGHT'),(240,'DAY'),(270,'NIGHT'),(330,'DAY')]
    assert [e['tick'] for e in rows if e['kind']=='REVIVED']==[30]
    assert [e['tick'] for e in rows if e['kind']=='POTION_REFILL']==list(range(30,331,30))
    return dict(mode=mode,episode_id=t.world['episode_id'],actual_tick=t.world['tick'],
        seconds=time.perf_counter()-start,events=rows)

def long_nights(t):
    setup(t,10,[10,20]);t.call('SetConfig',dict(mode='SPRINT'));start=time.perf_counter()
    ends=[];target=0
    for length in (12000,24000,24000,24000):
        target+=12000;t.advance(target)
        assert t.world['day_cycle']['phase']=='NIGHT' and t.world['day_cycle']['phase_elapsed_ticks']==0
        begin=target;target+=length;t.advance(target)
        assert t.world['day_cycle']['phase']=='DAY' and t.world['day_cycle']['phase_elapsed_ticks']==0
        ends.append(dict(start_tick=begin,end_tick=target,night_ticks=length))
        print('NIGHT',len(ends),length,'PASS',flush=True)
    return dict(episode_id=t.world['episode_id'],nights=ends,seconds=time.perf_counter()-start,events=events(t,target))
