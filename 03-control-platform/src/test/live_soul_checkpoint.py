import json
from pathlib import Path
from mc_platform.instances import InstanceManager
from gameplay_probe import GameplayProbe
from soul_water_case import reset,state
from boat_state import equal

t=GameplayProbe('b','soul-checkpoint-before-trace');states={}
path=Path('fan-out/soul-checkpoint-result.json')
try:
    reset(t);t.advance(100);states['before']=state(t)
    old=dict(t.world);t.close();t=None
    manager=InstanceManager(Path.cwd());composition=manager.status('b')['composition']
    manager.stop('b');instance=manager.start('b',25566,composition)
    print('SOUL_CHECKPOINT_RESTART',instance['incarnation'],flush=True)
    t=GameplayProbe('b','soul-checkpoint-after-trace');states['restored']=state(t)
    assert t.world['incarnation']==old['incarnation']+1
    assert t.world['episode_id']==old['episode_id'] and t.world['load_kind']=='CLEAN_RELOAD'
    assert equal(states['before'],states['restored']),(states['before'],states['restored'])
    t.acquire();t.call('SetConfig',dict(mode='SPRINT'));t.advance(300)
    states['continued']=state(t);t.release_actors();reset(t);t.advance(300)
    states['replay']=state(t)
    assert equal(states['continued'],states['replay']),(states['continued'],states['replay'])
    result=dict(status='PASS',world_uuid=t.world['world_uuid'],incarnation=t.world['incarnation'],
        original_episode=old['episode_id'],replay_episode=t.world['episode_id'],states=states)
    print('NATIVE_SOUL_WATER_RELOAD_MOTION_REPLAY_PASS',flush=True)
except Exception as error:
    result=dict(status='FAIL',error=repr(error),states=states);raise
finally:
    path.write_text(json.dumps(result,indent=2))
    if t is not None:t.close()
