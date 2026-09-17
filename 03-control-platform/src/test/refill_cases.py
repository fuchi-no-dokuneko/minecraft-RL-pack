import time


def potions(t):return t.actor()['skills']['potions']


def basic(t,mode):
    t.call('Reset',dict(scene='gameplay',seed=11,actors=[dict(key='witch',species='witch_r',x=.5,z=-14.5,souls=7)],
        config=dict(initial_potions=0,potion_cap=2,refill_minutes=1,pickup_species=[])))
    t.acquire();t.call('SetConfig',dict(mode=mode));rows=[]
    if mode=='PLAY':
        end=time.monotonic()+240
        while t.world['tick']<3600:
            assert time.monotonic()<end,'PLAY_REFILL_TIMEOUT'
            time.sleep(1);t.call('Observe')
        t.call('SetConfig',dict(mode='FROZEN'))
    else:
        for tick,count in [(1199,0),(1200,1),(2400,2),(3600,2)]:
            t.advance(tick);assert set(potions(t).values())=={count},t.actor()
            rows.append(dict(tick=t.world['tick'],potions=potions(t)))
    events=[dict(tick=e['tick'],inventory=e['payload']['inventory']) for e in t.events() if e['event_type']=='POTION_REFILL']
    assert events==[dict(tick=tick,inventory=dict(COMMAND=n,REVIVE=n,SUMMON=n)) for tick,n in [(1200,1),(2400,2),(3600,2)]],events
    assert t.actor()['skills']['soul_balance']==7
    t.call('Observe');state=t.actor();tick=t.world['tick'];time.sleep(.4);t.call('Observe')
    assert t.world['tick']==tick and t.actor()==state
    t.release_actors()
    return dict(mode=mode,episode_id=t.world['episode_id'],events=events,rows=rows,tick=tick)
