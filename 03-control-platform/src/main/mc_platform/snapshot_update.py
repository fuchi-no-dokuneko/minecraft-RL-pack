def update(registry,world,observation,result=None):
    result=result or {}
    changed=observation.get('episode_id')!=world.info.get('episode_id')
    if not changed and observation.get('tick',0)<world.info.get('tick',0):return
    if changed:registry.episodes.abort(registry,world,'RESET')
    world.info.update(observation)
    registry.episodes.set(world)
    if observation.get('state_valid') is False:
        registry.episodes.abort(registry,world,observation.get('fault','WORLD_FAULT'))
    if result.get('terminated') or result.get('truncated'):
        status='TERMINATED' if result.get('terminated') else 'TRUNCATED'
        registry.episodes.set(world,status,result.get('end_reason',''))
    observation['episode_status']=world.info['episode_status']
