import json
from pathlib import Path


sources=['native','gym','mcp','program','deployment','builtin'];results={}
for source in sources:
    path=Path('fan-out')/(source+'-revive-parity-result.json');r=json.loads(path.read_text())
    assert r['status']=='PASS';case=r if source=='builtin' else r['cases'][1]
    before,after,events=case['before'],case['after'],case['events']
    caster,target=after['actors'][:2];old=before['actors'][1]
    codes=[e['payload']['code'] for e in events if e['event_type']=='SPAWN_ATTEMPT' and e['payload']['source']=='REVIVE']
    canonical=dict(kind='REVIVE',resource_spent=before['actors'][0]['skills']['potions']['REVIVE']-caster['skills']['potions']['REVIVE'],
        health=target['health'],max_health=target['max_health'],life_delta=target['life_index']-old['life_index'],
        logical_identity_preserved=target['actor_uuid']==old['actor_uuid'],entity_replaced=target['entity_uuid']!=old['entity_uuid'],
        codes=codes,events={kind:sum(e['event_type']==kind for e in events) for kind in ('POTION_THROW','POTION_HIT','REVIVED')})
    assert canonical['codes']==['OK'] and canonical['resource_spent']==canonical['life_delta']==1
    results[source]=dict(canonical=canonical,world_uuid=after['world_uuid'],episode_id=after['episode_id'],
        tick=after['tick'],evidence=str(path),launches=[e for e in events if e['event_type']=='POTION_THROW'])
expected=results['native']['canonical'];assert all(r['canonical']==expected for r in results.values())
out=dict(status='PASS',sources=results,scope='Successful REVIVE effect parity across six sources; AI chooses timing/trajectory. Five external sources additionally compare blocked cases and exact launch parameters.')
Path('fan-out/six-source-revive-result.json').write_text(json.dumps(out,indent=2))
print('SIX_SOURCE_REVIVE_HEALTH_RESOURCE_IDENTITY_EVENTS_PASS')
