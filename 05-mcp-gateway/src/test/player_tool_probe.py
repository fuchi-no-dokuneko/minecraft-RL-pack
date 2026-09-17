import json
from uuid import uuid4


class PlayerTools:
    def __init__(self,session,world):self.session,self.world,self.frame,self.trace=session,world,{},[]
    async def call(self,args,tool='actor_player_interact',ticks=1,code='OK',request=None):
        t=self.world
        request=request or dict(world_uuid=t.world['world_uuid'],incarnation=t.world['incarnation'],
            episode_id=t.world['episode_id'],env_session_id=t.env,**self.frame,
            expected_tick=t.world['tick'],args=args,request_id=str(uuid4()),n_ticks=ticks)
        reply=await self.session.call_tool(tool,request);assert not reply.isError,reply
        result=json.loads(reply.content[0].text);self.trace.append(dict(tool=tool,request=request,result=result))
        assert result['code']==code,result
        if 'observation' in result:t.world.update(result['observation'])
        return result
