import json
from pathlib import Path
from live_session import LiveWorld

out={}
for name in ('a','b'):
    t=LiveWorld(name,'monitor-controls-fixture-'+name)
    try:
        actors=[dict(key='monitor-'+s,species=s,x=x,z=-12.5)
            for s,x in [('witch_r',.5),('human_r',4.5),('human_s',8.5)]]
        t.call('Reset',dict(scene='gameplay',actors=actors,config=dict(
            initial_stock=[dict(item_id='minecraft:iron_sword',count=1)])))
        out[name]=t.world
    finally:t.close()
Path('fan-out/monitor-controls-fixture.json').write_text(json.dumps(out,indent=2))
print('MONITOR_CONTROLS_TWO_NATIVE_WORLDS_READY')
