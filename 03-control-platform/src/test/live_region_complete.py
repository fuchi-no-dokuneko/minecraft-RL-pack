import json
from pathlib import Path
from region_probe import RegionProbe,REGION,FIELDS,SWORD

t=RegionProbe('a','region-complete-trace');out={};path=Path('fan-out/region-complete-result.json')
try:
    t.setup();first=t.snapshot();rows=t.pages(first);assert first['gaps']==[]
    state=next(r['state'] for r in rows if r['kind']=='module_state')
    for key in ('world_uuid','incarnation','episode_id','tick','snapshot_id'):assert state[key]==first[key]
    assert state['episode_seed']==11 and state['spawn']['effects'][0]['multiplier']==2
    for key in ('random_streams','spawn_credit','economy_counters','occupancy_state','camera_config'):assert key in state
    stock=[r['stack'] for r in rows if r['kind']=='shared_storage_item']
    assert stock==t.call('GetStorage')['items']==[SWORD]
    progress=[r['progress'] for r in rows if r['kind']=='advancement' and r['actor_uuid']==t.frame['actor_uuid']]
    actual=[];cursor=0
    while cursor is not None:
        page=t.call('GetAdvancements',dict(actor_uuid=t.frame['actor_uuid'],cursor=cursor,page_size=256))
        actual.extend(page['advancements']);cursor=page['next_cursor']
    assert progress==actual and progress
    chest=next(r for r in rows if r['kind']=='block' and r['position']==[0,64,-12])
    assert chest['container']['Items'][0]['id']==SWORD['item_id']
    assert any(r['kind']=='scheduled_update' for r in rows)
    assert any(r['kind']=='entity' and r.get('actor',{}).get('species')=='witch_r' for r in rows)
    assert sum(r.get('soul_count',0) for r in rows)==2
    assert any(r.get('training_potion',{}).get('potion_kind')=='SUMMON' for r in rows)
    assert any(r.get('projectile',{}).get('actor_uuid')==t.frame['actor_uuid'] for r in rows)
    out['complete']=dict(meta=first,rows=rows)
    t.call('SetConfig',dict(mode='PLAY'));live=t.snapshot();t.call('SetConfig',dict(mode='FROZEN'))
    reference=t.pages(live);t.call('SetConfig',dict(mode='PLAY'))
    start=t.call('GetRegionSnapshot',dict(snapshot_id=live['snapshot_id'],cursor=0,page_size=31))
    paged=t.pages(start,31);t.call('SetConfig',dict(mode='FROZEN'))
    assert paged==reference and t.world['tick']>live['tick']
    out['playing']=dict(snapshot_tick=live['tick'],later_tick=t.world['tick'],records=len(paged),equal=True)
    missing=t.call('GetRegionSnapshot',dict(region=REGION,fields=['living_entities'],required_fields=['module_state','blocks']),code='OBSERVATION_UNAVAILABLE')
    assert set(missing['missing_fields'])=={'module_state','blocks'}
    out.update(status='PASS',missing=missing,fields=FIELDS,advancements=len(progress))
    print('NATIVE_REGION_FULL_FIELDS_MODULES_PLAY_PAGES_MISSING_PASS',len(rows),len(progress),flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    path.write_text(json.dumps(out,indent=2))
    t.call('SetConfig',dict(mode='FROZEN'));t.close()
