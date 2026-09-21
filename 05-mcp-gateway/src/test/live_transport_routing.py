import asyncio,json
from pathlib import Path
import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client
from handoff_probe import Bridge
from live_session import LiveWorld
from transport_actions import exercise
from transport_ports import inspect_transport
from transport_sse import EventProbe

out={};worlds=[];trace=[];feed=None


async def main():
    global feed
    for name in ('a','b'):
        t=LiveWorld(name,'transport-'+name);worlds.append(t)
        t.call('Reset',dict(scene='gameplay',seed=11,actors=[dict(key='route',species='witch_r',x=.5,z=-12.5)]))
        t.call('SetConfig',dict(mode='SPRINT'))
    frames=[dict(t.acquire(),move=dict(world_dx=i,world_dz=1-i)) for i,t in enumerate(worlds)]
    out['ports_before']=inspect_transport();feed=EventProbe()
    def factory(**kwargs):return httpx.AsyncClient(**kwargs,verify=False,trust_env=False,follow_redirects=True)
    async with streamablehttp_client('https://127.0.0.1:8444/mcp',httpx_client_factory=factory) as streams:
        async with ClientSession(streams[0],streams[1]) as session:
            await session.initialize();bridge=Bridge(session,trace)
            requests,rows=await exercise(bridge,worlds,frames)
    events=feed.matching(requests)
    for event in events:
        domain=event['payload'];action=domain['payload'];expected=requests[action['request_id']]
        for key in ('world_uuid','episode_id','tick'):
            assert event[key]==domain[key]==expected[key],key
        assert action['frame']['actor_uuid']==expected['actor_uuid']
        assert action['env_session_id']==expected['env_session_id'] and action['game_thread']
    for t in worlds:assert t.world['tick']==15
    assert worlds[0].actor()['position'][2]>-12.5 and worlds[1].actor()['position'][0]>.5
    out.update(status='PASS',ports_after=inspect_transport(),actions=rows,sse_events=events,mcp_trace=trace,
        scope='Same-host IPv4 TLS HTTP/2 WorldLink HTTPS MCP SSE; LAN unmeasured')


try:
    asyncio.run(main());print('NATIVE_TWO_PORT_TLS_HTTP2_MCP_HTTPS_SSE_ROUTING_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    if feed:feed.close()
    for t in worlds:t.close()
    Path('fan-out/transport-routing-result.json').write_text(json.dumps(out,indent=2))
