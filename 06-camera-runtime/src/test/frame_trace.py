import json
from uuid import uuid4
from live_session import LiveWorld


class FrameWorld(LiveWorld):
    def __init__(self,name,evidence):
        super().__init__(name,evidence)
        self.path=self.path.with_suffix('.jsonl')
        self.path.write_text('')

    def call(self,op,args=None,code='OK',request_id=None):
        key=request_id or str(uuid4())
        request={k:self.world[k] for k in ['world_uuid','incarnation','episode_id']}
        result=self.client.call(self.world,op,args,self.env,key)
        recorded=dict(result)
        if 'frame' in recorded:
            recorded['frame']={k:v for k,v in result['frame'].items() if k!='rgb'}
        with self.path.open('a') as f:
            f.write(json.dumps(dict(request,operation=op,args=args,request_id=key,result=recorded))+'\n')
        assert result['code']==code,result
        if 'observation' in result:self.world.update(result['observation'])
        return result
