import json
from pathlib import Path
from mc_platform.instances import InstanceManager
from portal_fixture import PortalWorld
from dimension_tnt_case import prepare,entities

t=PortalWorld('a','dimension-tnt-reload-before');out={}
try:
    prepare(t);shots=t.world['tnt_projectiles'];assert len(shots)==1
    before=shots[0];assert before['dimension_id']=='minecraft:the_nether'
    old=dict(t.world);out.update(before=before,world_before=old)
    t.close();t=None;manager=InstanceManager(Path.cwd());manager.stop('a')
    started=manager.start('a',25565,'full');print('TNT_RELOAD_STARTING',started['incarnation'],flush=True)
    t=PortalWorld('a','dimension-tnt-reload-after');shots=t.world['tnt_projectiles']
    assert len(shots)==1;after=shots[0];out.update(after=after,world_after=t.world.copy())
    assert before==after
    assert t.world['incarnation']==old['incarnation']+1 and t.world['episode_id']==old['episode_id']
    assert t.world['tick']==old['tick'] and t.world['load_kind']=='CLEAN_RELOAD'
    actual=entities(t,'minecraft:the_nether',after['position']);out['entities']=actual
    assert len(actual)==1 and actual[0]['entity_uuid']==after['entity_uuid']
    t.step(30);out['events']=t.events()
    hits=[e for e in out['events'] if e['event_type']=='TNT_HIT']
    assert len(hits)==1 and hits[0]['payload']['entity_uuid']==after['entity_uuid']
    assert hits[0]['payload']['dimension_id']=='minecraft:the_nether'
    assert not t.world['tnt_projectiles']
    out['status']='PASS';print('NATIVE_NETHER_TNT_RELOAD_IDENTITY_HIT_PASS')
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    if t:t.close()
    Path('fan-out/dimension-tnt-reload-result.json').write_text(json.dumps(out,indent=2))
