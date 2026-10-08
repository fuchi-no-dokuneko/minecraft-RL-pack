from mcp_request import request_args
import asyncio
import json
from pathlib import Path
from uuid import uuid4
import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client
from mc_contracts.client import Client
from mc_contracts.process import owned
from endpoint_world import alternate_endpoint


async def exercise(instance):
    trace=[]
    client=Client()
    world=await asyncio.to_thread(client.wait_world,instance['world_uuid'],instance['incarnation'],180)
    command=owned(Path('02-minecraft-runtime/data/a/instance.json')).cmdline()
    assert '-Dmc.host=127.0.0.2' in command and '-Dmc.port=18443' in command
    def factory(**kw):return httpx.AsyncClient(**kw,verify=False,trust_env=False,follow_redirects=True)
    async with streamablehttp_client('https://127.0.0.2:18444/mcp',httpx_client_factory=factory) as streams:
        async with ClientSession(streams[0],streams[1]) as session:
            await session.initialize()
            async def call(name,args):
                args=await request_args(session,name,args)
                result=await session.call_tool(name,args);assert not result.isError
                value=result.structuredContent
                if value is None:value=json.loads(result.content[0].text)
                trace.append(dict(tool=name,args=args,result=value));return value
            listed=await call('list_worlds',{})
            assert any(w['world_uuid']==world['world_uuid'] for w in listed['worlds'])
            base=dict(world_uuid=world['world_uuid'])
            env=await call('acquire_environment',dict(base,job_id='endpoint-regression'))
            base['env_session_id']=env['env_session_id']
            reset=await call('reset_world',base);world.update(reset['observation'])
            result=await call('step_world',dict(base,episode_id=world['episode_id'],incarnation=world['incarnation'],
                expected_tick=0,n_ticks=10,actions=[],request_id=str(uuid4())))
            assert result['code']=='OK' and result['actual_ticks']==10 and result['world_uuid']==world['world_uuid']
            await call('release_environment',base)
    client.close()
    Path('fan-out/mc186-endpoint-result.json').write_text(json.dumps(dict(status='PASS',trace=trace,
        scope='IPv4 alternate loopback origin and ports; separate LAN host not used',driver_command=command),indent=2))


with alternate_endpoint() as instance:asyncio.run(exercise(instance))
print('BUG_08_NATIVE_DRIVER_HTTPS_MCP_ENDPOINT_PASS')
