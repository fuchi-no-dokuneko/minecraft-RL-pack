"""Restore the YAML world copy twice; compare real pasted blocks and actors."""
import gzip,json,time,hashlib
from pathlib import Path
from lab.scenario import build
from lab.rpc import Client

root=Path('evidence/scenario');root.mkdir(exist_ok=True);records=[]
box={'min':[-8,-61,-8],'max':[23,-54,23],'page_size':8192}
def snapshot(c):
    r=c.call('GetRegionSnapshot',data=box);assert r['ok'],r;records.append(r)
    actors=c.call('Observe')['data']['actors']
    return {'blocks':r['data']['blocks'],'actors':[{k:a[k] for k in ['actor_id','species_id','variant_id','x','y','z','health']} for a in actors]}
first=build('b');records.append(first);c=Client('b');before=snapshot(c)
events=first['result']['data']['events']
assert [e['details']['x'] for e in events if e['type']=='template_pasted']==[-5,10]
assert c.call('Fixture',data={'op':'actor','actor_id':'human','x':7,'z':7})['ok']
assert c.call('Fixture',data={'op':'moving_probe','x':7,'blue':True})['ok']
assert snapshot(c)!=before;c.close()
second=build('b');records.append(second);c=Client('b');after=snapshot(c)
assert before==after
export=c.call('Fixture',data={'op':'schematic_export'});assert export['ok'],export
file=Path(export['data']['file']);file.with_suffix('.valid.schem').write_bytes(file.read_bytes())
file.write_bytes(b'not a Sponge schematic')
error=c.call('Fixture',data={'op':'schematic_import'});assert not error['ok'] and 'SCHEMATIC_ERROR' in error['code'],error
assert snapshot(c)==after;c.close()
result={'pass':True,'world_reset_equal':True,'format_error':error,'first':first,'second':second,
 'records':records,'world_state_sha256':hashlib.sha256(json.dumps(after,sort_keys=True).encode()).hexdigest()}
with gzip.open(root/f'world-copy-template-reset-{time.time_ns()}.json.gz','wt') as f:json.dump(result,f)
print(json.dumps({'pass':True,'first_seconds':first['world_restore_and_start_seconds'],
 'second_seconds':second['world_restore_and_start_seconds'],'bytes':second['disk_bytes'],'format_error':error['code']}))
