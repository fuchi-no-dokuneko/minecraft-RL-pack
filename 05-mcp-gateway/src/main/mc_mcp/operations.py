import asyncio
from typing import Literal
from mc_contracts.task import TaskDefinition
from .leases import owned


def register(mcp, client):
    from .image_tools import register as images
    images(mcp,client)
    async def invoke(world_uuid, operation, args, env_session_id):
        worlds = await asyncio.to_thread(client.worlds)
        world = next(w for w in worlds if w["world_uuid"] == world_uuid)
        result=await asyncio.to_thread(client.call, world, operation, args, env_session_id)
        if result['code']=='OK':owned(mcp).released(world_uuid,operation,args)
        return result

    @mcp.tool()
    async def reset_world(world_uuid: str, env_session_id: str, seed: int = 11,
                          scene: Literal["castle_smoke", "gameplay"] = "castle_smoke",
                          task_definition: TaskDefinition | None = None) -> dict:
        """Restore a scene baseline and create a new episode."""
        args=dict(seed=seed,scene=scene)
        if task_definition is not None:args['task_definition']=task_definition.model_dump(mode='json',exclude_none=True)
        return await invoke(world_uuid, "Reset", args, env_session_id)

    @mcp.tool()
    async def transfer_actor(world_uuid: str, env_session_id: str, actor_uuid: str,
                             actor_session_id: str, next_controller_id: str) -> dict:
        """Hand off one actor; the old actor session becomes invalid."""
        return await invoke(world_uuid, "TransferActor", dict(actor_uuid=actor_uuid,
            actor_session_id=actor_session_id, next_controller_id=next_controller_id), env_session_id)

    @mcp.tool()
    async def release_actor(world_uuid: str, env_session_id: str, actor_uuid: str,
                            actor_session_id: str,
                            next_mode: Literal["EXTERNAL_WAIT", "BUILTIN"] = "EXTERNAL_WAIT") -> dict:
        """Release an actor through the shared ownership service."""
        return await invoke(world_uuid, "ReleaseActor", dict(actor_uuid=actor_uuid,
            actor_session_id=actor_session_id, next_mode=next_mode), env_session_id)

    @mcp.tool()
    async def release_environment(world_uuid: str, env_session_id: str,
                                  mode: Literal["FROZEN", "PLAY"] = "FROZEN") -> dict:
        """Release simulation ownership and select the next world mode."""
        return await invoke(world_uuid, "ReleaseEnvironment", dict(mode=mode), env_session_id)
