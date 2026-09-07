import hashlib,json

def test_schema_pagination_and_hash(live):
    live.call('Fixture',data={'op':'circuits'})
    live.call('Fixture',data={'op':'turret','ammo':9})
    live.call('Fixture',data={'op':'lever','x':-6,'z':12,'powered':True})
    query={'min':[-8,-61,-8],'max':[23,-54,23],'page_size':1024}
    first=live.call('GetRegionSnapshot',data=query)
    assert first['ok'],first
    data=first['data'];blocks=list(data['blocks'])
    for page in range(1,8):
        result=live.call('GetRegionSnapshot',data={'snapshot_id':data['snapshot_id'],
          'page':page,'page_size':1024})
        assert result['ok'],result
        assert result['data']['snapshot_sha256']==data['snapshot_sha256']
        blocks.extend(result['data']['blocks'])
    value={key:data[key] for key in ['state','tick','min','max']};value['blocks']=blocks
    digest=hashlib.sha256(json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest()
    assert digest==data['snapshot_sha256']
    assert not data['gaps']
    assert len(data['state']['actors'])==3
    assert data['state']['pending_block_ticks']
    assert any('minecraft_rl:turret' in b['block_entity'] for b in blocks)
    unknown=live.call('GetRegionSnapshot',data={**query,'fields':['nonexistent_field']})
    assert unknown['code']=='UNKNOWN_FIELD:nonexistent_field'

def test_unloaded_region_and_tick_conflict(live):
    result=live.call('GetRegionSnapshot',data={'min':[20000,-60,20000],'max':[20001,-59,20001]})
    assert result['code']=='CHUNK_NOT_READY'
    result=live.call('GetRegionSnapshot',expected_tick=live.observe()['tick']+1,
      data={'min':[0,-60,0],'max':[1,-59,1]})
    assert not result['ok'] and 'TICK' in result['code']
