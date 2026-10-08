"""The SDK lifespan is per transport; environment and actor grants are separate."""
import asyncio


async def heartbeat(leases,world,actors,env=''):
    return await asyncio.to_thread(leases.client.call,world,'Heartbeat',dict(actors=actors),env)


async def renew(leases,session,initial):
    wid=initial['world_uuid']
    try:
        while leases.envs.get(wid) or leases.actors.get(wid):
            await asyncio.sleep(1)
            async with asyncio.timeout(3):
                await session.send_ping()
                worlds=await asyncio.to_thread(leases.client.worlds)
                world=next(w for w in worlds if w['world_uuid']==wid)
                if world['incarnation']!=initial['incarnation']:return
                env=leases.envs.get(wid,'')
                if env:
                    result=await heartbeat(leases,world,[],env)
                    if result['code']=='CONTROL_CONFLICT':
                        if leases.envs.get(wid)==env:leases.envs.pop(wid,None)
                    elif result['code']!='OK':return
                native={a['actor_uuid']:a.get('actor_session_id') for a in world['actors']}
                owned=leases.actors.get(wid,{})
                for actor,key in list(owned.items()):
                    if native.get(actor)!=key:owned.pop(actor,None)
                actors=[dict(actor_uuid=a,actor_session_id=s) for a,s in owned.items()]
                if not actors:continue
                result=await heartbeat(leases,world,actors)
                if result['code']=='CONTROL_CONFLICT':
                    for actor in actors:
                        single=await heartbeat(leases,world,[actor])
                        if single['code']=='CONTROL_CONFLICT' and owned.get(actor['actor_uuid'])==actor['actor_session_id']:
                            owned.pop(actor['actor_uuid'],None)
                        elif single['code']!='OK':return
                elif result['code']!='OK':return
    except asyncio.CancelledError:raise
    except Exception:return
