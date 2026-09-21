from uuid import uuid4
from mcwire.world_pb2 import Identity
from mc_platform.state import Registry


def test_registration_keeps_original_actor_state_after_world_updates():
    registry=Registry();actor=str(uuid4());episode=str(uuid4())
    world=registry.register(Identity(world_uuid=str(uuid4()),incarnation=1),dict(
        episode_id=episode,tick=0,actors=[dict(actor_uuid=actor,controller='BUILTIN')]))
    registered=registry.events[0]
    world.info.update(tick=1,actors=[dict(actor_uuid=actor,controller='EXTERNAL_WAIT')])
    assert world.info['actors'][0]['controller']=='EXTERNAL_WAIT'
    assert registered['payload']['actors']==[dict(actor_uuid=actor,controller='BUILTIN')]
    assert registered['payload']['tick']==registered['tick']==0
    assert registered['episode_id']==episode
