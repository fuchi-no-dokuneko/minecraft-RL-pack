import json,math
from pathlib import Path
from portal_fixture import PortalWorld

t=PortalWorld('a','dimension-reset-trace');out={}
try:
    f=t.prepare();item=dict(item_id='minecraft:magenta_concrete',count=1)
    t.call('Reset',dict(config=dict(initial_stock=[item])))
    t.step(1,[dict(f,operation=dict(action_type='storage',args=dict(operation='withdraw',human_r_uuid=f['actor_uuid'],item=item)))])
    t.step(100,[f]);t.step(10,[dict(f,move=dict(world_dx=0,world_dz=1))])
    actor=t.actor('human_r');assert actor['dimension_id']=='minecraft:the_nether'
    x,y,z=map(math.floor,actor['position'])
    region=dict(dimension_id=actor['dimension_id'],xmin=x-2,ymin=y-1,zmin=z-2,xmax=x+3,ymax=y+1,zmax=z+3)
    page=t.call('GetRegionSnapshot',dict(region=region,fields=['blocks'],required_fields=['blocks']))
    blocks={tuple(r['position']):r['state']['block_id'] for r in page['records']}
    candidates=[p for p,b in blocks.items() if p[1]==y and b=='minecraft:air' and
        blocks.get((p[0],y-1,p[2])) in {'minecraft:obsidian','minecraft:netherrack','minecraft:blackstone','minecraft:basalt'}
        and (p[0],p[2])!=(x,z)]
    target=min(candidates,key=lambda p:(math.dist(p,(x,y,z)),p));bx,by,bz=target
    box=dict(dimension_id=actor['dimension_id'],xmin=bx,ymin=by,zmin=bz,xmax=bx+1,ymax=by+1,zmax=bz+1)
    def block():return t.call('GetRegionSnapshot',dict(region=box,fields=['blocks'],required_fields=['blocks']))
    out.update(actor=actor,before=block(),target=target)
    t.step(1,[dict(f,operation=dict(action_type='player_interact',args=dict(operation_id='interact_block',x=bx,y=by-1,z=bz,face='UP')))])
    out['placed']=block();assert out['placed']['records'][0]['state']['block_id']==item['item_id']
    t.call('Reset');t.step(100,[f]);assert t.actor('human_r')['dimension_id']=='minecraft:the_nether'
    out['after']=block();actual=out['after']['records'][0]['state']['block_id']
    out.update(expected='minecraft:air',actual=actual,status='PASS' if actual=='minecraft:air' else 'FAIL')
    assert out['status']=='PASS','RESET_LEFT_NETHER_TERRAIN'
    print('NATIVE_NETHER_PLACEMENT_RESET_PASS')
except Exception as error:out.setdefault('status','FAIL');out['error']=repr(error);raise
finally:t.close();Path('fan-out/dimension-reset-result.json').write_text(json.dumps(out,indent=2))
