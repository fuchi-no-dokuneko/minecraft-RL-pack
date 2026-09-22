import json


def write(env,instance,config,path,sampler):
    if instance['name']=='a' and config['observation']=='structured':
        env._call('SetCamera',dict(camera_id='uat',mode='fixed',actor_uuid=env.actor,
            pose=dict(x=.5,y=68.5,z=-15.5,yaw=0,pitch=45,fov=50,width=1920,height=1080)))
    metadata=dict(instance=instance,world=env.world,configuration=config,model=sampler.summary())
    if config['observation']=='rgb':metadata['rendered_frame']=env.frame_info
    path.with_suffix('.metadata.json').write_text(json.dumps(metadata,indent=2))
