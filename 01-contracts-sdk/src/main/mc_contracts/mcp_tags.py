import json
from copy import deepcopy
from mcp import types
from mcp.server.fastmcp import FastMCP
from mc_contracts.game_tags import GameToolType, tool_type


class TaggedMCP(FastMCP):
    """Game tags are descriptive metadata, never authorization rules."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        handlers = self._mcp_server.request_handlers
        original = handlers[types.CallToolRequest]

        async def tagged(request):
            request = request.model_copy(deep=True)
            name = request.params.name
            arguments = request.params.arguments or {}
            kind = tool_type(name)
            try:
                kind = GameToolType(arguments.pop('game_type', kind))
            except ValueError:
                return types.ServerResult(types.CallToolResult(isError=True,
                    content=[types.TextContent(type='text', text='Unknown game_type')],
                    _meta={'game_type': kind.value}))
            request.params.arguments = arguments
            result = await original(request)
            metadata = dict(result.root.meta or {}, game_type=kind.value, tool_name=name)
            identity=arguments.get('request',arguments)
            if isinstance(identity,dict):
                for key in ('world_uuid', 'actor_uuid', 'request_id'):
                    if key in identity: metadata[key] = identity[key]
            result.root.meta = metadata
            print('MCP_GAME_CALL '+json.dumps(dict(metadata, is_error=result.root.isError)), flush=True)
            return result

        handlers[types.CallToolRequest] = tagged

    async def list_tools(self):
        tools = await super().list_tools()
        values = [tag.value for tag in GameToolType]
        for tool in tools:
            kind = tool_type(tool.name)
            tool.meta = dict(tool.meta or {}, game_type=kind.value)
            tool.inputSchema = deepcopy(tool.inputSchema)
            tool.inputSchema.setdefault('properties', {})['game_type'] = dict(
                type='string', enum=values, default=kind.value,
                description='Shared game classification tag; does not change access or gameplay.')
        return tools
