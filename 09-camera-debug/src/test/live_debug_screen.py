"""Native inventory plus debug identity; captured image still needs visual review."""
import time
from native_economy_fixture import setup
from inventory_probe import InventoryProbe
from native_ready import wait_view
from debug_probe import config,wait,save,screenshot
from debug_recording import start,stop

world=setup();p=InventoryProbe();out={};recording=None
try:
    wait_view(world_uuid=world['world_uuid'],incarnation=world['incarnation'],episode_id=world['episode_id'])
    p.menu(0);state=p.wait(lambda s:bool(s.get('lease')))
    actor=state['lease']['actor_uuid'];config(actor_uuid=actor)
    wait(state,actor=actor);before=p.read()
    p.keys.tap('e');out['inventory']=p.inventory()
    stepped=p.step();assert stepped['tick']==before['tick']+1
    wait_view(world_uuid=world['world_uuid'],episode_id=world['episode_id'],tick=stepped['tick'])
    out['debug_after_step']=wait(stepped,actor=actor)
    assert p.inventory()['open'];before=p.read()
    recording='debug-inventory-'+str(time.time_ns());start(recording)
    out['debug']=wait(actor=actor);time.sleep(3)
    out['image']=screenshot('debug-inventory')
    out['recording']=stop(recording);recording=None
    after=p.read()
    assert after['tick']==before['tick'] and after['actors']==before['actors']
    assert out['recording']['debug_ready_frames']>=20
    p.keys.tap('e');p.inventory(False)
    p.menu(sum(a['species'] in ('human_r','witch_r') for a in after['actors']))
    p.wait(lambda s:not s.get('lease'))
    out.update(status='PASS',visual_review='PENDING',world_uuid=world['world_uuid'],
        episode_id=world['episode_id'],tick=after['tick'])
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    if recording:stop(recording)
    p.close('debug-inventory');save('inventory',out)
