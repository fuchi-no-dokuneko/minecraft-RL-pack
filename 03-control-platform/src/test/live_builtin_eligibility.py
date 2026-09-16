from gameplay_probe import GameplayProbe

for blocked in (False,True):
    t=GameplayProbe('b','builtin-witch-'+('blocked' if blocked else 'disabled'))
    try:
        actors=[dict(key='witch',species='witch_r',x=-8.5,z=-12.5),
            dict(key='human',species='human_r',x=.5,z=-12.5),
            dict(key='dead',species='zombie_r',x=.5 if blocked else 2.5,z=-12.5,dead=True)]
        config=dict(day_minutes=600,pickup_species=[])
        if not blocked:config['enabled_species']=['witch_r','creeper_r']
        t.call('Reset',dict(scene='gameplay',actors=actors,config=config))
        t.acquire('human_r');t.call('SetConfig',dict(mode='SPRINT'))
        decision=None
        for _ in range(30):
            t.step(5)
            choices=[e for e in t.events() if e['event_type']=='BUILTIN_POTION_DECISION']
            if choices:decision=choices[0];break
        assert decision and decision['payload']['potion_kind']=='SUMMON',decision
        assert t.actor()['skills']['potions']['REVIVE']==1
        assert t.actor('zombie_r')['life_state']=='DEAD'
        print('BUILTIN_SKIPS_INELIGIBLE_REVIVAL_PASS',blocked,flush=True)
    finally:t.close()
