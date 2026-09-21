import asyncio,json
from pathlib import Path
import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client
from enchant_probe import EnchantProbe
from player_tool_probe import PlayerTools


async def main():
    t=EnchantProbe('a','mcp-enchant-native-trace');out={};p=None
    try:
        t.setup();changed=t.call('TransferActor',dict(t.frame,next_controller_id='mcp'))
        t.frame['actor_session_id']=changed['actor_session_id']
        def factory(**kw):return httpx.AsyncClient(**kw,verify=False,trust_env=False,follow_redirects=True)
        async with streamablehttp_client('https://127.0.0.1:8444/mcp',httpx_client_factory=factory) as streams:
            async with ClientSession(streams[0],streams[1]) as session:
                await session.initialize();p=PlayerTools(session,t);p.frame=t.frame
                tool=next(v for v in (await session.list_tools()).tools if v.name=='actor_player_interact')
                schema=tool.inputSchema['properties']['args']
                assert 'screen_button' in schema['properties']['operation_id']['enum']
                before=t.actor('human_r');screen=before['player_screen'];tick=t.world['tick']
                await p.call(dict(operation_id='screen_button',sync_id=screen['sync_id'],button=3),code='CONFIG_INVALID')
                t.call('Observe');assert t.world['tick']==tick and t.actor('human_r')==before
                first=await p.call(dict(operation_id='screen_button',sync_id=screen['sync_id'],button=0))
                request=p.trace[-1]['request'];assert await p.call({},request=request)==first
                after=t.actor('human_r');view=after['player_screen']
                assert view['enchanting']['player_level']==screen['enchanting']['player_level']-1
                assert view['enchanting']['lapis_count']==2
                item=next(v['stack'] for v in view['slots'] if v['slot']==0)
                assert item['components']['minecraft:enchantments']['levels']
                out.update(status='PASS',before=before,after=after,schema=schema)
                print('MCP_NATIVE_ENCHANT_SCHEMA_COST_RETRY_PASS',flush=True)
    except Exception as error:out.update(status='FAIL',error=repr(error));raise
    finally:
        if p:out['tools']=p.trace
        Path('fan-out/mcp-enchant-result.json').write_text(json.dumps(out,indent=2));t.close()


asyncio.run(main())
