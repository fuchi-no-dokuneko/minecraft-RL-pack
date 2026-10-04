from live_session import LiveWorld

t=LiveWorld('a','mc185-transactions')
try:
    actors=[dict(key=k,species='human_r',x=x,z=-13.5,souls=n)
        for k,x,n in [('sender1',-3.5,1),('sender2',.5,1),('recipient',3.5,2147483646)]]
    t.call('Reset',dict(scene='gameplay',actors=actors))
    frames=[]
    for actor in t.world['actors'][:2]:
        lease=t.call('AcquireActor',dict(actor_uuid=actor['actor_uuid'],controller_id='bugfix'))
        frame=dict(actor_uuid=actor['actor_uuid'],actor_session_id=lease['actor_session_id'])
        t.leases.append(frame)
        frames.append(dict(frame,operation=dict(action_type='trade_souls',args=dict(
            recipient_actor_uuid=t.world['actors'][2]['actor_uuid'],amount=1))))
    before=[a['skills']['soul_balance'] for a in t.world['actors']]
    t.step(1,frames,code='NO_CAPACITY');t.call('Observe')
    assert t.world['tick']==0 and [a['skills']['soul_balance'] for a in t.world['actors']]==before
    t.step(1,frames[:1]);assert [a['skills']['soul_balance'] for a in t.world['actors']]==[0,1,2147483647]
    t.call('SetConfig',dict(mode='PLAY'))
    t.call('ReleaseEnvironment',dict(mode='INVALID'),code='CONFIG_INVALID')
    t.call('Observe');assert t.world['mode']=='PLAY'
    t.call('SetConfig',dict(mode='FROZEN'))
    old=t.call('Observe')['observation'];t.step(10)
    current=dict(t.world)
    retained=t.call('Observe',dict(snapshot_id=old['snapshot_id'],tick=old['tick']))
    assert retained['observation']==old
    assert next(w for w in t.client.worlds() if w['world_uuid']==current['world_uuid'])['tick']==current['tick']
    t.world.update(current)
    result=t.call('Step',dict(expected_tick=t.world['tick'],n_ticks=1,actions=[],
        observation=dict(required_fields=['blocks'])),code='OBSERVATION_UNAVAILABLE')
    assert result['actual_ticks']==1 and result['missing_fields']==['blocks'] and 'reward' not in result
    print('BUG_01_02_09_NATIVE_PASS')
finally:t.close()
