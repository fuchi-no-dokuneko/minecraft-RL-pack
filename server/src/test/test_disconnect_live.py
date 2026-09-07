import time
from lab.rpc import Client

def test_connection_loss_clears_lease_and_pending_actions(live):
    owner=Client(live.instance);state=owner.call('Observe')
    result=owner.call('AcquireControl',actor_id='human',controller='HUMAN',
      data={'connection_bound':True,'disconnect_policy':'FROZEN'})
    assert result['ok'],result
    before=live.call('Observe',actor_id='human')['data']
    queued=owner.call('SubmitAction',episode_id=state['data']['episode_id'],expected_tick=state['tick'],
      action={'actor_id':'human','lease':result['data']['lease'],'sequence':1,'kind':'move','dx':1})
    assert queued['ok'];owner.close()
    deadline=time.monotonic()+5
    while True:
        observed=live.observe()
        actor=next(a for a in observed['data']['actors'] if a['actor_id']=='human')
        if not actor['lease']:break
        assert time.monotonic()<deadline,'DISCONNECT_NOT_OBSERVED'
        time.sleep(.05)
    assert actor['x']==before['x'] and observed['tick']==state['tick']
    assert observed['data']['mode']=='FROZEN'
    assert any(e['type']=='control_disconnected' for e in observed['data']['events'])
    live.control(owner='RL');live.step(1)
    assert live.call('Observe',actor_id='human')['data']['x']==before['x']
