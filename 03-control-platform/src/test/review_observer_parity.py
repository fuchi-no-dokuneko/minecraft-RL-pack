"""Replay selected native state with project observers connected and disconnected."""
import json,sys
from pathlib import Path
from live_session import LiveWorld
from boat_state import equal

mode=sys.argv[1];t=LiveWorld('a','review-observer-'+mode);rows=[]
try:
    region=dict(dimension_id='minecraft:overworld',xmin=-48,xmax=48,zmin=-48,zmax=48,ymin=64,ymax=96)
    t.call('Reset',dict(scene='gameplay',seed=11,actors=[
        dict(key='near',species='witch_r',x=.5,z=-10.5),
        dict(key='far',species='witch_r',x=40.5,z=-10.5)],
        config=dict(world_region=region,initial_potions=0)))
    frame=t.acquire();t.call('SetConfig',dict(mode='SPRINT'))
    keys=('actor_uuid','species','life_state','life_index','position','velocity','yaw','pitch','health','entity_age')
    for dx,dz in [(1,0),(0,1),(-1,0),(0,-1),(0,0)]:
        t.step(10,[dict(frame,move=dict(world_dx=dx,world_dz=dz))])
        rows.append(dict(tick=t.world['tick'],day_cycle=t.world['day_cycle'],
            actors=[{k:a[k] for k in keys} for a in t.world['actors']],
            visited_cells=t.world['visited_cells'],ground_souls=t.world['ground_souls']))
    if mode=='off':
        before=json.loads(Path('fan-out/review-observer-on-state.json').read_text())
        assert equal(before,rows),'OBSERVER_CHANGED_SIMULATION'
    print('OBSERVER_'+mode.upper()+'_REPLAY_PASS',flush=True)
finally:
    t.close();Path('fan-out/review-observer-'+mode+'-state.json').write_text(json.dumps(rows,indent=2))
