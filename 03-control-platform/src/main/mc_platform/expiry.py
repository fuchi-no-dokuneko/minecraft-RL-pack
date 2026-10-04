import asyncio
from uuid import uuid4
from mc_contracts.models import Request


async def release(control,kind,key,lease):
    wid=key[0] if kind=='actor' else key
    try:
        world=control.registry.get(wid)
        operation,args='ReleaseEnvironment',dict(mode='FROZEN')
        store=control.sessions.environments
        if kind=='actor':
            store=control.sessions.actors
            operation='ReleaseActor'
            args=dict(actor_uuid=key[1],actor_session_id=lease['session_id'],next_mode='EXTERNAL_WAIT')
        request=Request(request_id=str(uuid4()),world_uuid=wid,incarnation=world.incarnation,
            episode_id=world.info['episode_id'],args=args)
        result=await control.router.invoke(request,operation)
        if result['code']=='OK' and store.get(key) is lease:
            del store[key]
            control.registry.event(world,'LEASE_EXPIRED',dict(kind=kind,session=lease['session_id']))
    except Exception:
        # Keep the reservation until remote acknowledgement or reconciliation.
        return


async def sweep(control):
    pending={}
    try:
        while True:
            await asyncio.sleep(.25)
            for token,task in list(pending.items()):
                if task.done():
                    task.result();del pending[token]
            for kind,key,lease in control.sessions.expired():
                token=(kind,key,lease['session_id'])
                if token not in pending:
                    pending[token]=asyncio.create_task(release(control,kind,key,lease))
    finally:
        for task in pending.values():task.cancel()
        await asyncio.gather(*pending.values(),return_exceptions=True)
