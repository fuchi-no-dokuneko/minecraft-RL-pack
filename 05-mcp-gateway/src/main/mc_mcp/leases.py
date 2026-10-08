"""Renew only leases whose MCP transport still answers protocol pings."""
import asyncio
from contextlib import asynccontextmanager
from .lease_order import LeaseOrder
from .lease_renewal import renew


class Leases:
    def __init__(self,client):
        self.client,self.tasks,self.actors,self.envs=client,{},{},{}
        self.order=LeaseOrder();self.worlds={}

    def acquire(self,session,world,env):
        self.prepare(world);self.envs[world['world_uuid']]=env
        self.start(session,world)

    def actor(self,session,world,actor,lease):
        self.prepare(world);self.actors.setdefault(world['world_uuid'],{})[actor]=lease
        self.start(session,world)

    def prepare(self,world):
        wid=world['world_uuid'];old=self.worlds.get(wid)
        if old and old['incarnation']!=world['incarnation']:
            task=self.tasks.pop(wid,None)
            if task:task.cancel()
            self.envs.pop(wid,None);self.actors.pop(wid,None)
        self.worlds[wid]=world

    def start(self,session,world):
        wid=world['world_uuid'];task=self.tasks.get(wid)
        if task is None or task.done():self.tasks[wid]=asyncio.create_task(renew(self,session,world))

    def released(self,wid,operation,args,env):
        if operation=='ReleaseEnvironment':
            if self.envs.get(wid)!=env:return
            self.envs.pop(wid,None)
        elif operation in {'ReleaseActor','TransferActor'}:
            leases=self.actors.get(wid,{})
            if leases.get(args['actor_uuid'])==args['actor_session_id']:leases.pop(args['actor_uuid'],None)

    async def close(self):
        tasks=list(self.tasks.values())
        for task in tasks:task.cancel()
        await asyncio.gather(*tasks,return_exceptions=True)


def lifecycle(client):
    @asynccontextmanager
    async def lifespan(server):
        leases=Leases(client)
        try:yield leases
        finally:await leases.close()
    return lifespan


def owned(mcp):
    return mcp.get_context().request_context.lifespan_context
