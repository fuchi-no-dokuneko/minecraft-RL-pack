from gameplay_probe import GameplayProbe


def first_hit(night):
    t=GameplayProbe('b','night-melee-'+('night' if night else 'day'))
    try:
        t.call('Reset',dict(scene='gameplay',seed=11,actors=[
            dict(key='h',species='human_r',x=.5,z=-12.5),
            dict(key='z',species='zombie_r',x=2.5,z=-12.5,dead=night)],
            config=dict(day_minutes=1/1200 if night else 600,night_minutes=[40],
                revive_cd_ticks=18001,pickup_species=[],drop_probability=0)))
        t.acquire('human_r');t.call('SetConfig',dict(mode='SPRINT'))
        if night:t.advance(18000)
        for _ in range(40):
            t.step(5)
            events=t.events()
            hits=[e for e in events if e['event_type']=='DAMAGE' and
                e['payload']['actor_uuid']==t.actor('human_r')['actor_uuid'] and
                e['payload'].get('source_actor_uuid')==t.actor('zombie_r')['actor_uuid']]
            if hits:
                assert t.world['day_cycle']['night_stage']==int(night)
                return hits[0]['payload']['damage']
        raise AssertionError('Native zombie did not hit the human')
    finally:t.close()


day=first_hit(False);night=first_hit(True)
assert day>0 and night==day+1,(day,night)
print('NATIVE_ZOMBIE_NIGHT_MELEE_ADD_ONCE_PASS',day,night)
