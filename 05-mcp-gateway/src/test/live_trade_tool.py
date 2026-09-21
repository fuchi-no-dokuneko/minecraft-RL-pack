import asyncio,json
from pathlib import Path
import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client
from trade_probe import TradeProbe
from player_tool_probe import PlayerTools


async def main():
    t=TradeProbe('a','mcp-trade-native-trace');out={};p=None
    try:
        t.setup();changed=t.call('TransferActor',dict(t.frame,next_controller_id='mcp'))
        t.frame['actor_session_id']=changed['actor_session_id']
        def factory(**kw):return httpx.AsyncClient(**kw,verify=False,trust_env=False,follow_redirects=True)
        async with streamablehttp_client('https://127.0.0.1:8444/mcp',httpx_client_factory=factory) as streams:
            async with ClientSession(streams[0],streams[1]) as session:
                await session.initialize();p=PlayerTools(session,t);p.frame=t.frame
                tool=next(v for v in (await session.list_tools()).tools if v.name=='actor_player_interact')
                schema=tool.inputSchema['properties']['args']
                assert 'select_trade' in schema['properties']['operation_id']['enum']
                sync=t.screen()['sync_id'];before=t.screen();tick=t.world['tick']
                await p.call(dict(operation_id='select_trade',sync_id=sync,trade_index=2),code='CONFIG_INVALID')
                t.call('Observe');assert t.world['tick']==tick and t.screen()==before
                await p.call(dict(operation_id='select_trade',sync_id=sync,trade_index=1))
                first=await p.call(dict(operation_id='slot_click',sync_id=sync,slot=2,button=0,slot_action='QUICK_MOVE'))
                request=p.trace[-1]['request'];assert await p.call({},request=request)==first
                assert t.screen()['merchant']['offers'][1]['uses']==1
                await p.call(dict(operation_id='close_container',sync_id=sync))
                assert t.count('minecraft:iron_sword')==1 and t.count('minecraft:emerald')==5
                out.update(status='PASS',before=before,after=t.actor('human_r'),schema=schema)
                print('MCP_NATIVE_TRADE_SCHEMA_COST_RETRY_PASS',flush=True)
    except Exception as error:out.update(status='FAIL',error=repr(error));raise
    finally:
        if p:out['tools']=p.trace
        Path('fan-out/mcp-trade-result.json').write_text(json.dumps(out,indent=2));t.close()


asyncio.run(main())
