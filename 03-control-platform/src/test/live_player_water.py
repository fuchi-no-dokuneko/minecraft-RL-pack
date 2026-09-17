import json,time
from pathlib import Path
from gameplay_probe import GameplayProbe
from water_fixture import reset,states
from boat_state import equal

t=GameplayProbe('b','player-water-trace');cycles=[];path=Path('fan-out/player-water-result.json')
try:
    for mode in ('FROZEN','SPRINT','SPRINT'):
        f=reset(t);t.call('SetConfig',dict(mode=mode));rows=[dict(tick=t.world['tick'],actors=states(t))]
        t.step(100);row=states(t)
        assert all(a['body']['submerged'] and a['body']['air']==200 for a in row.values()),row
        rows.append(dict(tick=t.world['tick'],actors=row));time.sleep(.4);t.call('Observe');assert equal(row,states(t))
        z=row['human_r']['position'][2]
        t.step(10,[dict(f,look=dict(yaw=0,pitch=0),move=dict(world_dx=0,world_dz=1,sprint=True))])
        row=states(t);assert row['human_r']['body']['swimming'] and row['human_r']['position'][2]>z+.2,row
        rows.append(dict(tick=t.world['tick'],actors=row))
        t.step(230);row=states(t);rows.append(dict(tick=t.world['tick'],actors=row))
        damage=[e for e in t.events() if e['event_type']=='DAMAGE']
        assert len(damage)==4 and [e['tick'] for e in damage]==[320,320,340,340],damage
        assert {e['payload']['actor_uuid'] for e in damage}=={a['actor_uuid'] for a in t.world['actors']}
        assert all(e['payload']['damage']==2 and e['payload']['damage_type']=='drown' for e in damage),damage
        t.step(160,[dict(f,move=dict(world_dx=0,world_dz=0,jump=True))])
        row=states(t);rows.append(dict(tick=t.world['tick'],actors=row))
        assert row['human_r']['body']['air']==300 and not row['human_r']['body']['submerged'],row
        time.sleep(.4);t.call('Observe');assert equal(row,states(t))
        cycles.append(dict(mode=mode,rows=rows,damage_events=damage));t.release_actors()
    assert equal(cycles[0]['rows'],cycles[1]['rows']) and equal(cycles[0]['rows'],cycles[2]['rows'])
    path.write_text(json.dumps(dict(status='PASS',world_uuid=t.world['world_uuid'],cycles=cycles),indent=2))
    print('NATIVE_HUMAN_R_S_OXYGEN_DROWNING_RECOVERY_FREEZE_REPLAY_PASS',flush=True)
except Exception as error:
    path.write_text(json.dumps(dict(status='FAIL',error=repr(error),cycles=cycles),indent=2));raise
finally:t.close()
