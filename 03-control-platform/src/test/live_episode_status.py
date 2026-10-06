"""Native Reset clears aborted/terminal metadata without erasing episode history."""
import json
from pathlib import Path
from live_session import LiveWorld

t=LiveWorld('a','episode-status-trace');out={}
def status(reply,value):
    assert reply['observation']['episode_status']==value,reply
    current=next(w for w in t.client.worlds() if w['world_uuid']==t.world['world_uuid'])
    assert current['episode_status']==value,current
def history(episode):
    r=t.client.http.get(f"/api/episodes/{t.world['world_uuid']}/{t.world['incarnation']}/{episode}")
    r.raise_for_status();return r.json()['episode']
try:
    first=t.call('Reset',dict(scene='castle_smoke',seed=11,stop_spec=dict(castle_success=False,tick_limit=100)))
    status(first,'RUNNING');prior=t.world['episode_id']
    second=t.call('Reset',dict(stop_spec=dict(castle_success=False,tick_limit=1)))
    status(second,'RUNNING');limited=t.world['episode_id']
    out['aborted']=history(prior);assert out['aborted']['status']=='ABORTED'
    end=t.step(10);assert end['truncated'] and end['actual_ticks']==1
    status(end,'TRUNCATED');status(t.call('Observe'),'TRUNCATED')
    out['terminal']=history(limited);assert out['terminal']['status']=='TRUNCATED'
    latest=t.call('Reset');status(latest,'RUNNING');status(t.call('Observe'),'RUNNING')
    assert history(limited)==out['terminal']
    out.update(status='PASS',world_uuid=t.world['world_uuid'],episode_id=t.world['episode_id'],tick=t.world['tick'])
    print('NATIVE_RESET_EPISODE_STATUS_AND_HISTORY_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    t.close();Path('fan-out/episode-status-result.json').write_text(json.dumps(out,indent=2))
