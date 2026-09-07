from test_control_live import submit

def test_summon_identity_and_expiry(live):
    lease=live.control();r=submit(live,lease,kind='ability',ability='summon')
    assert r['ok'],r
    live.step(1)
    actors=live.observe()['data']['actors']
    children=[a for a in actors if a['parent_id']=='human']
    assert len(children)==2
    assert all(a['source']=='skill' for a in children)
    live.step(60)
    assert not any(a['parent_id']=='human' for a in live.observe()['data']['actors'])

def test_birth_and_maturity(live):
    live.call('Fixture',data={'op':'actor','actor_id':'monster','species':'humanoid'})
    lease=live.control();r=submit(live,lease,kind='ability',ability='breed',target_id='monster')
    assert r['ok'],r
    before=live.observe()['tick'];live.step(10)
    children=[a for a in live.observe()['data']['actors'] if a['parents']]
    assert len(children)==1
    child=children[0]
    assert child['birth_tick']==before+10
    assert not child['mature']
    live.step(20)
    assert live.call('Observe',actor_id=child['actor_id'])['data']['mature']

def test_region_config_idempotent(live):
    tick=live.observe()['tick'];kwargs={'request_id':'spawn-config-once',
      'expected_tick':tick,'data':{'scope':'west','frequency':2,'cap':20}}
    one=live.call('SetSpawnConfig',**kwargs);two=live.call('SetSpawnConfig',**kwargs)
    assert one==two and one['ok']
    invalid=live.call('SetSpawnConfig',expected_tick=tick,data={'scope':'west','frequency':-1})
    assert invalid['code']=='INVALID_SPAWN_CONFIG'
