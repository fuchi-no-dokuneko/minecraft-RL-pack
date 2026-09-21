import json
from pathlib import Path
from portal_fixture import PortalWorld
from portal_assertions import verify

t=PortalWorld('a','portal-trace');out={}
try:
    f=t.prepare();out['initial']=t.world.copy()
    t.step(100,[f]);out['after']=t.world.copy();out['events']=t.events()
    verify(t,f,out['initial'],out)
    out['status']='PASS';print('NATIVE_PORTAL_DIMENSION_MOVEMENT_DISTANCE_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    Path('fan-out/portal-result.json').write_text(json.dumps(out,indent=2));t.close()
