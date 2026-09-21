import time


def listing(registry,sessions=None):
    worlds=registry.listing()
    if sessions is None:return worlds
    now=time.monotonic()
    for world in worlds:
        wid=world['world_uuid'];owners={}
        for actor in world.get('actors',[]):
            lease=sessions.actors.get((wid,actor['actor_uuid']))
            if lease and lease['deadline']>now:owners[actor['actor_uuid']]=lease['controller_id']
        world['actor_controllers']=owners
        lease=sessions.environments.get(wid)
        world['environment_controller']=lease['controller_id'] if lease and lease['deadline']>now else None
    return worlds
