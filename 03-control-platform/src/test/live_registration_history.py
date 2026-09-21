import json
from pathlib import Path
import psutil
from mc_contracts.client import Client
from live_session import LiveWorld
from reconnect_probe import restart_platform,wait_reconciled
from registration_probe import prepare,events

out={};client=Client();t=None
try:
    before,instances=prepare();out.update(before=before,instances=instances)
    cursor=int(Path('03-control-platform/data/event-cursor.txt').read_text())
    out['restart']=restart_platform();after={}
    for name,world in before.items():
        after[name]=wait_reconciled(client,world)
        assert psutil.pid_exists(instances[name]['pid'])
        for key in ('world_uuid','incarnation','episode_id','tick','actors'):
            assert after[name][key]==world[key],(name,key)
    out['after']=after;ids={w['world_uuid'] for w in before.values()}
    initial=events(client,cursor,ids);out['registered']=initial
    for world in before.values():
        payload=initial[world['world_uuid']]['payload']
        assert payload['actors']==world['actors'] and payload['tick']==world['tick']
    t=LiveWorld('a','registration-after-control');frame=t.acquire();t.step(1,[frame])
    assert t.actor()['controller']=='EXTERNAL_WAIT'
    later=events(client,cursor,ids);assert later==initial
    t.call('Observe');assert t.world['tick']==1
    out.update(status='PASS',after_control=t.world,history_after=later)
    print('NATIVE_PLATFORM_RESTART_PRESERVES_JVMS_REGISTRATION_AND_EVENT_HISTORY_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    if t:t.close()
    client.close();Path('fan-out/registration-history-result.json').write_text(json.dumps(out,indent=2))
