import asyncio,json
from pathlib import Path
from uuid import uuid4
import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client
from mc_contracts.client import Client

trace=[]
async def main():
    client=Client()
    try:
        instance=json.loads(Path('02-minecraft-runtime/data/b/instance.json').read_text())
        world=client.wait_world(instance['world_uuid'],instance['incarnation'])
        original=client.call(world,'GetDamageLedger',dict(region_id='score',page_size=1))
        assert original['code']=='OK' and original['event_count']>1
        def factory(**kw):return httpx.AsyncClient(**kw,verify=False,trust_env=False,follow_redirects=True)
        async with streamablehttp_client('https://127.0.0.1:8444/mcp',httpx_client_factory=factory) as streams:
            async with ClientSession(streams[0],streams[1]) as session:
                await session.initialize();tool=next(t for t in (await session.list_tools()).tools if t.name=='metrics_damage_ledger')
                assert 'env_session_id' not in tool.inputSchema['properties']
                args=dict(region_id='score',snapshot_id=original['snapshot_id'],page_size=1)
                records=[]
                while True:
                    request={k:world[k] for k in ('world_uuid','incarnation','episode_id')}
                    request.update(args=args,request_id=str(uuid4()))
                    reply=await session.call_tool(tool.name,request);assert not reply.isError
                    result=json.loads(reply.content[0].text);trace.append(dict(request=request,result=result))
                    assert result['code']=='OK' and result['snapshot_id']==original['snapshot_id']
                    assert result['total_damage']==original['total_damage'];records.extend(result['events'])
                    if result.get('next_cursor') is None:break
                    args=dict(args,after=result['next_cursor'])
                assert len(records)==original['event_count']
        current=client.call(world,'Observe')['observation'];assert current['tick']==world['tick']
        print('MCP_DAMAGE_LEDGER_SCHEMA_PAGES_NO_LEASE_PASS',len(records))
    finally:client.close()

try:asyncio.run(main())
finally:Path('fan-out/mcp-damage-tool.json').write_text(json.dumps(trace,indent=2))
