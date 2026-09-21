import json,sys
from pathlib import Path
from mc_platform.instances import InstanceManager
from portal_fixture import PortalWorld
from portal_navigation import return_home,item_region,walk_to


retain=len(sys.argv)>1 and sys.argv[1]=='retain'
label='unloaded-retain' if retain else 'unloaded-reset'
t=PortalWorld('a',label+'-before');out=dict(retain=retain)
try:
    f=t.prepare();item=dict(item_id='minecraft:diamond',count=1)
    t.call('Reset',dict(config=dict(initial_stock=[item],pickup_species=[])))
    t.step(1,[dict(f,operation=dict(action_type='storage',args=dict(operation='withdraw',human_r_uuid=f['actor_uuid'],item=item)))])
    t.step(100,[f]);entry=t.actor('human_r')['position']
    assert t.actor('human_r')['dimension_id']=='minecraft:the_nether'
    t.step(10,[dict(f,move=dict(world_dx=0,world_dz=-1))])
    region=item_region(t.actor('human_r')['position'])
    t.step(1,[dict(f,look=dict(yaw=180,pitch=0),operation=dict(action_type='player_interact',args=dict(operation_id='drop',all=True)))])
    t.step(20,[f]);query=dict(region=region,fields=['items'],required_fields=['items'])
    def items():
        page=t.call('GetRegionSnapshot',query)
        return [r for r in page['records'] if r.get('item',{}).get('item_id')=='minecraft:diamond']
    before=items();assert len(before)==1;out['before']=before
    return_home(t,f,entry);old=t.world.copy();t.close();t=None
    manager=InstanceManager(Path.cwd());manager.stop('a');manager.start('a',25565,'full')
    t=PortalWorld('a',label+'-after');assert t.world['incarnation']==old['incarnation']+1
    assert t.world['episode_id']==old['episode_id']
    out['unloaded']=t.call('GetRegionSnapshot',query,code='OBSERVATION_UNAVAILABLE')
    if not retain:t.call('Reset')
    f=t.acquire('human_r')
    if retain:
        home=t.actor('human_r')['position']
        t.step(10,[dict(f,move=dict(world_dx=0,world_dz=1))]);t.step(20,[f]);walk_to(t,f,home)
    t.step(100,[f])
    assert t.actor('human_r')['dimension_id']=='minecraft:the_nether'
    after=items();out.update(after=after,world=t.world.copy())
    if retain:
        assert len(after)==1 and after[0]['entity_uuid']==before[0]['entity_uuid']
    else:
        assert not after,'RESET_RELOADED_OLD_NETHER_ITEM'
        out['removals']=[e for e in t.events() if e['event_type']=='ADMIN_REMOVE']
        assert any(e['payload']['entity_uuid']==before[0]['entity_uuid'] for e in out['removals'])
    out['status']='PASS'
    print('NATIVE_UNLOADED_NETHER_ENTITY_RESET_PASS')
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    if t:t.close()
    Path('fan-out/'+label+'-result.json').write_text(json.dumps(out,indent=2))
