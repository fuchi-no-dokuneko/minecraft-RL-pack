import time
from native_economy_fixture import SWORD,ARMOR

def purchase(p,result):
    p.keys.tap('Escape');p.view(lambda v:not v['open']);p.menu(1)
    p.wait(lambda s:bool(s.get('lease')) and p.actor(s)['position'][0]==5.5);time.sleep(.4)
    p.button(3);p.view(lambda v:v['open'] and v['station']['kind']=='purchase')
    p.amount(5);p.queue();p.apply('NO_BUCKET');assert p.actor()['skills']['soul_balance']==40
    result['purchases']=[]
    for amount,balance,item in ((15,25,SWORD),(25,0,ARMOR)):
        p.amount(amount);p.queue();state=p.apply()
        assert p.actor(state)['skills']['soul_balance']==balance
        assert item in [s['stack'] for s in p.actor(state)['inventory']]
        transaction=state['transactions'][-1]['payload']
        assert transaction['resource_delta']==-amount and transaction['item_delta']==item
        result['purchases'].append(transaction)
    result['purchase_image']=p.capture('native-economy-purchase')
    before=p.actor();p.amount(10);p.queue();p.apply('INSUFFICIENT_RESOURCE')
    assert p.actor()['inventory']==before['inventory'] and p.actor()['skills']['soul_balance']==0
    p.queue();assert p.view()['busy']
    old=p.read()['episode_id'];reply=p.call('Reset');assert reply['code']=='OK'
    p.wait(lambda s:s['episode_id']!=old);p.view(lambda v:not v['open']);p.step()
    assert p.actor()['skills']['soul_balance']==40 and p.actor()['inventory']==[]
    assert p.read()['transactions']==[],'Queued pre-reset purchase executed'
    result['queued_reset_discard']=True
    before=p.read();old_actor=p.actor()['actor_uuid']
    reply=p.call('Reset',dict(actors=[dict(key='replacement',species='human_r',x=5.5,z=-12.5,souls=40)]))
    assert reply['code']=='OK'
    state=p.wait(lambda s:s['episode_id']!=before['episode_id'] and not s.get('lease'))
    assert state['env_session_id']==before['env_session_id']
    assert old_actor not in {a['actor_uuid'] for a in state['actors']}
    p.menu(0);p.wait(lambda s:bool(s.get('lease')));p.step()
    assert p.actor()['skills']['soul_balance']==40 and p.actor()['inventory']==[]
    result['removed_actor_reacquired']=True
