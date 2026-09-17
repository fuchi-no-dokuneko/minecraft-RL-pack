import asyncio
from uuid import uuid4


async def move_and_revive(b,p,ctx,before,base):
    await p.call(dict(world_dx=0,world_dz=1),tool='actor_move',ticks=10)
    assert ctx.world['actors'][0]['position'][2]>before['actors'][0]['position'][2]
    await asyncio.sleep(.4);observed=await b.call('observe_world',dict(world_uuid=before['world_uuid']))
    assert observed['observation']['tick']==10
    await p.call(dict(potion_kind='REVIVE',launch_direction=dict(x=0,y=-.6,z=.8)),tool='actor_cast_potion')
    request=p.trace[-1]['request'];original=p.trace[-1]['result']
    for _ in range(2):assert await p.call({},tool='actor_cast_potion',request=request)==original
    for _ in range(10):
        value=await b.call('step_world',dict(base,incarnation=before['incarnation'],episode_id=before['episode_id'],
            request_id=str(uuid4()),expected_tick=ctx.world['tick'],n_ticks=1,actions=[]))
        ctx.world.update(value['observation'])
        if all(a['life_state']=='ALIVE' for a in ctx.world['actors']):break
    return request['request_id']
