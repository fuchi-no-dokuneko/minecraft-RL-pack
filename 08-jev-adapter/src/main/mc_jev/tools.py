from typing import Literal
from mc_contracts.mcp_tags import TaggedMCP
from .adapter import Adapter
from .models import Decision, AdapterError


def create(app, config):
    adapter=Adapter(app,config)

    mcp=TaggedMCP('Minecraft Jev',stateless_http=True,json_response=True,
        streamable_http_path=config['mcp_path'])

    @mcp.tool()
    async def jev_status() -> dict:
        """Read the provider failure stop state without making an API request."""
        return dict(code='OK',**adapter.provider.state.data)

    @mcp.tool()
    async def jev_observe(world_uuid: str,actor_uuid: str,
                          state_format: Literal['json','text']='json') -> dict:
        """Convert a human or witch's completed state to JSON or text."""
        try:return await adapter.observe(world_uuid,actor_uuid,state_format)
        except AdapterError as error:return error.result

    @mcp.tool()
    async def jev_decide(request: Decision) -> dict:
        """Ask Jev to choose a supplied action; return a shared MCP call without executing it."""
        return await adapter.perform(request,False)

    @mcp.tool()
    async def jev_step(request: Decision) -> dict:
        """Choose through Jev, verify the frozen snapshot and execute the common Step contract."""
        return await adapter.perform(request,True)

    return mcp,adapter
