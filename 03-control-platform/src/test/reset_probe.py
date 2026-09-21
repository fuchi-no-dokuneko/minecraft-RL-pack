import json
import time
from pathlib import Path
from uuid import uuid4
from live_session import LiveWorld


class ResetProbe(LiveWorld):
    def call(self,op,args=None,code='OK',request_id=None):
        key=request_id or str(uuid4());start=time.perf_counter()
        result=self.client.call(self.world,op,args,self.env,key)
        with self.path.with_suffix('.jsonl').open('a') as f:
            f.write(json.dumps(dict(operation=op,args=args,request_id=key,result=result,duration=time.perf_counter()-start))+'\n')
        assert result['code']==code,result
        if 'observation' in result:self.world.update(result['observation'])
        return result

    def region(self):
        region=dict(dimension_id='minecraft:overworld',xmin=-1,ymin=63,zmin=-15,xmax=6,ymax=67,zmax=-8)
        fields=['blocks','scheduled_updates','light']
        result=self.call('GetRegionSnapshot',dict(region=region,fields=fields,required_fields=fields,page_size=256))
        assert result['next_cursor'] is None and result['tick']==0
        return [{k:v for k,v in row.items() if k not in {'native_trigger_tick','sub_tick_order'}} for row in result['records']]

    def facts(self):
        value=json.loads(json.dumps(self.world))
        for key in ('snapshot_id','world_uuid','incarnation','episode_id','command_seq','connected','chunk_loading'):
            value.pop(key,None)
        for actor in value['actors']:
            for key in ('entity_uuid','entity_id'):actor.pop(key,None)
        return value
