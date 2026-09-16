from test_control_live import submit

def test_inventory_movement_armor_and_pickup(live):
    live.call('Fixture',data={'op':'materials'})
    live.call('Fixture',data={'op':'identified_gear','equipment_id':'tracked-gear'})
    lease=live.control()
    for i,params in enumerate([
      {'kind':'inventory_move','slot':0,'target_slot':5},
      {'kind':'inventory_move','slot':5,'target_slot':0},
      {'kind':'drop','slot':0},
      {'kind':'pickup','slot':0,'target_id':'tracked-gear'},
      {'kind':'equip','slot':6},
      {'kind':'unequip','slot':6,'equipment_slot':'chest'}],1):
        r=submit(live,lease,i,**params);assert r['ok'],r
        live.step(1)
    actor=live.call('Observe',actor_id='human')['data']
    assert actor['inventory'][0]['equipment_id']=='tracked-gear'
    assert actor['inventory'][6]['id']=='minecraft_rl:vest'
    assert actor['equipment']['chest']['count']==0

def test_death_pickup_revival_does_not_duplicate(live):
    live.call('Fixture',data={'op':'identified_gear','actor_id':'monster','equipment_id':'unique-death-gear'})
    live.call('Fixture',data={'op':'actor','actor_id':'human','x':0,'z':3})
    live.call('Fixture',data={'op':'damage','actor_id':'monster','amount':100})
    lease=live.control()
    assert submit(live,lease,kind='pickup',target_id='unique-death-gear')['ok']
    live.step(1)
    state=live.observe();advanced=live.control('advanced')
    result=live.call('SubmitAction',expected_tick=state['tick'],episode_id=state['data']['episode_id'],
      action={'actor_id':'advanced','lease':advanced,'sequence':1,'kind':'ability','ability':'resurrect','target_id':'monster'})
    assert result['ok'],result
    live.step(1)
    actors=live.observe()['data']['actors']
    copies=sum(item['count'] for a in actors for item in a['inventory']+list(a['equipment'].values()) if item['equipment_id']=='unique-death-gear')
    assert copies==1
    region=live.call('GetRegionSnapshot',data={'min':[-2,-61,0],'max':[6,-55,8]})
    assert not any('unique-death-gear' in e['nbt'] for e in region['data']['state']['entities'])
