import asyncio,json
from pathlib import Path
from uuid import uuid4
import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client
from mc_contracts.task import TaskDefinition
from handoff_probe import Bridge

trace=[];out={}


async def main():
    def factory(**kw):return httpx.AsyncClient(**kw,verify=False,trust_env=False,follow_redirects=True)
    async with streamablehttp_client('https://127.0.0.1:8444/mcp',httpx_client_factory=factory) as streams:
        async with ClientSession(streams[0],streams[1]) as session:
            await session.initialize();b=Bridge(session,trace)
            schema=next(t.inputSchema for t in (await session.list_tools()).tools if t.name=='reset_world')
            assert 'EnvironmentDefinition' in json.dumps(schema);out['schema']=schema
            wid=json.loads(Path('02-minecraft-runtime/data/a/instance.json').read_text())['world_uuid']
            env=(await b.call('acquire_environment',dict(world_uuid=wid,job_id='mcp-actor-task')))['env_session_id']
            base=dict(world_uuid=wid,env_session_id=env);lease=None
            try:
                definition=TaskDefinition.model_validate(dict(stop_spec=dict(castle_success=False,tick_limit=2000),
                    environment=dict(actor_kind='witch_r',step_ticks=20,observation_fields=['x','health','summon'],
                    actions=[{},dict(operation=dict(action_type='cast_potion',args=dict(potion_kind='SUMMON',
                        launch_direction=dict(x=.8,y=-.6,z=0))))]))).model_dump(mode='json',exclude_none=True)
                world=(await b.call('reset_world',dict(base,scene='gameplay',task_definition=definition)))['observation']
                actor=world['actors'][0]['actor_uuid']
                lease=(await b.call('acquire_actor',dict(base,actor_uuid=actor,controller_id='mcp')))['actor_session_id']
                frame=dict(definition['environment']['actions'][1],actor_uuid=actor,actor_session_id=lease)
                result=await b.call('step_world',dict(base,incarnation=world['incarnation'],episode_id=world['episode_id'],
                    request_id=str(uuid4()),expected_tick=0,n_ticks=20,actions=[frame]))
                assert result['observation']['task_definition']==definition
                assert result['actual_ticks']==20 and len(result['observation']['actors'])==9
                assert result['observation']['actors'][0]['skills']['potions']['SUMMON']==0
                out.update(status='PASS',result=result)
            finally:
                if lease:await b.call('release_actor',dict(base,actor_uuid=actor,actor_session_id=lease))
                await b.call('release_environment',base)

try:asyncio.run(main());print('MCP_SHARED_ACTOR_TASK_NATIVE_SUMMON_PASS')
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:out['trace']=trace;Path('fan-out/mcp-actor-task-result.json').write_text(json.dumps(out,indent=2))
