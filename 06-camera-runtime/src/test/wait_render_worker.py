"""Wait for an actual native view after a RenderWorker restart; no game steps."""
import json,sys
from pathlib import Path
from live_session import LiveWorld
from observer_readiness import ready

t=LiveWorld(sys.argv[1],'render-worker-restart');context=sys.argv[2]
try:
    before=t.world['tick'];episode=t.world['episode_id']
    ready(t,t.world['actors'][0]['actor_uuid'],[context])
    t.call('Observe')
    assert t.world['tick']==before and t.world['episode_id']==episode
    view=json.loads(Path(f'06-camera-runtime/data/{context}/view.json').read_text())
    Path('fan-out/render-worker-ready.json').write_text(json.dumps(dict(status='PASS',view=view),indent=2))
    print('RESTARTED_RENDER_WORKER_CURRENT_VIEW_READY',context,flush=True)
finally:t.close()
