from mcp_request import request_args
import json
from uuid import uuid4


class Bridge:
    def __init__(self,session,trace,look=None):self.session,self.trace,self.look=session,trace,look
    async def call(self,name,args,code='OK'):
        args=await request_args(self.session,name,args)
        reply=await self.session.call_tool(name,args);assert not reply.isError
        result=json.loads(reply.content[0].text)
        self.trace.append(dict(tool=name,args=args,result=result))
        assert result.get('code','OK')==code,result
        return result
    async def step(self,world,env,actor,lease,tick):
        frame=dict(actor_uuid=actor,actor_session_id=lease,move=dict(world_dx=0,world_dz=1))
        if self.look is not None:frame['look']=self.look
        return await self.call('step_world',dict(world_uuid=world['world_uuid'],incarnation=world['incarnation'],
            episode_id=world['episode_id'],env_session_id=env,request_id=str(uuid4()),expected_tick=tick,
            n_ticks=10,actions=[frame]))
    async def prepare(self,wid):
        env=(await self.call('acquire_environment',dict(world_uuid=wid,job_id='mcp-handoff')))['env_session_id']
        base=dict(world_uuid=wid,env_session_id=env)
        world=(await self.call('reset_world',dict(base,seed=11,scene='castle_smoke')))['observation']
        actor=world['actors'][0]['actor_uuid']
        old=(await self.call('acquire_actor',dict(base,actor_uuid=actor,controller_id='mcp')))['actor_session_id']
        moved=await self.step(world,env,actor,old,0);assert moved['tick_end']==10
        lease=(await self.call('transfer_actor',dict(base,actor_uuid=actor,actor_session_id=old,
            next_controller_id='gym-handoff')))['actor_session_id']
        await self.call('release_environment',dict(base,mode='FROZEN'))
        return dict(world_uuid=wid,incarnation=world['incarnation'],episode_id=world['episode_id'],
            episode_seed=11,actor_uuid=actor,actor_session_id=lease,tick=10,event_cursor=moved['event_cursor'],
            visited_cells=moved['observation']['visited_cells'],old_actor_session_id=old,old_env_session_id=env)
