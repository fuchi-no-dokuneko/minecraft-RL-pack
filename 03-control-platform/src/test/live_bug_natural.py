from live_session import LiveWorld

t=LiveWorld('a','mc185-natural')
try:
    t.call('Reset',dict(scene='gameplay',actors=[dict(key='witness',species='human_r',x=.5,z=-14.5)],
        config=dict(day_minutes=1,initial_potions=1,training_potions_enabled=False)))
    t.call('SetConfig',dict(mode='SPRINT'));t.step(2400)
    t.call('SetConfig',dict(global_spawn_rate=dict(witch_r=1200),world_cap=dict(witch_r=1)))
    for _ in range(100):
        t.step(1)
        witches=[a for a in t.world['actors'] if a['species']=='witch_r']
        if witches:break
    assert len(witches)==1,'No natural witch in seeded night fixture'
    witch=witches[0];birth=t.world['tick']
    assert witch['skills']['potions']==dict(COMMAND=1,REVIVE=1,SUMMON=1)
    assert witch['skills']['next_refill_tick']==birth+1200
    t.step(10);witch=t.actor('witch_r')
    assert witch['skills']['potions']==dict(COMMAND=1,REVIVE=1,SUMMON=1)
    assert witch['skills']['next_refill_tick']==birth+1200
    print('BUG_06_NATIVE_PASS',birth,birth+1200)
finally:t.close()
