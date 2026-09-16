import asyncio,json
from pathlib import Path
from uuid import uuid4
import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client
from live_session import LiveWorld

trace=[]
async def main():
    t=LiveWorld('b','mcp-clone-native')
    try:
        t.call('Reset',dict(scene='gameplay',actors=[dict(key='r',species='human_r',x=0,z=-12.5)]))
        actor=t.actor('human_r')['actor_uuid'];tick=t.world['tick']
        def factory(**kw):return httpx.AsyncClient(**kw,verify=False,trust_env=False,follow_redirects=True)
        async with streamablehttp_client('https://127.0.0.1:8444/mcp',httpx_client_factory=factory) as streams:
            async with ClientSession(streams[0],streams[1]) as session:
                await session.initialize();tools=(await session.list_tools()).tools
                tool=next(v for v in tools if v.name=='actor_clone_human')
                assert 'env_session_id' in tool.inputSchema['required']
                request=dict(world_uuid=t.world['world_uuid'],incarnation=t.world['incarnation'],episode_id=t.world['episode_id'],
                    env_session_id=t.env,request_id=str(uuid4()),args=dict(source_actor_uuid=actor,position=dict(x=2,y=64,z=-12.5)))
                results=[]
                for _ in range(3):
                    response=await session.call_tool('actor_clone_human',request)
                    assert not response.isError,response
                    value=json.loads(response.content[0].text);trace.append(dict(request=request,result=value));results.append(value)
                    assert value['code']=='OK'
                assert results[0]==results[1]==results[2]
                request=dict(request,request_id=str(uuid4()),env_session_id='')
                response=await session.call_tool('actor_clone_human',request)
                value=json.loads(response.content[0].text);assert value['code']=='CONTROL_CONFLICT'
                trace.append(dict(request=request,result=value))
        t.call('Observe');assert len(t.world['actors'])==2 and t.world['tick']==tick
        print('MCP_CLONE_TEMPLATE_RETRY_SESSION_PASS')
    finally:t.close()

try:asyncio.run(main())
finally:Path('fan-out/mcp-clone-tool.json').write_text(json.dumps(trace,indent=2))
