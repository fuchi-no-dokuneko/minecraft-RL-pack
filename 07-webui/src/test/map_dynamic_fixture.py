import json,os,subprocess
from pathlib import Path
from gameplay_probe import GameplayProbe,cell

t=GameplayProbe('b','map-dynamic-native-trace')
try:
    actors=[dict(key='map-walker',species='witch_r',x=-4.5,z=-12.5),
        dict(key='map-pen-w',species='witch_r',x=2.35,z=-12.65),
        dict(key='map-pen-h',species='human_r',x=2.65,z=-12.35)]
    blocks=cell(2,-13)+[dict(x=-2,y=64,z=-13,block='minecraft:campfire',properties=dict(lit='true'))]
    t.call('Reset',dict(scene='gameplay',seed=11,actors=actors,config=dict(
        scene_blocks=blocks,initial_potions=0,pickup_species=[])))
    t.call('SetConfig',dict(mode='SPRINT'))
    for a in t.world['actors']:
        r=t.call('AcquireActor',dict(actor_uuid=a['actor_uuid'],controller_id='map-uat'))
        t.leases.append(dict(actor_uuid=a['actor_uuid'],actor_session_id=r['actor_session_id']))
    Path('fan-out/map-dynamic-fixture.json').write_text(json.dumps(dict(world=t.world,env=t.env,leases=t.leases)))
    command=['03-control-platform/.local-tool-app/venv/bin/python','07-webui/src/test/run_gui.py',
        '07-webui/src/test/map_dynamic_gui.mjs']
    subprocess.run(command,env=dict(os.environ),check=True)
finally:t.close()
