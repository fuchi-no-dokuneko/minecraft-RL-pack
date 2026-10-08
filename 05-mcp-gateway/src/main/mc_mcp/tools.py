import asyncio
from mc_contracts.mcp_tags import TaggedMCP
from mc_contracts.client import Client
from mc_contracts.models import ActionFrame
from .leases import lifecycle,owned


def create():
    client = Client()
    mcp = TaggedMCP("Minecraft", stateless_http=False, json_response=True,lifespan=lifecycle(client))

    @mcp.tool()
    async def list_worlds() -> dict:
        """List registered worlds without changing actor ownership."""
        return {"worlds": await asyncio.to_thread(client.worlds)}

    @mcp.tool()
    async def observe_world(world_uuid: str) -> dict:
        """Read completed game facts without advancing simulation."""
        world = next(w for w in await asyncio.to_thread(client.worlds) if w["world_uuid"] == world_uuid)
        return await asyncio.to_thread(client.call, world, "Observe")

    @mcp.tool()
    async def acquire_environment(world_uuid: str, job_id: str) -> dict:
        """Acquire the world's simulation clock and freeze it."""
        world = next(w for w in await asyncio.to_thread(client.worlds) if w["world_uuid"] == world_uuid)
        result=await asyncio.to_thread(client.call, world, "AcquireEnvironment",
                                      {"job_id": job_id, "mode": "TRAINING"})
        if result['code']=='OK':owned(mcp).acquire(mcp.get_context().session,world,result['env_session_id'])
        return result

    @mcp.tool()
    async def acquire_actor(world_uuid: str, actor_uuid: str, controller_id: str,
                            env_session_id: str) -> dict:
        """Acquire an eligible witch or human through the shared ActionService."""
        world = next(w for w in await asyncio.to_thread(client.worlds) if w["world_uuid"] == world_uuid)
        result=await asyncio.to_thread(client.call, world, "AcquireActor",
            dict(actor_uuid=actor_uuid, controller_id=controller_id), env_session_id)
        if result['code']=='OK':owned(mcp).actor(world_uuid,actor_uuid,result['actor_session_id'])
        return result

    @mcp.tool()
    async def step_world(world_uuid: str, episode_id: str, incarnation: int,
                         env_session_id: str, expected_tick: int, n_ticks: int,
                         actions: list[ActionFrame], request_id: str) -> dict:
        """Submit a complete action batch and advance exactly its legal tick quota."""
        from mc_contracts.models import Step
        args = Step(expected_tick=expected_tick, n_ticks=n_ticks, actions=actions).model_dump(exclude_none=True)
        world = dict(world_uuid=world_uuid, episode_id=episode_id, incarnation=incarnation)
        return await asyncio.to_thread(client.call, world, "Step", args, env_session_id, request_id)
    from .operations import register
    register(mcp, client)
    from .capabilities import register as capabilities
    capabilities(mcp,client)
    from .actor_query import register as actors
    actors(mcp,client)
    return mcp
