import asyncio,json
from pathlib import Path
from uuid import uuid4
import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client
from live_session import LiveWorld

trace=[]

async def main():
    t=LiveWorld("b","mcp-capability-native")
    try:
        t.call("Reset",dict(scene="gameplay",actors=[dict(key="w",species="witch_r",x=.5,z=-12.5)]))
        t.call("SetConfig",dict(mode="SPRINT"));f=t.acquire()
        def factory(**kw):return httpx.AsyncClient(**kw,verify=False,trust_env=False,follow_redirects=True)
        async with streamablehttp_client("https://127.0.0.1:8444/mcp",httpx_client_factory=factory) as streams:
            async with ClientSession(streams[0],streams[1]) as session:
                await session.initialize()
                tools=(await session.list_tools()).tools
                potion=next(tool for tool in tools if tool.name=="actor_cast_potion")
                assert potion.inputSchema["properties"]["args"]["properties"]["potion_kind"]["enum"]==["COMMAND","REVIVE","SUMMON"]
                async def call(name,args,n=1):
                    request=dict(world_uuid=t.world['world_uuid'],incarnation=t.world['incarnation'],
                        episode_id=t.world['episode_id'],env_session_id=t.env,**f,
                        expected_tick=t.world['tick'],args=args,request_id=str(uuid4()),n_ticks=n)
                    result=await session.call_tool(name,request)
                    assert not result.isError,result
                    value=json.loads(result.content[0].text);trace.append(dict(tool=name,args=request,result=value))
                    assert value['code']=='OK',value
                    t.world.update(value['observation']);return value
                z=t.actor()['position'][2]
                await call('actor_move',dict(world_dx=0,world_dz=1),10)
                assert t.actor()['position'][2]>z
                await call('actor_cast_potion',dict(potion_kind='SUMMON',launch_direction=dict(x=0,y=-1,z=0)),20)
                assert len(t.world['actors'])==4
                retry=await session.call_tool('actor_cast_potion',trace[-1]['args'])
                assert json.loads(retry.content[0].text)==trace[-1]['result']
                events=t.call('GetEvents')['events']
                assert any(e['event_type']=='POTION_THROW' and e['payload']['request_id']==trace[-1]['args']['request_id'] for e in events)
                assert sum(e['event_type']=='POTION_THROW' for e in events)==1
                print('MCP_CATALOG_SCHEMAS_MOVE_SUMMON_PASS')
    finally:t.close()

try:asyncio.run(main())
finally:Path('fan-out/mcp-generated-capabilities.json').write_text(json.dumps(trace,indent=2))
