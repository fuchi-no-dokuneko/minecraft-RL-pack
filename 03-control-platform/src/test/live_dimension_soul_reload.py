import json
from pathlib import Path
from mc_platform.instances import InstanceManager
from portal_fixture import PortalWorld
from dimension_soul_case import prepare,orbs

t=PortalWorld('a','dimension-soul-reload-before');out={}
try:
    frame,actor=prepare(t)
    t.step(1,[dict(frame,operation=dict(action_type='drop_souls',args=dict(amount=1)))])
    before=orbs(t,'minecraft:the_nether',actor['position']);assert len(before)==1 and before[0]['soul_count']==1
    old=dict(t.world);out.update(before=before,world_before=old)
    t.close();t=None
    manager=InstanceManager(Path.cwd());manager.stop('a');started=manager.start('a',25565,'full')
    print('NETHER_SOUL_RELOAD_STARTING',started['incarnation'],flush=True)
    t=PortalWorld('a','dimension-soul-reload-after')
    after=orbs(t,'minecraft:the_nether',actor['position']);out.update(after=after,world_after=t.world.copy())
    assert t.world['incarnation']==old['incarnation']+1 and t.world['episode_id']==old['episode_id']
    assert t.world['tick']==old['tick'] and t.world['load_kind']=='CLEAN_RELOAD'
    assert t.actor('human_r')['dimension_id']=='minecraft:the_nether'
    assert t.actor('human_r')['skills']['soul_balance']==4 and t.world['ground_souls']==1
    assert len(after)==1 and after[0]['soul_count']==1
    for key in ('entity_uuid','position','entity_age','attraction'):
        assert before[0][key]==after[0][key],key
    assert before[0]['nbt'].get('Motion')==after[0]['nbt'].get('Motion')
    t.call('Reset');out['reset_world']=t.world.copy();assert t.world['ground_souls']==0
    frame=t.acquire('human_r');t.step(100,[frame])
    assert t.actor('human_r')['dimension_id']=='minecraft:the_nether'
    out['reset']=orbs(t,'minecraft:the_nether',actor['position'])
    assert not out['reset'] and t.world['ground_souls']==0
    out['status']='PASS';print('NATIVE_NETHER_SOUL_RELOAD_IDENTITY_MOTION_RESET_PASS')
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    if t:t.close()
    Path('fan-out/dimension-soul-reload-result.json').write_text(json.dumps(out,indent=2))
