def submit(live,lease,sequence=1,**action):
    state=live.observe()
    return live.call('SubmitAction',expected_tick=state['tick'],
      episode_id=state['data']['episode_id'],action={
      'actor_id':'human','lease':lease,'sequence':sequence,**action})

def test_frozen_input_and_handoff(live):
    lease=live.control();before=live.call('Observe',actor_id='human')['data']
    r=submit(live,lease,kind='move',dx=1);assert r['ok'],r
    queued=live.call('Observe',actor_id='human')['data']
    assert queued['x']==before['x']
    live.call('ReleaseControl',actor_id='human',data={'lease':lease})
    new=live.control(owner='MCP')
    assert not submit(live,lease,2,kind='move',dx=1)['ok']
    live.step(1)
    after=live.call('Observe',actor_id='human')['data']
    assert after['x']==before['x']
    assert new!=lease

def test_competing_control(live):
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(2) as pool:
        replies=list(pool.map(lambda owner:live.call('AcquireControl',actor_id='human',controller=owner),['RL','HUMAN']))
    assert sum(r['ok'] for r in replies)==1
    assert any('CONTROL_OCCUPIED' in r['code'] for r in replies)

def test_reject_unknown_actor_and_admin(live):
    assert live.call('Observe',actor_id='missing')['code']=='UNKNOWN_ACTOR'
    lease=live.control()
    for kind in ['creative_mode','console_command']:
        assert submit(live,lease,kind=kind)['code']=='UNSUPPORTED_ACTION'
