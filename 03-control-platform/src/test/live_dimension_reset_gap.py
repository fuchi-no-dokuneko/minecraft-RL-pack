import json,sys
from pathlib import Path
from portal_fixture import PortalWorld
from dimension_reset_place import place

suffix='-reload' if '--reload' in sys.argv else ''
t=PortalWorld('a','dimension-reset'+suffix+'-trace');out={}
try:
    f=t.prepare();item=dict(item_id='minecraft:magenta_concrete',count=1)
    t.call('Reset',dict(config=dict(initial_stock=[item])))
    t.step(1,[dict(f,operation=dict(action_type='storage',args=dict(operation='withdraw',human_r_uuid=f['actor_uuid'],item=item)))])
    t.step(100,[f]);t.step(10,[dict(f,move=dict(world_dx=0,world_dz=1))])
    actor=t.actor('human_r');assert actor['dimension_id']=='minecraft:the_nether'
    box,detail=place(t,f);out.update(detail)
    def block():return t.call('GetRegionSnapshot',dict(region=box,fields=['blocks'],required_fields=['blocks']))
    out['placed']=block();assert out['placed']['records'][0]['state']['block_id']==item['item_id']
    if suffix:
        from dimension_reset_reload import restart
        t=restart(t);f=t.acquire('human_r');out['reloaded']=block()
        assert out['reloaded']['records'][0]['state']['block_id']==item['item_id']
    t.call('Reset');t.step(100,[f]);assert t.actor('human_r')['dimension_id']=='minecraft:the_nether'
    out['after']=block();actual=out['after']['records'][0]['state']['block_id']
    out.update(expected='minecraft:air',actual=actual,status='PASS' if actual=='minecraft:air' else 'FAIL')
    assert out['status']=='PASS','RESET_LEFT_NETHER_TERRAIN'
    print('NATIVE_NETHER_PLACEMENT_RESET_PASS')
except Exception as error:out.setdefault('status','FAIL');out['error']=repr(error);raise
finally:t.close();Path('fan-out/dimension-reset'+suffix+'-result.json').write_text(json.dumps(out,indent=2))
