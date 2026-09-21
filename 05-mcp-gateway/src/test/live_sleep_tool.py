import asyncio,json
from pathlib import Path
import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client
from sleep_probe import SleepProbe
from player_tool_probe import PlayerTools


async def main():
    t=SleepProbe('a','mcp-sleep-native-trace');out={};p=None
    try:
        t.setup();changed=t.call('TransferActor',dict(t.frame,next_controller_id='mcp'))
        t.frame['actor_session_id']=changed['actor_session_id']
        def factory(**kw):return httpx.AsyncClient(**kw,verify=False,trust_env=False,follow_redirects=True)
        async with streamablehttp_client('https://127.0.0.1:8444/mcp',httpx_client_factory=factory) as streams:
            async with ClientSession(streams[0],streams[1]) as session:
                await session.initialize();p=PlayerTools(session,t);p.frame=t.frame
                tool=next(v for v in (await session.list_tools()).tools if v.name=='actor_player_interact')
                schema=tool.inputSchema['properties']['args']
                assert 'wake_up' in schema['properties']['operation_id']['enum']
                await p.call(dict(operation_id='interact_block',x=0,y=64,z=-12,face='NORTH'))
                sleeping=t.sleep_state();assert sleeping['sleeping']
                first=await p.call(dict(operation_id='wake_up'));request=p.trace[-1]['request']
                assert await p.call({},request=request)==first
                awake=t.sleep_state();assert not awake['sleeping'] and awake['spawn_position']==sleeping['spawn_position']
                tick=t.world['tick'];await p.call(dict(operation_id='wake_up'),code='ACTION_UNSUPPORTED')
                t.call('Observe');assert t.world['tick']==tick and t.sleep_state()==awake
                out.update(status='PASS',sleeping=sleeping,awake=awake,schema=schema)
                print('MCP_NATIVE_SLEEP_WAKE_SCHEMA_RETRY_REJECTION_PASS',flush=True)
    except Exception as error:out.update(status='FAIL',error=repr(error));raise
    finally:
        if p:out['tools']=p.trace
        Path('fan-out/mcp-sleep-result.json').write_text(json.dumps(out,indent=2));t.close()


asyncio.run(main())
