from test_control_live import submit

def test_item_explicit_region_and_source_filter(live):
    assert live.call('Fixture',data={'op':'regulator','region':'east','sources':['natural'],'multiplier':3})['ok']
    lease=live.control();assert submit(live,lease,kind='ability',ability='region')['ok'];live.step(1)
    def effective(point,source):
        return live.call('GetSpawnConfig',data={'point':point,'source':source})['data']['effective']['multiplier']
    assert effective([12,-60,16],'natural')==3
    assert effective([12,-60,16],'scheduled')==1
    assert effective([0,-60,16],'natural')==1
    effect=live.call('GetSpawnConfig')['data']['effects'][0]
    assert effect['sources']==['natural'] and effect['bounds']['min']==[8,-60,10]

def test_skill_frequency_changes_game_tick_cooldown(live):
    r=live.call('SetSpawnConfig',expected_tick=live.observe()['tick'],
      data={'scope':'global','sources':['skill'],'frequency':2,'cap':100,'weights':{'humanoid':1}})
    assert r['ok'],r
    lease=live.control();tick=live.observe()['tick']
    assert submit(live,lease,kind='ability',ability='summon')['ok'];live.step(1)
    actor=live.call('Observe',actor_id='human')['data']
    assert actor['ability_ready']==tick+10
    assert submit(live,lease,2,kind='ability',ability='summon')['code']=='ABILITY_COOLDOWN'
    live.step(9)
    assert submit(live,lease,2,kind='ability',ability='summon')['ok'];live.step(1)
    children=[a for a in live.observe()['data']['actors'] if a['source']=='skill']
    assert len(children)==4 and all(a['species_id']=='humanoid' for a in children)

def test_grounded_jump_and_frozen_velocity(live):
    lease=live.control();live.step(3)
    before=live.call('Observe',actor_id='human')['data'];assert before['on_ground']
    assert submit(live,lease,kind='jump')['ok']
    waiting=live.call('Observe',actor_id='human')['data']
    assert waiting['y']==before['y'] and waiting['velocity']==before['velocity']
    live.step(1);after=live.call('Observe',actor_id='human')['data']
    assert after['y']>before['y']
    live.step(15);assert live.call('Observe',actor_id='human')['data']['on_ground']
