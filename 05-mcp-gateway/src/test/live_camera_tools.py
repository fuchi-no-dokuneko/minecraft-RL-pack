import asyncio,json
from pathlib import Path
from uuid import uuid4
import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client
from live_session import LiveWorld

trace=[]
async def main():
    t=LiveWorld('a','mcp-camera-native')
    try:
        t.call('Reset',dict(scene='castle_smoke',seed=11))
        actor=t.actor('witch_r')['actor_uuid'];before=t.world['tick']
        def factory(**kw):return httpx.AsyncClient(**kw,verify=False,trust_env=False,follow_redirects=True)
        async with streamablehttp_client('https://127.0.0.1:8444/mcp',httpx_client_factory=factory) as streams:
            async with ClientSession(streams[0],streams[1]) as session:
                await session.initialize()
                tools=(await session.list_tools()).tools
                config=next(v for v in tools if v.name=='camera_configure')
                assert 'tracking' in config.inputSchema['properties']['args']['properties']['mode']['enum']
                async def call(name,args):
                    request=dict(world_uuid=t.world['world_uuid'],incarnation=t.world['incarnation'],
                        episode_id=t.world['episode_id'],args=args,request_id=str(uuid4()))
                    response=await session.call_tool(name,request)
                    assert not response.isError,response
                    value=json.loads(response.content[0].text)
                    trace.append(dict(tool=name,args=request,result=value));return value
                result=await call('camera_configure',dict(camera_id='uat',mode='tracking',actor_uuid=actor,offset=[0,4.5,-4]))
                assert result['code']=='OK' and result['applied_tick']==before
                listed=await call('camera_list',{})
                view=next(v for v in listed['cameras'] if v['camera_id']=='uat')
                assert view['camera']['actor_uuid']==actor and view['tick']==before
                bad=await call('camera_configure',dict(camera_id='uat',mode='tracking',fov=0))
                assert bad['code']=='CONFIG_INVALID'
                t.call('Observe');assert t.world['tick']==before
                print('MCP_CAMERA_SCHEMA_CONFIG_QUERY_WITHOUT_WORLD_LEASE_PASS')
    finally:t.close()

try:asyncio.run(main())
finally:Path('fan-out/mcp-camera-tools.json').write_text(json.dumps(trace,indent=2))
