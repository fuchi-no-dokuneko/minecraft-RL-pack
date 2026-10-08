"""Renew only leases whose MCP transport still answers protocol pings."""
import asyncio
from contextlib import asynccontextmanager


class Leases:
    def __init__(self,client):
        self.client,self.tasks,self.actors=client,{},{}

    def acquire(self,session,world,env):
        wid=world['world_uuid']
        old=self.tasks.pop(wid,None)
        if old:old.cancel()
        self.actors[wid]={}
        self.tasks[wid]=asyncio.create_task(self.renew(session,world,env))

    def actor(self,wid,actor,lease):
        self.actors.setdefault(wid,{})[actor]=lease

    def released(self,wid,operation,args):
        if operation=='ReleaseEnvironment':
            task=self.tasks.pop(wid,None)
            if task:task.cancel()
            self.actors.pop(wid,None)
        elif operation in {'ReleaseActor','TransferActor'}:
            self.actors.get(wid,{}).pop(args['actor_uuid'],None)

    async def renew(self,session,initial,env):
        wid=initial['world_uuid']
        try:
            while True:
                await asyncio.sleep(1)
                async with asyncio.timeout(3):
                    await session.send_ping()
                    worlds=await asyncio.to_thread(self.client.worlds)
                    world=next(w for w in worlds if w['world_uuid']==wid)
                    if world['incarnation']!=initial['incarnation']:return
                    native={a['actor_uuid']:a.get('actor_session_id') for a in world['actors']}
                    leases=self.actors.get(wid,{})
                    actors=[dict(actor_uuid=a,actor_session_id=s) for a,s in list(leases.items()) if native.get(a)==s]
                    result=await asyncio.to_thread(self.client.call,world,'Heartbeat',dict(actors=actors),env)
                    if result['code']=='CONTROL_CONFLICT':
                        result=await asyncio.to_thread(self.client.call,world,'Heartbeat',{},env)
                    if result['code']!='OK':return
        except asyncio.CancelledError:raise
        except Exception:return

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
