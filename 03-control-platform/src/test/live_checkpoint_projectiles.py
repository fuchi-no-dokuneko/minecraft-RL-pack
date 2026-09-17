from checkpoint_probe import CheckpointProbe,compare,save

t=CheckpointProbe('b','checkpoint-flight-prepare')
try:
    gun=dict(item_id='mc:tnt_cannon',count=1)
    t.call('Reset',dict(scene='gameplay',config=dict(initial_stock=[gun],pickup_species=[]),actors=[
        dict(key='r',species='human_r',x=8,z=-14),dict(key='w',species='witch_r',x=-12,z=-14)]))
    human=t.acquire('human_r');witch=t.acquire();t.item(human,gun)
    t.step(1,[dict(human,look=dict(yaw=0,pitch=-90),operation=dict(action_type='fire_tnt',args={})),
        dict(witch,operation=dict(action_type='cast_potion',args=dict(potion_kind='SUMMON',
            launch_direction=dict(x=0,y=1,z=0))))])
    before=t.capture();save('checkpoint-flight-before',before)
    shots=before['world']['tnt_projectiles'];assert len(shots)==1 and shots[0]['travelled']==2
    events=t.call('GetEvents')['events'];assert not any(e['event_type']=='POTION_HIT' for e in events)
    throw=next(e for e in events if e['event_type']=='POTION_THROW')
    t=t.restart('checkpoint-flight-restored');after=t.capture();save('checkpoint-flight-after',after)
    compare(before,after);assert after['world']['tnt_projectiles']==shots
    t.acquire('human_r');t.acquire();t.call('SetConfig',dict(mode='SPRINT'));t.step(60)
    events=t.call('GetEvents')['events']
    hits=[e for e in events if e['event_type']=='POTION_HIT' and e['payload']['request_id']==throw['payload']['request_id']]
    removals=[e for e in events if e['event_type']=='TNT_REMOVED']
    assert len(hits)==1,hits
    assert len(removals)==1 and removals[0]['payload']['travelled']==100
    assert removals[0]['payload']['reason']=='RANGE' and removals[0]['payload']['request_id']==shots[0]['request_id']
    assert not t.world['tnt_projectiles'] and len(t.world['actors'])==5
    assert len({e['event_id'] for e in events})==len(events)
    save('checkpoint-flight-result',dict(status='PASS',potion_hit=hits[0],tnt_removed=removals[0],
        actors=len(t.world['actors']),events=len(events)))
    print('NATIVE_POTION_TNT_RESTART_CONTINUATION_PASS',flush=True)
finally:t.close()
