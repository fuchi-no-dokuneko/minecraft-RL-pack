"""Independent writer/connection/executor per world, with legacy result reads."""
import asyncio,hashlib,threading
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from .history import History


class WorldHistory:
    def __init__(self,path,result_limit=256):
        self.path=Path(path);self.root=self.path.with_suffix('.worlds')
        self.root.mkdir(parents=True,exist_ok=True)
        self.legacy=History(path,result_limit)
        self.limit=result_limit;self.stores={};self.locks={};self.pools={}
        self.guard=threading.Lock()

    def shard(self,world):
        with self.guard:lock=self.locks.setdefault(world,threading.Lock())
        with lock:
            if world not in self.stores:
                name=hashlib.sha256(world.encode()).hexdigest()+'.sqlite3'
                self.stores[world]=History(self.root/name,self.limit)
            return self.stores[world]

    async def run(self,method,*args):
        first=args[0]
        world=first.world_uuid if method=='maintain' else first if method=='lookup' else first[0]
        pool=self.pools.get(world)
        if pool is None:
            pool=ThreadPoolExecutor(max_workers=1,thread_name_prefix='history')
            self.pools[world]=pool
        return await asyncio.get_running_loop().run_in_executor(pool,getattr(self,method),*args)

    def get(self,key):
        value=self.shard(key[0]).get(key)
        return self.legacy.get(key) if value is None else value

    def begin(self,key):self.shard(key[0]).begin(key)
    def finish(self,key,value):self.shard(key[0]).finish(key,value)
    def maintain(self,world):self.shard(world.world_uuid).maintain(world)

    def lookup(self,world,request):
        choices=[]
        for store in (self.legacy,self.shard(world)):
            row=store.db.execute('SELECT max(incarnation) FROM operations WHERE world=? AND request=?',(world,request)).fetchone()
            if row[0] is not None:choices.append((row[0],store))
        if not choices:return dict(status='OUTCOME_UNKNOWN')
        return max(choices,key=lambda item:item[0])[1].lookup(world,request)

    def close(self):
        for pool in self.pools.values():pool.shutdown(wait=True)
