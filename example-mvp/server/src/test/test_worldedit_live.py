def region(live):
    s=live.observe()
    r=live.call('GetRegionSnapshot',expected_tick=s['tick'],
      data={'min':[-5,-60,-5],'max':[0,-56,0],'page':0,'page_size':512})
    assert r['ok'],r
    return r['data']['blocks']

def test_schematic_round_trip(live):
    assert live.call('Fixture',data={'op':'chest'})['ok']
    before=region(live)
    export=live.call('Fixture',data={'op':'schematic_export'})
    assert export['ok'],export
    lease=live.control()
    live.call('Fixture',data={'op':'actor','actor_id':'human','x':-4,'z':-3})
    state=live.observe()
    dig=live.call('SubmitAction',expected_tick=state['tick'],episode_id=state['data']['episode_id'],
      action={'actor_id':'human','lease':lease,'sequence':1,'kind':'dig','dz':-1})
    assert dig['ok'],dig
    live.step(1);assert before!=region(live)
    restore=live.call('Fixture',data={'op':'schematic_import'})
    assert restore['ok'],restore
    assert before==region(live)

def test_snapshot_pages_survive_second_query(live):
    a=live.call('GetRegionSnapshot',data={'min':[-5,-60,-5],
      'max':[0,-56,0],'page':0,'page_size':20})
    assert a['ok'],a
    region(live)
    b=live.call('GetRegionSnapshot',data={'snapshot_id':a['data']['snapshot_id'],
      'page':1,'page_size':20})
    assert b['ok'],b
    assert b['data']['snapshot_id']==a['data']['snapshot_id']
