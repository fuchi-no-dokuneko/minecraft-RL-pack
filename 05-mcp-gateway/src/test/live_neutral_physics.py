import asyncio,json
from pathlib import Path
from uuid import uuid4
import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client
from mc_contracts.client import Client
from mc_contracts.heartbeat import Heartbeat
from handoff_probe import Bridge
from neutral_fixture import prepare,check

trace=[];results=[]

async def run(bridge,lava):
    world=await asyncio.to_thread(prepare,lava)
    base=dict(world_uuid=world['world_uuid'])
    env=await bridge.call('acquire_environment',dict(base,job_id='mcp-neutral'))
    base['env_session_id']=env['env_session_id'];actor=world['actors'][0]['actor_uuid']
    lease=await bridge.call('acquire_actor',dict(base,actor_uuid=actor,controller_id='mcp'))
    frame=dict(actor_uuid=actor,actor_session_id=lease['actor_session_id'])
    heartbeat=Heartbeat(world,base['env_session_id'],[frame])
    try:
        first=(await bridge.call('observe_world',dict(world_uuid=world['world_uuid'])))['observation']
        await asyncio.sleep(1.2)
        waiting=(await bridge.call('observe_world',dict(world_uuid=world['world_uuid'])))['observation']
        assert waiting['tick']==first['tick']==0 and waiting['actors']==first['actors']
        rows=[first]
        for tick in range(100):
            out=await bridge.call('step_world',dict(base,incarnation=world['incarnation'],
                episode_id=world['episode_id'],expected_tick=tick,n_ticks=1,actions=[],request_id=str(uuid4())))
            assert out['actual_ticks']==1 and out['tick_end']==tick+1
            rows.append(out['observation'])
        client=Client()
        try:events=client.call(world,'GetEvents',{},base['env_session_id'])['events']
        finally:client.close()
        result=check(lava,rows,events);results.append(result)
        assert heartbeat.error is None,heartbeat.error
        print('MCP_NEUTRAL_NATIVE_PASS',result,flush=True)
    finally:
        heartbeat.close()
        await bridge.call('release_actor',dict(base,**frame))
        await bridge.call('release_environment',base)

async def main():
    def factory(**kw):return httpx.AsyncClient(**kw,verify=False,trust_env=False,follow_redirects=True)
    async with streamablehttp_client('https://127.0.0.1:8444/mcp',httpx_client_factory=factory) as streams:
        async with ClientSession(streams[0],streams[1]) as session:
            await session.initialize();bridge=Bridge(session,trace)
            for lava in (False,True):await run(bridge,lava)

try:asyncio.run(main())
finally:
    Path('fan-out/mcp-neutral-trace.json').write_text(json.dumps(trace,indent=2))
    Path('fan-out/mcp-neutral-results.json').write_text(json.dumps(results,indent=2))
