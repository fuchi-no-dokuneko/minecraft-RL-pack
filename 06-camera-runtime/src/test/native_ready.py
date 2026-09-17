import json
import time
from pathlib import Path


def wait_view(timeout=180,**expected):
    folder=Path('06-camera-runtime/data/uat')
    deadline=time.monotonic()+timeout
    while time.monotonic()<deadline:
        try:
            state=json.loads((folder/'input-state.json').read_text())
            view=json.loads((folder/'view.json').read_text())
            if all(state.get(k)==view.get(k) for k in ('world_uuid','incarnation','episode_id')) and view.get('rendered_ns') and all(view.get(k)==v for k,v in expected.items()):
                return state
        except (OSError,ValueError):pass
        time.sleep(.25)
    raise TimeoutError('Native view did not render the current world and episode')
