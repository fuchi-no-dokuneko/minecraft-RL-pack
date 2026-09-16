import asyncio
from uuid import uuid4
from mc_contracts.models import Request


async def sweep(control):
    while True:
        await asyncio.sleep(.25)
        for kind, key, lease in list(control.sessions.expired()):
            world_uuid = key[0] if kind == "actor" else key
            try:
                world = control.registry.get(world_uuid)
                args = dict(mode="FROZEN")
                operation = "ReleaseEnvironment"
                if kind == "actor":
                    operation = "ReleaseActor"
                    args = dict(actor_uuid=key[1], actor_session_id=lease["session_id"],
                                next_mode="EXTERNAL_WAIT")
                request = Request(request_id=str(uuid4()), world_uuid=world_uuid,
                    incarnation=world.incarnation, episode_id=world.info["episode_id"], args=args)
                await control.router.invoke(request, operation)
                control.registry.event(world, "LEASE_EXPIRED", dict(kind=kind, session=lease["session_id"]))
            except Exception:
                # Disconnected worlds finish outstanding Step and remain frozen.
                continue
