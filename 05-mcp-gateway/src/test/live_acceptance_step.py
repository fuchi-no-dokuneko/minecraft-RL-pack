import asyncio,json
from pathlib import Path
from uuid import uuid4
import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client
from handoff_probe import Bridge

trace=[];out={}


async def main():
    def factory(**kw):return httpx.AsyncClient(**kw,verify=False,trust_env=False,follow_redirects=True)
    async with streamablehttp_client('https://127.0.0.1:8444/mcp',httpx_client_factory=factory) as streams:
        async with ClientSession(streams[0],streams[1]) as session:
            await session.initialize();b=Bridge(session,trace)
            wid=json.loads(Path('02-minecraft-runtime/data/b/instance.json').read_text())['world_uuid']
            env=(await b.call('acquire_environment',dict(world_uuid=wid,job_id='acceptance-G02')))['env_session_id']
            base=dict(world_uuid=wid,env_session_id=env);lease=None
            try:
                world=(await b.call('reset_world',dict(base,scene='castle_smoke',seed=11)))['observation']
                actor=world['actors'][0]['actor_uuid']
                lease=(await b.call('acquire_actor',dict(base,actor_uuid=actor,controller_id='mcp')))['actor_session_id']
                moved=await b.step(world,env,actor,lease,0);assert moved['tick_end']==10
                result=await b.call('step_world',dict(base,incarnation=world['incarnation'],episode_id=world['episode_id'],
                    expected_tick=10,n_ticks=1,request_id=str(uuid4()),actions=[dict(actor_uuid=actor,actor_session_id=lease)]))
                assert result['tick_end']==11 and result['actual_ticks']==1
                assert result['observation']['actors'][0]['actor_uuid']==actor
                out.update(status='PASS',moved=moved,neutral=result)
            finally:
                if lease:await b.call('release_actor',dict(base,actor_uuid=actor,actor_session_id=lease))
                await b.call('release_environment',base)

try:asyncio.run(main());print('G02_MCP_TICK10_TICK11_PASS')
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:out['trace']=trace;Path('fan-out/acceptance-step-result.json').write_text(json.dumps(out,indent=2))
