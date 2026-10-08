import asyncio
from typing import Literal
from mc_contracts.task import TaskDefinition
from .leases import owned


def register(mcp, client):
    from .image_tools import register as images
    images(mcp,client)
    async def invoke(wid,inc,ep,key,env,operation,args):
        world=dict(world_uuid=wid,incarnation=inc,episode_id=ep)
        result=await asyncio.to_thread(client.call,world,operation,args,env,key)
        if result['code']=='OK' and operation!='Reset' and owned(mcp).order.accept(result,args.get('actor_uuid','environment')):
            owned(mcp).released(wid,operation,args,env)
        return result

    @mcp.tool()
    async def reset_world(world_uuid:str,incarnation:int,episode_id:str,request_id:str,
                          env_session_id: str, seed: int = 11,
                          scene: Literal["castle_smoke", "gameplay"] = "castle_smoke",
                          task_definition: TaskDefinition | None = None) -> dict:
        """Reset once. Retry with the original request_id and episode_id."""
        args=dict(seed=seed,scene=scene)
        if task_definition is not None:args['task_definition']=task_definition.model_dump(mode='json',exclude_none=True)
        return await invoke(world_uuid,incarnation,episode_id,request_id,env_session_id,"Reset",args)

    @mcp.tool()
    async def transfer_actor(world_uuid:str,incarnation:int,episode_id:str,request_id:str,
                             env_session_id: str, actor_uuid: str,
                             actor_session_id: str, next_controller_id: str) -> dict:
        """Hand off one actor; the old actor session becomes invalid."""
        return await invoke(world_uuid,incarnation,episode_id,request_id,env_session_id,"TransferActor",
            dict(actor_uuid=actor_uuid,actor_session_id=actor_session_id,next_controller_id=next_controller_id))

    @mcp.tool()
    async def release_actor(world_uuid:str,incarnation:int,episode_id:str,request_id:str,
                            env_session_id: str, actor_uuid: str,
                            actor_session_id: str,
                            next_mode: Literal["EXTERNAL_WAIT", "BUILTIN"] = "EXTERNAL_WAIT") -> dict:
        """Release an actor through the shared ownership service."""
        return await invoke(world_uuid,incarnation,episode_id,request_id,env_session_id,"ReleaseActor",
            dict(actor_uuid=actor_uuid,actor_session_id=actor_session_id,next_mode=next_mode))

    @mcp.tool()
    async def release_environment(world_uuid:str,incarnation:int,episode_id:str,request_id:str,
                                  env_session_id: str,
                                  mode: Literal["FROZEN", "PLAY"] = "FROZEN") -> dict:
        """Release simulation ownership and select the next world mode."""
        return await invoke(world_uuid,incarnation,episode_id,request_id,env_session_id,"ReleaseEnvironment",dict(mode=mode))
