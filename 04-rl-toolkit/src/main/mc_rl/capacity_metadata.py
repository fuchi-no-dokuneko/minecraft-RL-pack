import json


def write(env,instance,config,path,sampler):
    metadata=dict(instance=instance,world=env.world,configuration=config,model=sampler.summary())
    if config['observation']=='rgb':metadata['rendered_frame']=env.frame_info
    path.with_suffix('.metadata.json').write_text(json.dumps(metadata,indent=2))
