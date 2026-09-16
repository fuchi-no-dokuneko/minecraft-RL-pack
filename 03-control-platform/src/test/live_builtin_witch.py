from gameplay_probe import GameplayProbe


def run(expected,stock=1,external=False,enabled=None):
    name=expected or ('external' if external else 'no-candidates' if enabled is not None else 'empty')
    t=GameplayProbe('b','builtin-witch-'+name)
    try:
        actors=[dict(key='witch',species='witch_r',x=-8.5,z=-12.5),
            dict(key='human',species='human_r',x=.5,z=-12.5)]
        if expected in ('COMMAND','REVIVE'):
            actors.append(dict(key='dead',species='zombie_r',x=2.5,z=-11.5,dead=True))
        if expected=='COMMAND':actors.append(dict(key='ally',species='zombie_r',x=2.5,z=-13.5))
        config=dict(initial_potions=stock,day_minutes=600,pickup_species=[],
            species_attributes=dict(zombie_r=dict(attack_damage=0)))
        if enabled is not None:config['enabled_species']=enabled
        t.call('Reset',dict(scene='gameplay',seed=11,actors=actors,config=config))
        t.acquire('human_r')
        if external:t.acquire()
        t.call('SetConfig',dict(mode='SPRINT'))
        decision=None
        for _ in range(30):
            t.step(5)
            selected=[e for e in t.events() if e['event_type']=='BUILTIN_POTION_DECISION']
            if selected:decision=selected[0];break
        if expected is None:
            assert decision is None
            assert not any(e['event_type']=='POTION_THROW' for e in t.events())
            assert t.actor('human_r')['health']==20
        else:
            assert decision and decision['payload']['potion_kind']==expected,decision
            assert decision['payload']['target_actor_uuid']==t.actor('human_r')['actor_uuid']
            assert t.actor()['skills']['potions'][expected]==stock-1
            throws=[e for e in t.events() if e['event_type']=='POTION_THROW']
            assert throws[0]['payload']['controller']=='BUILTIN'
            assert throws[0]['payload']['request_id']==''
            t.step(35)
            hits=[e for e in t.events() if e['event_type']=='POTION_HIT']
            assert hits and hits[0]['payload']['potion_kind']==expected
            if expected=='REVIVE':assert t.actor('zombie_r')['life_index']==2
            if expected=='SUMMON':assert hits[0]['payload']['result']['count']==3
        print('BUILTIN_WITCH_PASS',name)
    finally:t.close()


for kind in ('COMMAND','REVIVE','SUMMON'):run(kind)
run(None,stock=0)
run(None,external=True)
run(None,enabled=[])
