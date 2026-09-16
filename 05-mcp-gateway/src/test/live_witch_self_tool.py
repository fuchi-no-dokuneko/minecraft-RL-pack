import asyncio,json
from pathlib import Path
from uuid import uuid4
import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client
from live_session import LiveWorld

trace=[]
async def main():
    t=LiveWorld('b','mcp-witch-self-native')
    try:
        t.call('Reset',dict(scene='gameplay',actors=[dict(key='w',species='witch_r',x=.5,z=-12.5),
            dict(key='h',species='human_r',x=2.5,z=-12.5)]))
        witch=t.acquire();human=t.acquire('human_r');t.call('SetConfig',dict(mode='SPRINT'))
        t.step(61);t.step(1,[dict(human,operation=dict(action_type='attack',args=dict(target_actor_uuid=witch['actor_uuid'])))])
        def factory(**kw):return httpx.AsyncClient(**kw,verify=False,trust_env=False,follow_redirects=True)
        async with streamablehttp_client('https://127.0.0.1:8444/mcp',httpx_client_factory=factory) as streams:
            async with ClientSession(streams[0],streams[1]) as session:
                await session.initialize();tools=(await session.list_tools()).tools
                tool=next(v for v in tools if v.name=='actor_use_self_ability')
                assert len(tool.inputSchema['properties']['args']['properties']['ability_id']['enum'])==4
                request=dict(world_uuid=t.world['world_uuid'],incarnation=t.world['incarnation'],episode_id=t.world['episode_id'],
                    env_session_id=t.env,request_id=str(uuid4()),expected_tick=t.world['tick'],n_ticks=34,
                    **witch,args=dict(ability_id='minecraft:healing'))
                for _ in range(3):
                    reply=await session.call_tool('actor_use_self_ability',request)
                    assert not reply.isError
                    result=json.loads(reply.content[0].text);trace.append(dict(request=request,result=result))
                    assert result['code']=='OK'
                assert trace[0]['result']==trace[1]['result']==trace[2]['result']
        t.call('Observe');assert t.actor()['health']==t.actor()['max_health']
        events=t.call('GetEvents')['events']
        starts=[e for e in events if e['event_type']=='SELF_ABILITY_STARTED']
        assert len(starts)==1 and starts[0]['payload']['request_id']==request['request_id']
        print('MCP_WITCH_SELF_HEALING_SCHEMA_RETRY_PASS')
    finally:t.close()

try:asyncio.run(main())
finally:Path('fan-out/mcp-witch-self-tool.json').write_text(json.dumps(trace,indent=2))
