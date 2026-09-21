import asyncio
import json
from pathlib import Path
from uuid import uuid4
import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client
from handoff_probe import Bridge

trace=[];out={}


async def main():
    def factory(**kwargs):return httpx.AsyncClient(**kwargs,verify=False,trust_env=False,follow_redirects=True)
    async with streamablehttp_client('https://127.0.0.1:8444/mcp',httpx_client_factory=factory) as streams:
        async with ClientSession(streams[0],streams[1]) as session:
            await session.initialize();bridge=Bridge(session,trace)
            schema=next(t.inputSchema for t in (await session.list_tools()).tools if t.name=='reset_world')
            assert 'task_definition' in schema['properties']
            out['schema']=schema
            wid=json.loads(Path('02-minecraft-runtime/data/b/instance.json').read_text())['world_uuid']
            env=(await bridge.call('acquire_environment',dict(world_uuid=wid,job_id='mcp-task')))['env_session_id']
            base=dict(world_uuid=wid,env_session_id=env)
            try:
                task=dict(exploration=.5,success=3,stop_spec=dict(tick_limit=7))
                world=(await bridge.call('reset_world',dict(base,task_definition=task)))['observation']
                assert world['task_definition']==task
                result=await bridge.call('step_world',dict(base,incarnation=world['incarnation'],
                    episode_id=world['episode_id'],expected_tick=0,n_ticks=10,actions=[],request_id=str(uuid4())))
                assert result['actual_ticks']==7 and result['truncated'] and result['reward']==0
                out.update(status='PASS',result=result)
            finally:await bridge.call('release_environment',base)


try:
    asyncio.run(main());print('MCP_TASK_SCHEMA_NATIVE_STEP_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    out['trace']=trace
    Path('fan-out/mcp-task-definition-result.json').write_text(json.dumps(out,indent=2))
