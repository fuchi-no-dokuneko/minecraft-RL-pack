import json,sys
from pathlib import Path
from live_session import LiveWorld
from distance_motion import motion
from distance_selection import selection

t=LiveWorld(sys.argv[1] if len(sys.argv)>1 else 'b','distance-matrix-trace');path=Path('fan-out/distance-matrix-result.json')
path.unlink(missing_ok=True)
try:
    moved=motion(t);selected=selection(t)
    path.write_text(json.dumps(dict(status='PASS',world_uuid=t.world['world_uuid'],
        motion=moved,selection=selected),indent=2))
    print('NATIVE_DISTANCE_MOTION_TIES_SNAPSHOT_ERRORS_PASS',flush=True)
except Exception as error:
    path.write_text(json.dumps(dict(status='FAIL',error=str(error)),indent=2));raise
finally:t.close()
