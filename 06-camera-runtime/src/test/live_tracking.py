import base64,json,sys
from pathlib import Path
from PIL import Image
from camera_fixture import CameraWorld

views=[]
for species in ['witch_r','human_r','human_s']:
    t=CameraWorld(sys.argv[1] if len(sys.argv)>1 else 'a',f'camera-{species}-native')
    try:
        t.call('Reset',dict(scene='gameplay',actors=[
            dict(key='background',species='zombie_r',x=-12.5,z=-12.5,yaw=0),
            dict(key=species,species=species,x=.5,z=-12.5,yaw=0)],config=dict(day_minutes=600)))
        t.call('SetConfig',dict(mode='SPRINT'))
        actor=t.actor(species);frame=t.acquire(species) if species!='human_s' else None
        t.step(1)
        for mode in ['fixed','first_person','third_person','tracking','top_down','free']:
            config=dict(mode=mode,actor_uuid=actor['actor_uuid'])
            if mode in {'fixed','free'}:
                config['pose']=dict(x=.5,y=68.5,z=-15.5,yaw=0,pitch=45,fov=50)
            elif mode=='tracking':config['offset']=[0,4.5,-4]
            views.append(t.view(**config))
            image=t.call('Observe',dict(observation=dict(rgb=True,camera_id='uat')))['frame']
            assert image['camera_pose']==views[-1]['camera_pose']
            assert image['tick']==t.world['tick']
            path=Path(f'fan-out/camera-{species}-{mode}.png')
            Image.frombytes('RGB',(256,256),base64.b64decode(image['rgb'])).save(path)
        if species=='witch_r':
            t.view(mode='tracking',actor_uuid=actor['actor_uuid'],offset=[0,4.5,-4])
            for _ in range(5):
                t.step(8,[dict(frame,move=dict(world_dx=1,world_dz=0))])
                views.append(t.rendered())
            def position(view):return next(a['position'][0] for a in view['actors'] if a['actor_uuid']==actor['actor_uuid'])
            assert position(views[-1])>position(views[-5])+1
            before=t.world['tick']
            public=t.client.call(t.world,'SetCamera',dict(camera_id='uat',mode='tracking',actor_uuid=actor['actor_uuid'],offset=[0,4.5,-4]))
            assert public['code']=='OK' and public['applied_tick']==before
            t.trace.append(dict(operation='SetCamera_without_environment_lease',result=public))
            t.call('SetCamera',dict(camera_id='uat',mode='wrong'),code='CONFIG_INVALID')
            t.call('Observe');assert t.world['tick']==before
    finally:
        Path('fan-out/camera-tracking-views.json').write_text(json.dumps(views,indent=2))
        t.close()
print('NATIVE_THREE_ACTORS_SIX_CAMERAS_MOVEMENT_PASS')
