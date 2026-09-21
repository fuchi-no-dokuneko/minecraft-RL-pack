from uuid import uuid4


async def exercise(bridge,worlds,frames):
    requests={};rows=[]
    for _ in range(3):
        for source,index,ticks in [('https',0,1),('mcp',1,3),('https',1,2),('mcp',0,4)]:
            t=worlds[index];key=str(uuid4());tick=t.world['tick'];frame=frames[index]
            args=dict(expected_tick=tick,n_ticks=ticks,actions=[frame])
            if source=='https':result=t.call('Step',args,request_id=key)
            else:
                envelope={k:t.world[k] for k in ('world_uuid','incarnation','episode_id')}
                result=await bridge.call('step_world',dict(envelope,env_session_id=t.env,request_id=key,**args))
                t.world.update(result['observation'])
            assert result['request_id']==key and result['observation']['world_uuid']==t.world['world_uuid']
            assert result['tick_start']==tick and result['tick_end']==tick+ticks
            requests[key]=dict(world_uuid=t.world['world_uuid'],episode_id=t.world['episode_id'],tick=tick+1,
                actor_uuid=frame['actor_uuid'],env_session_id=t.env)
            rows.append(dict(source=source,request_id=key,result=result))
    return requests,rows
