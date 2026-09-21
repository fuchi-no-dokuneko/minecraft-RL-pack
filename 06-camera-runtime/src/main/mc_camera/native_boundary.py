def refresh(session,world):
    old=session.world
    keys=('world_uuid','incarnation','episode_id')
    if not old or all(old.get(k)==world.get(k) for k in keys):return
    same_process=all(old.get(k)==world.get(k) for k in keys[:2])
    lease=session.lease or {}
    actor=next((a for a in world.get('actors',[]) if
        a['actor_uuid']==lease.get('actor_uuid') and
        a.get('actor_session_id')==lease.get('actor_session_id')),None)
    if not same_process:session.env=''
    if not same_process or actor is None:
        session.lease=None;session.actor=None
    else:session.actor=actor
    session.feedback='';session.receipt={}
    session.storage={};session.camera_receipt={}
