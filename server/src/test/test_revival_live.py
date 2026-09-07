from test_control_live import submit

def test_revival_identity_and_consumed_record(live):
    original=live.call('Observe',actor_id='monster')['data']
    live.call('Fixture',data={'op':'damage','actor_id':'monster','amount':100})
    lease=live.control('advanced')
    state=live.observe()
    def revive(sequence):
        return live.call('SubmitAction',episode_id=state['data']['episode_id'],
          expected_tick=live.observe()['tick'],action={'actor_id':'advanced','lease':lease,
          'sequence':sequence,'kind':'ability','ability':'resurrect','target_id':'monster'})
    assert revive(1)['ok']
    live.step(1)
    actor=live.call('Observe',actor_id='monster')['data']
    assert actor['actor_id']==original['actor_id'] and actor['uuid']!=original['uuid']
    assert actor['health']==10 and actor['revivals']==1
    live.step(20)
    before=live.call('Observe',actor_id='advanced')['data']
    assert revive(2)['code']=='RECORD_CONSUMED'
    assert live.call('Observe',actor_id='advanced')['data']==before
