import json,subprocess,time,sys
from pathlib import Path
from camera_fixture import CameraWorld

t=CameraWorld(sys.argv[1] if len(sys.argv)>1 else 'a','camera-revival-native');views=[]
sword=dict(item_id='minecraft:diamond_sword',count=1)
def capture(label):
    path=f'/mnt/agnet/AI-agent-media/process-cache/minecraft-seven-modules/camera-{label}.png'
    subprocess.run(['/mnt/agnet/AI-agent/Common-script/pc-capscreen',path],check=True)

try:
    blocks=[dict(x=-1,y=y,z=z,block='minecraft:stone') for y in [64,65] for z in [-13,-12]]
    t.call('Reset',dict(scene='gameplay',actors=[
        dict(key='target',species='witch_r',x=.5,z=-12.5),
        dict(key='caster',species='witch_r',x=-4.5,z=-14),
        dict(key='human',species='human_r',x=2.5,z=-12.5)],
        config=dict(day_minutes=600,initial_stock=[sword],scene_blocks=blocks,pickup_species=[])))
    t.call('SetConfig',dict(mode='SPRINT'))
    target,caster,human=[t.control(a['actor_uuid']) for a in t.world['actors']]
    t.item(human,sword);t.step(61)
    views.append(t.view(mode='tracking',actor_uuid=target['actor_uuid'],offset=[0,4.5,-4]))
    old=views[-1]['actors'][0]
    capture('alive')
    for _ in range(6):
        t.step(21,[dict(human,operation=dict(action_type='attack',args=dict(target_actor_uuid=target['actor_uuid'])))])
        state=next(a for a in t.world['actors'] if a['actor_uuid']==target['actor_uuid'])
        if state['life_state']=='DEAD':break
    assert state['life_state']=='DEAD',state
    views.append(t.rendered());assert views[-1]['actors'][0]['life_state']=='DEAD'
    capture('dead')
    t.step(20,[dict(caster,operation=dict(action_type='cast_potion',args=dict(
        potion_kind='REVIVE',launch_direction=dict(x=.8,y=-.6,z=0))))])
    views.append(t.rendered());new=views[-1]['actors'][0]
    assert new['actor_uuid']==old['actor_uuid'] and new['life_index']==old['life_index']+1
    assert new['entity_uuid']!=old['entity_uuid'] and new['life_state']=='ALIVE'
    assert all(v['camera_id']=='uat' for v in views)
    # Let native visual effects finish in PLAY before the presentation capture.
    t.call('SetConfig',dict(mode='PLAY'));time.sleep(2.5)
    t.call('SetConfig',dict(mode='FROZEN'));views.append(t.rendered())
    capture('revived')
    print('NATIVE_CAMERA_DEATH_REVIVAL_LOGICAL_TRACKING_PASS')
finally:
    Path('fan-out/camera-revival-views.json').write_text(json.dumps(views,indent=2))
    t.close()
