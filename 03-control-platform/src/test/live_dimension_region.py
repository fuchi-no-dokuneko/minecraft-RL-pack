import json
from pathlib import Path
from portal_fixture import PortalWorld
from dimension_region_probe import bounds,pages,occupancy

t=PortalWorld('a','dimension-region-trace');out={}
try:
    f=t.prepare();t.step(100,[f]);a=t.actor('human_r');out['actor']=a
    assert a['dimension_id']=='minecraft:the_nether'
    region=bounds(a);out['nether']=pages(t,region)
    out['overworld']=pages(t,dict(region,dimension_id='minecraft:overworld'))
    entities=[r['actor']['actor_uuid'] for r in out['nether']['rows'] if r.get('kind')=='entity' and 'actor' in r]
    assert a['actor_uuid'] in entities
    blocks=lambda name:{tuple(r['position']):r['state'] for r in out[name]['rows'] if r['kind']=='block'}
    assert blocks('nether')!=blocks('overworld')
    assert any(r['state']['block_id']=='minecraft:nether_portal' for r in out['nether']['rows'] if r['kind']=='block')
    out['occupancy']=occupancy(t)
    for d,count in [('overworld',0),('the_nether',1)]:
        assert out['occupancy'][d]['species']['human_r']['current_count']==count
    assert out['occupancy']['the_nether']['species']['human_r']['visited_count']>=1
    out['invalid_height']=t.call('GetRegionSnapshot',dict(region=dict(region,ymin=-1)),code='CONFIG_INVALID')
    out['status']='PASS';print('NATIVE_DIMENSION_REGION_PAGES_OCCUPANCY_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    Path('fan-out/dimension-region-result.json').write_text(json.dumps(out,indent=2));t.close()
