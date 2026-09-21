import json
from pathlib import Path
from live_session import LiveWorld

t=LiveWorld('a','identity-types-trace');out={};path=Path('fan-out/identity-types-result.json')
expected={kind+'_r':'minecraft:'+kind for kind in ('skeleton','zombie','witch','creeper')}
expected.update(human_r='minecraft:player',human_s='minecraft:player')
try:
    actors=[dict(key=kind,species=kind,x=-12.5+2*i,z=-14.5) for i,kind in enumerate(expected)]
    t.call('Reset',dict(scene='gameplay',actors=actors))
    page=t.call('GetRegionSnapshot',dict(fields=['living_entities'],required_fields=['living_entities']))
    rows=[r for r in page['records'] if 'actor' in r]
    assert len(rows)==6 and page['next_cursor'] is None
    mapping={r['actor']['species']:r['entity_type'] for r in rows};assert mapping==expected
    assert len({r['actor']['actor_uuid'] for r in rows})==6
    assert len({r['entity_uuid'] for r in rows})==6
    assert all(r['actor']['life_index']==1 and r['actor']['entity_uuid']==r['entity_uuid'] for r in rows)
    out.update(status='PASS',mapping=mapping,rows=rows,world_uuid=t.world['world_uuid'],episode_id=t.world['episode_id'])
    print('NATIVE_SIX_SPECIES_IDENTITY_TYPE_MAPPING_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:path.write_text(json.dumps(out,indent=2));t.close()
