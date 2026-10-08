import asyncio
from uuid import uuid4
from mc_contracts.models import Request
from .lease_recovery import retain


async def reconcile(control,world,previous):
    changed=previous is not None and previous.incarnation!=world.incarnation
    retain(control.sessions,world,changed)
    released=[]
    async def invoke(operation,args=None):
        request=Request(request_id=str(uuid4()),world_uuid=world.world_uuid,
            incarnation=world.incarnation,episode_id=world.info['episode_id'],args=args or {})
        return await control.router.invoke(request,operation)
    try:
        await control.registry.flush(world.world_uuid)
        while world.connected and control.registry.worlds.get(world.world_uuid) is world:
            result=await invoke('Observe')
            if result['code']=='OK' and world.info.get('mode')!='STEPPING':
                orphans=retain(control.sessions,world)
                if not orphans:
                    control.evaluators.pop(world.world_uuid,None)
                    world.reconciled=True
                    control.registry.event(world,'WORLD_RECONCILED',dict(released_actors=released))
                    return
                for actor in orphans:
                    result=await invoke('ReleaseActor',dict(actor_uuid=actor['actor_uuid'],
                        actor_session_id=actor['actor_session_id'],next_mode='EXTERNAL_WAIT'))
                    if result['code']=='OK':released.append(actor['actor_uuid'])
            await asyncio.sleep(.1)
    except asyncio.CancelledError:raise
    except Exception as error:
        control.registry.event(world,'WORLD_RECONCILE_FAILED',dict(reason=str(error)))
        world.queue.put_nowait(None)
