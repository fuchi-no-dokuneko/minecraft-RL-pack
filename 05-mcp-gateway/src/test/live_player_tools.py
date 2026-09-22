import asyncio,json
from pathlib import Path
import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client
from gameplay_probe import GameplayProbe
from player_tool_probe import PlayerTools
from player_tool_cases import boat,recipes


async def main():
    t=GameplayProbe('b','mcp-player-native-trace');result={};p=None
    try:
        def factory(**kw):return httpx.AsyncClient(**kw,verify=False,trust_env=False,follow_redirects=True)
        async with streamablehttp_client('https://127.0.0.1:8444/mcp',httpx_client_factory=factory) as streams:
            async with ClientSession(streams[0],streams[1]) as session:
                await session.initialize();p=PlayerTools(session,t)
                tool=next(v for v in (await session.list_tools()).tools if v.name=='actor_player_interact')
                schema=tool.inputSchema['properties']['args']
                assert {'interact_entity','dismount','fill_recipe','slot_click'}<=set(schema['properties']['operation_id']['enum'])
                assert {'slot','slot_action','all','x','y','z','face'}<=set(schema['properties'])
                assert schema['additionalProperties'] is False
                result['schema']=schema;result['boat']=await boat(p);result['recipes']=await recipes(p)
                result.update(status='PASS',world_uuid=t.world['world_uuid'],incarnation=t.world['incarnation'])
                print('MCP_NATIVE_BOAT_STEERING_RECIPE_RETRY_REJECTIONS_PASS',flush=True)
    except Exception as error:
        result.update(status='FAIL',error=repr(error));raise
    finally:
        Path('fan-out/mcp-player-tools-result.json').write_text(json.dumps(result,indent=2))
        if p:Path('fan-out/mcp-player-tools-trace.json').write_text(json.dumps(p.trace,indent=2))
        t.close()


asyncio.run(main())
