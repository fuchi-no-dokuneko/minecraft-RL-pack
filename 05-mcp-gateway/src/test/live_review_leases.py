from mcp_request import request_args
"""Use only MCP tools; protocol pings must cover model think time."""
import asyncio,json
from pathlib import Path
from uuid import uuid4
import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client

trace=[]
async def main():
    factory=lambda **kw:httpx.AsyncClient(**kw,verify=False,trust_env=False,follow_redirects=True)
    wid=json.loads(Path('02-minecraft-runtime/data/a/instance.json').read_text())['world_uuid']
    for attempt in range(2):
        async with streamablehttp_client('https://127.0.0.1:18444/mcp',httpx_client_factory=factory) as streams:
            async with ClientSession(streams[0],streams[1]) as session:
                await session.initialize()
                async def call(name,**args):
                    args=await request_args(session,name,args)
                    raw=await session.call_tool(name,args)
                    assert not raw.isError,raw
                    value=json.loads(raw.content[0].text)
                    trace.append(dict(tool=name,args=args,result=value))
                    assert value['code']=='OK',value
                    return value
                env=await call('acquire_environment',world_uuid=wid,job_id='pure-mcp')
                base=dict(world_uuid=wid,env_session_id=env['env_session_id'])
                world=(await call('reset_world',**base))['observation']
                actor=world['actors'][0]['actor_uuid']
                lease=await call('acquire_actor',**base,actor_uuid=actor,controller_id='pure-mcp')
                if not attempt:
                    for _ in range(7):
                        await asyncio.sleep(1)
                        obs=await call('observe_world',world_uuid=wid)
                        assert obs['observation']['tick']==0
                    await asyncio.sleep(7)
                    step=await call('step_world',**base,incarnation=world['incarnation'],
                        episode_id=world['episode_id'],expected_tick=0,n_ticks=1,
                        actions=[dict(actor_uuid=actor,actor_session_id=lease['actor_session_id'])],request_id=str(uuid4()))
                    assert step['actual_ticks']==1
                else:
                    await call('release_actor',**base,actor_uuid=actor,actor_session_id=lease['actor_session_id'])
                    await call('release_environment',**base)
        # No tool activity or SDK heartbeat after this transport disconnects.
        if not attempt:await asyncio.sleep(7)
    print('MCP_IDLE_OBSERVATION_DISCONNECT_EXPIRY_PASS')

try:asyncio.run(main())
finally:Path('fan-out/review-mcp-lease.json').write_text(json.dumps(trace,indent=2))
