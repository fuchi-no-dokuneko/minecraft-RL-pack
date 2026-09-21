import asyncio,json,time
from pathlib import Path
import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client
from flight_probe import FlightProbe
from player_tool_probe import PlayerTools


async def main():
    t=FlightProbe('a','mcp-glide-native-trace');out={};p=None
    try:
        t.setup();t.jump();changed=t.call('TransferActor',dict(t.frame,next_controller_id='mcp'))
        t.frame['actor_session_id']=changed['actor_session_id']
        def factory(**kw):return httpx.AsyncClient(**kw,verify=False,trust_env=False,follow_redirects=True)
        async with streamablehttp_client('https://127.0.0.1:8444/mcp',httpx_client_factory=factory) as streams:
            async with ClientSession(streams[0],streams[1]) as session:
                await session.initialize();p=PlayerTools(session,t);p.frame=t.frame
                tool=next(v for v in (await session.list_tools()).tools if v.name=='actor_player_interact')
                schema=tool.inputSchema['properties']['args']
                assert 'start_gliding' in schema['properties']['operation_id']['enum']
                sync=t.actor('human_r')['player_screen']['sync_id']
                first=await p.call(dict(operation_id='start_gliding',sync_id=sync))
                request=p.trace[-1]['request'];assert await p.call({},request=request)==first
                before=t.actor('human_r');tick=t.world['tick'];assert before['body']['gliding']
                await asyncio.sleep(.5);t.call('Observe');assert t.world['tick']==tick and t.actor('human_r')==before
                await p.call(dict(operation_id='start_gliding',sync_id=sync),code='ACTION_UNSUPPORTED')
                t.call('Observe');assert t.world['tick']==tick and t.actor('human_r')==before
                out.update(status='PASS',gliding=before,schema=schema)
                print('MCP_NATIVE_ELYTRA_SCHEMA_RETRY_FROZEN_PASS',flush=True)
    except Exception as error:out.update(status='FAIL',error=repr(error));raise
    finally:
        if p:out['tools']=p.trace
        Path('fan-out/mcp-glide-result.json').write_text(json.dumps(out,indent=2));t.close()


asyncio.run(main())
