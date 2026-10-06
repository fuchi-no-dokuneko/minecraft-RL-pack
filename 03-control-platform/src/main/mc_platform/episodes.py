import json
from collections import OrderedDict


class Episodes:
    def __init__(self,path=None):
        self.path=path
        self.items=OrderedDict()
        if path and path.exists():
            for item in json.loads(path.read_text()):self.items[self.key(item)]=item

    @staticmethod
    def key(item):
        return item['world_uuid'],item['incarnation'],item['episode_id']

    def set(self,world,status='RUNNING',reason=''):
        episode=world.info.get('episode_id')
        if not episode:return
        item=dict(world_uuid=world.world_uuid,incarnation=world.incarnation,episode_id=episode,
            status=status,reason=reason,tick=world.info.get('tick',0))
        if status=='RUNNING' and self.key(item) in self.items:
            world.info['episode_status']=self.items[self.key(item)]['status'];return
        world.info['episode_status']=status
        self.items[self.key(item)]=item
        while len(self.items)>4096:self.items.popitem(last=False)
        if self.path:
            self.path.parent.mkdir(parents=True,exist_ok=True)
            temporary=self.path.with_suffix('.tmp')
            temporary.write_text(json.dumps(list(self.items.values())))
            temporary.replace(self.path)

    def abort(self,registry,world,reason):
        key=(world.world_uuid,world.incarnation,world.info.get('episode_id'))
        if self.items.get(key,{}).get('status','RUNNING')!='RUNNING':return
        self.set(world,'ABORTED',reason)
        world.info['episode_status']='ABORTED'
        registry.event(world,'EPISODE_ABORTED',dict(reason=reason,status='ABORTED',sampling='discard'))

    def install(self,app):
        @app.get('/api/episodes/{world_uuid}/{incarnation}/{episode_id}')
        async def episode(world_uuid:str,incarnation:int,episode_id:str):
            item=self.items.get((world_uuid,incarnation,episode_id))
            return dict(code='OK',episode=item) if item else dict(code='EPISODE_UNKNOWN')
