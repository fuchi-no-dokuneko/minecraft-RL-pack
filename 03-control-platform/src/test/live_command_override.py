from gameplay_probe import GameplayProbe

t=GameplayProbe('b','command-override-native')
try:
    t.call('Reset',dict(scene='gameplay',actors=[dict(key='caster',species='witch_r',x=.5,z=-12.5)],
        config=dict(initial_potions=2,command_duration_ticks=30,day_minutes=600)))
    frame=t.acquire();t.call('SetConfig',dict(mode='SPRINT'))
    t.cast(frame,'COMMAND',(0,-1,0));t.step(8)
    first=[e for e in t.events() if e['event_type']=='POTION_HIT'][0]
    t.cast(frame,'COMMAND',(.6,-.8,0));t.step(8)
    hits=[e for e in t.events() if e['event_type']=='POTION_HIT'];assert len(hits)==2
    last=hits[-1];assert last['payload']['position']!=first['payload']['position']
    assert t.actor()['skills']['command_target']==last['payload']['position']
    event=last['payload']['result'][0];assert t.actor()['skills']['command_source_event_id']==event['event_id']
    assert event['event_seq']>first['payload']['result'][0]['event_seq']
    until=t.actor()['skills']['command_until'];before=t.actor()['position']
    t.step(2,[dict(frame,move=dict(world_dx=-1,world_dz=0,jump=False,sprint=False,sneak=False))])
    assert t.actor()['skills']['command_target']==last['payload']['position']
    assert t.actor()['position'][0]>=before[0]-1e-6,'External move overrode command target'
    t.advance(until-1);assert t.actor()['skills'].get('command_target')
    t.step(1);assert not t.actor()['skills'].get('command_target')
    expired=[e for e in t.events() if e['event_type']=='COMMAND_EXPIRED']
    assert len(expired)==1 and expired[0]['tick']==until
    start=t.actor()['position'][0]
    t.step(10,[dict(frame,move=dict(world_dx=-1,world_dz=0,jump=False,sprint=False,sneak=False))])
    assert t.actor()['position'][0]<start
    print('COMMAND_LAST_HIT_INPUT_PRECEDENCE_AND_EXPIRY_PASS')
finally:t.close()
