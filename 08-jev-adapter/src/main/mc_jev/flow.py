import asyncio
from mc_contracts.heartbeat import Heartbeat
from .context import observe, validate, exported, checked, IDENTITY
from .choices import prepare, tool_call
from .models import AdapterError


async def run(adapter, request, execute):
    call=lambda op,args=None:asyncio.to_thread(adapter.client.call,state,op,args,request.env_session_id)
    state,actor=await asyncio.to_thread(observe,adapter.client,request.world_uuid,request.actor_uuid)
    validate(request,state,actor)
    lease=dict(actor_uuid=request.actor_uuid,actor_session_id=request.actor_session_id)
    checked(await call('Heartbeat',dict(actors=[lease])))
    heartbeat=Heartbeat(state,request.env_session_id,[lease],adapter.url)
    try:
        capabilities=checked(await call('GetCapabilities'))['capabilities']
        choices=prepare(adapter.app,request,actor,capabilities)
        criteria={c.name:dict(description=c.description,action=c.model_dump(exclude={'name','description'},exclude_none=True)) for c in choices}
        receipt=await adapter.provider.decide(exported(state,actor,request.state_format),request.instructions,criteria)
        adapter.journal.write(dict(kind='provider',request_id=request.request_id,receipt=receipt))
        after,selected=await asyncio.to_thread(observe,adapter.client,request.world_uuid,request.actor_uuid)
        validate(request,after,selected)
        response=receipt['response'];answer=response['answers']['action']
        choice=next(c for c in choices if c.name==answer['choice'])
        proposed=tool_call(request,choice)
        result=dict(code='OK',request_id=request.request_id,
            snapshot={k:state[k] for k in IDENTITY},actor_before=actor,
            model=response['model'],answer=answer,usage=response.get('usage',{}),
            provider_ms=receipt['milliseconds'],wait_ticks=after['tick']-state['tick'],mcp_call=proposed)
        if execute:
            args={k:proposed['arguments'][k] for k in ('expected_tick','n_ticks','actions')}
            transition=await asyncio.to_thread(adapter.client.call,state,'Step',args,request.env_session_id,request.request_id)
            result.update(code=transition['code'],transition=transition)
        return result
    finally:await asyncio.to_thread(heartbeat.close)
