def request(live,actor,lease,sequence=1,**action):
    s=live.observe()
    return live.call('SubmitAction',expected_tick=s['tick'],episode_id=s['data']['episode_id'],
      action={'actor_id':actor,'lease':lease,'sequence':sequence,**action})

def unchanged(live,actor,lease,code,**action):
    before=live.observe()['data']['actors']
    r=request(live,actor,lease,**action);assert r['code']==code,r
    assert live.observe()['data']['actors']==before

def test_breeding_resource_and_maturity_rejections(live):
    live.call('Fixture',data={'op':'actor','actor_id':'monster','species':'humanoid'})
    lease=live.control();live.call('Fixture',data={'op':'actor','actor_id':'human','resources':1})
    unchanged(live,'human',lease,'INSUFFICIENT_RESOURCES',kind='ability',ability='breed',target_id='monster')
    live.call('Fixture',data={'op':'actor','actor_id':'human','resources':10})
    assert request(live,'human',lease,kind='ability',ability='breed',target_id='monster')['ok']
    live.step(10)
    child=next(a for a in live.observe()['data']['actors'] if a['source']=='birth')
    monster=live.control('monster')
    unchanged(live,'monster',monster,'IMMATURE',kind='ability',ability='breed',target_id=child['actor_id'])

def test_population_and_summon_limits(live):
    live.call('Fixture',data={'op':'actor','actor_id':'monster','species':'humanoid'})
    lease=live.control();tick=live.observe()['tick']
    r=live.call('SetSpawnConfig',expected_tick=tick,data={'scope':'global','frequency':20,'cap':20})
    assert r['ok'];live.step(100)
    assert len(live.observe()['data']['actors'])==20
    unchanged(live,'human',lease,'POPULATION_CAP:20',kind='ability',ability='breed',target_id='monster')
    live.call('InitScenario',data={'seed':712367});lease=live.control()
    for sequence in [1,2]:
        assert request(live,'human',lease,sequence,kind='ability',ability='summon')['ok']
        live.step(21)
    unchanged(live,'human',lease,'SUMMON_CAP:4',sequence=3,kind='ability',ability='summon')
