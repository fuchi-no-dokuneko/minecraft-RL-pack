"""Atomic episode metadata, with independent asynchronous writers per world."""
import asyncio,hashlib,json,os,logging
from concurrent.futures import ThreadPoolExecutor


class EpisodeStore:
    def __init__(self,path):
        self.path=path;self.root=path.with_suffix('.worlds')
        self.latest={};self.tasks={};self.pools={}

    def read(self):
        legacy=json.loads(self.path.read_text()) if self.path.exists() else []
        rows=[];worlds=set()
        if self.root.exists():
            for file in self.root.glob('*.json'):
                values=json.loads(file.read_text());rows.extend(values)
                worlds.update(item['world_uuid'] for item in values)
        return [item for item in legacy if item['world_uuid'] not in worlds]+rows

    def write(self,world,rows):
        self.root.mkdir(parents=True,exist_ok=True)
        target=self.root/(hashlib.sha256(world.encode()).hexdigest()+'.json')
        temporary=target.with_suffix('.tmp');temporary.write_text(json.dumps(rows))
        with temporary.open('rb') as stream:os.fsync(stream.fileno())
        temporary.replace(target)
        fd=os.open(self.root,os.O_RDONLY|os.O_DIRECTORY)
        try:os.fsync(fd)
        finally:os.close(fd)

    def submit(self,world,rows):
        try:loop=asyncio.get_running_loop()
        except RuntimeError:self.write(world,rows);return
        self.latest[world]=rows
        self.start(world)

    def start(self,world):
        old=self.tasks.get(world)
        if old is not None and not old.done():return
        if old is not None and not old.cancelled() and old.exception():
            logging.getLogger(__name__).warning('Retrying episode persistence for %s: %s',world,old.exception())
        if world in self.latest:self.tasks[world]=asyncio.create_task(self.drain(world))

    async def drain(self,world):
        pool=self.pools.get(world)
        if pool is None:pool=self.pools[world]=ThreadPoolExecutor(max_workers=1,thread_name_prefix='episodes')
        while world in self.latest:
            rows=self.latest[world]
            await asyncio.get_running_loop().run_in_executor(pool,self.write,world,rows)
            if self.latest.get(world) is rows:self.latest.pop(world)

    async def flush(self,world):
        self.start(world)
        task=self.tasks.get(world)
        if task:await asyncio.shield(task)

    async def close(self):
        try:
            results=await asyncio.gather(*(self.flush(w) for w in self.tasks),return_exceptions=True)
        finally:
            for pool in self.pools.values():await asyncio.to_thread(pool.shutdown,wait=True)
        for result in results:
            if isinstance(result,BaseException):raise result
