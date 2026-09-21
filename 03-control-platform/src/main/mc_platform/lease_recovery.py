import time


def retain(sessions,world,new_incarnation=False,expiry=True):
    wid=world.world_uuid;now=time.monotonic()
    native={a['actor_uuid']:a.get('actor_session_id','') for a in world.info.get('actors',[])}
    for key,lease in list(sessions.actors.items()):
        if key[0]==wid and (new_incarnation or expiry and lease['deadline']<=now or native.get(key[1])!=lease['session_id']):
            del sessions.actors[key]
    lease=sessions.environments.get(wid)
    if lease and (new_incarnation or expiry and lease['deadline']<=now):sessions.environments.pop(wid)
    return [a for a in world.info.get('actors',[]) if a.get('actor_session_id') and
            (wid,a['actor_uuid']) not in sessions.actors]
