"""Preserve structured backend errors on the pinned MCP SDK wire protocol."""
import json
from mcp.server.fastmcp import FastMCP
from mcp.types import CallToolRequest,CallToolResult,ServerResult,TextContent

class ActorMCP(FastMCP):
    def _setup_handlers(self):
        super()._setup_handlers()
        self._mcp_server.request_handlers[CallToolRequest]=self._actor_call

    async def _actor_call(self,request):
        try:
            result=await self._tool_manager.call_tool(request.params.name,
              request.params.arguments or {},context=self.get_context(),convert_result=False)
        except Exception as exc:
            result={'ok':False,'code':'INVALID_TOOL_REQUEST','message':str(exc)}
        return ServerResult(CallToolResult(
          content=[TextContent(type='text',text=json.dumps(result))],
          structuredContent=result,isError=not result.get('ok',False)))
