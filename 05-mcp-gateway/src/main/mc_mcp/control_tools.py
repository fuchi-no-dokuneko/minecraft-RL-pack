import asyncio
from .leases import owned


def register(mcp,client):
    @mcp.tool()
    async def acquire_environment(world_uuid:str,incarnation:int,episode_id:str,
                                   request_id:str,job_id:str)->dict:
        """Acquire and freeze a world. Reuse the complete request on retry."""
        world=dict(world_uuid=world_uuid,incarnation=incarnation,episode_id=episode_id)
        result=await asyncio.to_thread(client.call,world,'AcquireEnvironment',
            dict(job_id=job_id,mode='TRAINING'),'',request_id)
        if result['code']=='OK' and owned(mcp).order.accept(result,'environment'):
            owned(mcp).acquire(mcp.get_context().session,world,result['env_session_id'])
        return result

    @mcp.tool()
    async def acquire_actor(world_uuid:str,incarnation:int,episode_id:str,
                            request_id:str,actor_uuid:str,controller_id:str,
                            env_session_id:str)->dict:
        """Acquire one actor. Retry with the original identity and request_id."""
        world=dict(world_uuid=world_uuid,incarnation=incarnation,episode_id=episode_id)
        result=await asyncio.to_thread(client.call,world,'AcquireActor',
            dict(actor_uuid=actor_uuid,controller_id=controller_id),env_session_id,request_id)
        if result['code']=='OK' and owned(mcp).order.accept(result,actor_uuid):
            owned(mcp).actor(mcp.get_context().session,world,actor_uuid,result['actor_session_id'])
        return result
