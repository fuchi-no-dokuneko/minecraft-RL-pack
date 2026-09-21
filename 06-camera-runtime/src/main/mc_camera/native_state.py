import json


def publish(folder,session):
    world=session.world or {}
    value=dict(code=session.code,world_uuid=world.get('world_uuid'),
        incarnation=world.get('incarnation'),episode_id=world.get('episode_id'),
        tick=world.get('tick'),mode=world.get('mode'),actors=world.get('actors',[]),
        economy_stations=world.get('economy_stations',[]),transactions=world.get('transactions',[]),
        lease=session.lease,env_session_id=session.env,feedback=session.feedback,
        receipt=session.receipt,storage=getattr(session,'storage',{}),
        camera_receipt=getattr(session,'camera_receipt',{}))
    path=folder/'input-state.json'
    path.with_suffix('.part').write_text(json.dumps(value))
    path.with_suffix('.part').replace(path)


def storage_query(session,value):
    if not session.lease or value.get('actor_session_id')!=session.lease['actor_session_id']:
        result=dict(code='CONTROL_CONFLICT')
    else:
        args={k:value[k] for k in ('snapshot_id','cursor') if k in value}
        result=session.call('GetStorage',dict(args,page_size=45))
    session.storage=dict(result,input_id=value['input_id'])
