import json,time
from pathlib import Path
from gameplay_probe import GameplayProbe
from boat_fixture import reset,act
from boat_state import state,equal

t=GameplayProbe('b','boat-steering-trace');path=Path('fan-out/boat-steering-result.json');cycles=[]
try:
    for mode in ('FROZEN','SPRINT','SPRINT'):
        f,boat=reset(t,wide=True);boat=boat['entity_uuid']
        t.call('SetConfig',dict(mode=mode));t.step(1,[act(f,'interact_entity',entity_uuid=boat)])
        rows=[state(t,boat)];time.sleep(.7);assert equal(state(t,boat),rows[-1])
        for ticks in (1,10,100):
            before=rows[-1];t.step(ticks);row=state(t,boat);rows.append(row)
            assert row['tick']-before['tick']==ticks
            assert row['boat']['age']-before['boat']['age']==ticks
            assert row['actor']['entity_age']-before['actor']['entity_age']==ticks
            assert row['actor']['simulation_updates']-before['actor']['simulation_updates']==ticks
        before=rows[-1]
        t.step(20,[dict(f,look=dict(yaw=270,pitch=0),move=dict(world_dx=1,world_dz=0))]);row=state(t,boat);rows.append(row)
        assert row['boat']['position'][0]>before['boat']['position'][0]+1,(before,row)
        t.step(100);coast=state(t,boat);rows.append(coast)
        t.step(20,[dict(f,look=dict(yaw=270,pitch=0),move=dict(world_dx=-1,world_dz=0))]);row=state(t,boat);rows.append(row)
        assert row['boat']['position'][0]<coast['boat']['position'][0]-.1,(coast,row)
        yaw=row['boat']['rotation'][0]
        t.step(20,[dict(f,look=dict(yaw=270,pitch=0),move=dict(world_dx=0,world_dz=1))]);rows.append(state(t,boat))
        assert abs(rows[-1]['boat']['rotation'][0]-yaw)>5,rows[-1]
        t.step(10);rows.append(state(t,boat));time.sleep(.7);assert equal(state(t,boat),rows[-1])
        assert all(r['actor']['health']==20 for r in rows),rows
        cycles.append(dict(mode=mode,rows=rows))
        t.release_actors()
    assert equal(cycles[0]['rows'],cycles[1]['rows']) and equal(cycles[0]['rows'],cycles[2]['rows'])
    path.write_text(json.dumps(dict(status='PASS',world_uuid=t.world['world_uuid'],cycles=cycles),indent=2))
    print('NATIVE_BOAT_QUOTA_FORWARD_TURN_REVERSE_FREEZE_REPLAY_PASS',flush=True)
except Exception as error:
    path.write_text(json.dumps(dict(status='FAIL',error=repr(error),cycles=cycles),indent=2));raise
finally:t.close()
