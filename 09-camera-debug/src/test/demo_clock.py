"""Native day/night, scheduled resurrection and tick-based potion supply."""
from demo_capture import Demo

t=Demo('clock')
try:
    t.call('Reset',dict(scene='gameplay',seed=11,actors=[
        dict(key='witch',species='witch_r',x=.5,z=-12.5),
        dict(key='zombie',species='zombie_r',x=-3.5,z=-12.5,dead=True)],
        config=dict(day_minutes=1,night_minutes=[40],refill_minutes=1,
            initial_potions=0,potion_cap=2,revive_cd_ticks=20,pickup_species=[])))
    t.acquire();t.call('SetConfig',dict(mode='SPRINT'))
    t.view((-1.2,71,-15.5),(-1.2,64,-11.5),fov=75)
    base=t.actor()['max_health'];t.begin()
    t.advance(1199)
    assert t.world['day_cycle']['phase']=='DAY'
    assert t.actor('zombie_r')['life_state']=='DEAD'
    assert set(t.actor()['skills']['potions'].values())=={0}
    t.mark('Tick1199: daylight, empty potions and dead zombie',4)
    t.step(1)
    assert t.world['day_cycle']['phase']=='NIGHT'
    assert t.actor('zombie_r')['life_index']==2
    assert set(t.actor()['skills']['potions'].values())=={1}
    t.mark('Tick1200: night resurrection and one of each potion',5)
    t.advance(2400)
    assert set(t.actor()['skills']['potions'].values())=={2}
    t.mark('Tick2400: each potion reaches its cap of two',3)
    t.advance(19200)
    assert t.world['day_cycle']['night_stage']==1 and t.actor()['max_health']==base+5
    t.mark('Night18000: stage one adds five maximum health',4)
    t.advance(49200)
    assert t.world['day_cycle']['phase']=='DAY'
    assert t.world['day_cycle']['night_stage']==0 and t.actor()['max_health']==base
    t.mark('Dawn: night bonus clears; potions retain their cap',4)
finally:t.finish()
