import asyncio
import httpx
from mc_contracts.client import Client
from .cache import Calls
from .context import observe, exported, IDENTITY
from .provider import Provider
from .journal import Journal
from .models import AdapterError
from .flow import run


class Adapter:
    def __init__(self, app, config):
        self.app=app;self.url=config['control_url'];self.client=Client(self.url)
        self.provider=Provider(app,config);self.calls=Calls()
        self.journal=Journal(app/'data/requests.jsonl')

    async def observe(self, world_uuid, actor_uuid, format):
        state,actor=await asyncio.to_thread(observe,self.client,world_uuid,actor_uuid)
        return dict(code='OK',snapshot={k:state[k] for k in IDENTITY},
                    state_format=format,state=exported(state,actor,format))

    async def perform(self, request, execute):
        try:return await self.calls.run(request,execute,self._perform)
        except AdapterError as error:return error.result

    async def _perform(self, request, execute):
        try:result=await run(self,request,execute)
        except AdapterError as error:result=error.result
        except httpx.HTTPError as error:
            result=dict(code='WORLD_UNAVAILABLE',reason=type(error).__name__)
        self.journal.write(dict(kind='result',execute=execute,
            request=request.model_dump(mode='json'),result=result))
        return result

    async def close(self):
        await self.provider.http.aclose()
        self.client.close()
