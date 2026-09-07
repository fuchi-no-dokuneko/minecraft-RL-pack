from test_control_live import submit

def test_ten_shots_and_refusals(live):
    live.call('Fixture',data={'op':'actor','actor_id':'advanced','health':100,'fixed_target':True})
    lease=live.control();before=live.call('Observe',actor_id='human')['data']['ammo']
    for i in range(10):
        shot=submit(live,lease,i+1,kind='shoot',target_id='advanced')
        assert shot['ok'],shot
        live.step(5)
    after=live.call('Observe',actor_id='human')['data']
    assert before-after['ammo']==10
    assert after['inventory'][1]['count']==10
    assert after['equipment']['mainhand']['damage']==10
    events=live.observe()['data']['events']
    assert len([e for e in events if e['type']=='shot'])==10
    assert len([e for e in events if e['type']=='hit' and e['details'].get('projectile_uuid')])==10
    live.call('Fixture',data={'op':'actor','actor_id':'human','ammo':0})
    assert submit(live,lease,11,kind='shoot',target_id='advanced')['code']=='NO_AMMO'

def test_cooldown_refuses_without_sequence_change(live):
    lease=live.control()
    assert submit(live,lease,kind='ability',ability='summon')['ok']
    live.step(1)
    before=live.call('Observe',actor_id='human')['data']
    r=submit(live,lease,2,kind='ability',ability='summon')
    assert r['code']=='ABILITY_COOLDOWN',r
    after=live.call('Observe',actor_id='human')['data']
    assert before==after

def test_gun_cooldown_is_atomic(live):
    lease=live.control();assert submit(live,lease,kind='shoot',target_id='advanced')['ok']
    live.step(1);before=live.observe()['data']['actors']
    assert submit(live,lease,2,kind='shoot',target_id='advanced')['code']=='COOLDOWN'
    assert live.observe()['data']['actors']==before

def test_item_craft_equip_drop(live):
    live.call('Fixture',data={'op':'materials','actor_id':'human'})
    lease=live.control()
    for sequence,kind in enumerate(['craft','equip','unequip','drop'],1):
        r=submit(live,lease,sequence,kind=kind);assert r['ok'],r
        live.step(1)
        state=live.call('Observe',actor_id='human')['data']
        if kind=='craft':assert state['inventory'][0]['id']=='minecraft_rl:gun'
        if kind=='equip':assert state['equipment']['mainhand']['id']=='minecraft_rl:gun'
        if kind=='drop':assert state['inventory'][0]['count']==0
