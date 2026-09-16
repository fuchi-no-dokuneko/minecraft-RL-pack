def set_config(live,data):
    return live.call('SetSpawnConfig',expected_tick=live.observe()['tick'],data=data)

def test_boxes_priority_weights_and_outside(live):
    assert set_config(live,{'scope':'global','frequency':10,'cap':100})['ok']
    box={'id':'east','min':[0,-60,10],'max':[23,-54,23]}
    assert set_config(live,{'scope':box,'frequency':2,'cap':80,'weights':{'humanoid':1,'sentinel':0}})['ok']
    overlap=live.call('GetSpawnConfig',data={'point':[3,-60,15]})['data']['effective']
    outside=live.call('GetSpawnConfig',data={'point':[-4,-60,15]})['data']['effective']
    assert overlap=={'region':'east','source':'scheduled','multiplier':20}
    assert outside=={'region':'west','source':'scheduled','multiplier':10}
    live.step(20)
    actors=live.observe()['data']['actors']
    east=[a for a in actors if a['source']=='scheduled' and 0<=a['x']<=23 and 10<=a['z']<=23]
    assert east and all(a['species_id']=='humanoid' for a in east)
    counts=live.call('GetSpawnConfig')['data']['ledger']['scheduled']
    assert counts['attempt']==counts['success'] and counts['success']>=4

def test_invalid_configuration_is_atomic(live):
    before=live.call('GetSpawnConfig')['data']
    for value,code in [({'frequency':-1},'INVALID_SPAWN_CONFIG'),
      ({'weights':{'missing':1}},'UNKNOWN_SPECIES'),
      ({'scope':{'id':'box','min':[0,-60,0],'max':[100,-54,10]}},'COORDINATES_OUT_OF_BOUNDS')]:
        reply=set_config(live,value);assert reply['code']==code,reply
        assert live.call('GetSpawnConfig')['data']==before
    assert live.call('SetSpawnConfig',data={'frequency':1})['code']=='MISSING_EXPECTED_TICK'
    assert live.call('SetSpawnConfig',expected_tick=live.observe()['tick']+1,data={'frequency':1})['code']=='TICK_CONFLICT'
