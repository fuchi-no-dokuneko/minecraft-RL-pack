"""Real MCP retries keep request identity, episode and control bookkeeping."""
import asyncio,json
from pathlib import Path
from uuid import uuid4
import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client
from mcp_request import request_args,CONTROL

trace=[]
async def main():
    factory=lambda **kw:httpx.AsyncClient(**kw,verify=False,trust_env=False,follow_redirects=True)
    wid=json.loads(Path('02-minecraft-runtime/data/a/instance.json').read_text())['world_uuid']
    async with streamablehttp_client('https://127.0.0.1:18444/mcp',httpx_client_factory=factory) as streams:
        async with ClientSession(streams[0],streams[1]) as session:
            await session.initialize()
            for tool in (await session.list_tools()).tools:
                if tool.name in CONTROL:assert {'request_id','incarnation','episode_id'}<=set(tool.inputSchema['required'])
            async def send(name,args):
                reply=await session.call_tool(name,args);assert not reply.isError,reply
                value=json.loads(reply.content[0].text);trace.append(dict(tool=name,args=args,result=value))
                assert value['code']=='OK',value
                return value
            async def once(name,args):
                args=await request_args(session,name,args);value=await send(name,args)
                for _ in range(2):assert await send(name,args)==value
                return args,value
            acquire,env=await once('acquire_environment',dict(world_uuid=wid,job_id='mcp-retry'))
            base=dict(world_uuid=wid,env_session_id=env['env_session_id'])
            _,reset=await once('reset_world',base);world=reset['observation']
            actor=world['actors'][0]['actor_uuid']
            _,lease=await once('acquire_actor',dict(base,actor_uuid=actor,controller_id='mcp-retry'))
            assert await send('acquire_environment',acquire)==env
            await asyncio.sleep(7)
            step=await send('step_world',dict(base,episode_id=world['episode_id'],incarnation=world['incarnation'],
                request_id=str(uuid4()),expected_tick=0,n_ticks=1,actions=[dict(actor_uuid=actor,actor_session_id=lease['actor_session_id'])]))
            assert step['tick_end']==1
            _,new=await once('transfer_actor',dict(base,actor_uuid=actor,actor_session_id=lease['actor_session_id'],next_controller_id='next'))
            await once('release_actor',dict(base,actor_uuid=actor,actor_session_id=new['actor_session_id']))
            await once('release_environment',base)
    print('MCP_ALL_CONTROL_REQUEST_RETRIES_PASS')

try:asyncio.run(main())
finally:Path('fan-out/review-mcp-retries.json').write_text(json.dumps(trace,indent=2))
