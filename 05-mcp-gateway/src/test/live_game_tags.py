from mcp_request import request_args
import asyncio,json
from pathlib import Path
from uuid import uuid4
import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client
from mc_contracts.game_tags import GameToolType
from live_session import LiveWorld

trace=[]


async def main():
    t=LiveWorld('a','mcp-game-tags-native')
    try:
        t.call('Reset',dict(scene='gameplay'))
        def factory(**kwargs):return httpx.AsyncClient(**kwargs,verify=False,trust_env=False,follow_redirects=True)
        async with streamablehttp_client('https://127.0.0.1:8444/mcp',httpx_client_factory=factory) as streams:
            async with ClientSession(streams[0],streams[1]) as session:
                await session.initialize();tools=(await session.list_tools()).tools
                enums={tag.value for tag in GameToolType}
                assert all(set(tool.inputSchema['properties']['game_type']['enum'])==enums for tool in tools)
                async def call(name,tag,**args):
                    args['game_type']=tag
                    args=await request_args(session,name,args)
                    result=await session.call_tool(name,args)
                    assert not result.isError,result
                    assert result.meta['game_type']==tag and result.meta['tool_name']==name
                    value=json.loads(result.content[0].text)
                    assert value.get('code','OK')=='OK',value
                    trace.append(dict(tool=name,args=args,metadata=result.meta,result=value))
                    if 'observation' in value:t.world.update(value['observation'])
                    return value
                await call('list_worlds','game_other')
                await call('observe_world','game_state_public',world_uuid=t.world['world_uuid'])
                actor=t.actor();f=dict(actor_uuid=actor['actor_uuid'])
                lease=await call('acquire_actor','game_control',world_uuid=t.world['world_uuid'],
                    **f,env_session_id=t.env,controller_id='mcp-tag-test')
                f['actor_session_id']=lease['actor_session_id'];t.leases.append(f)
                await call('actor_move','game_act',world_uuid=t.world['world_uuid'],incarnation=t.world['incarnation'],
                    episode_id=t.world['episode_id'],env_session_id=t.env,**f,expected_tick=t.world['tick'],
                    args=dict(world_dx=0,world_dz=1),request_id=str(uuid4()),n_ticks=1)
                state=await call('observe_actor','game_state_private',world_uuid=t.world['world_uuid'],actor_uuid=f['actor_uuid'])
                assert state['actor']==t.actor() and state['tick']==t.world['tick']==1
                print('NATIVE_MCP_FIVE_ENUM_TAGS_ACTOR_QUERY_PASS',flush=True)
    finally:t.close()


try:asyncio.run(main())
finally:Path('fan-out/mcp-game-tags-result.json').write_text(json.dumps(trace,indent=2))
