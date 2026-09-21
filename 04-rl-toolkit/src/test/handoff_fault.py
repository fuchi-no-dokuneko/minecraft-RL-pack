import httpx


class HandoffFault:
    def __init__(self,client,operation,when):
        self.original=client.call;self.operation=operation;self.when=when
        self.fired=False;self.calls=[];client.call=self.call

    def call(self,world,operation,args=None,env_session_id='',request_id=None):
        fault=operation==self.operation and not self.fired
        if fault:self.fired=True
        record=dict(operation=operation,args=args,request_id=request_id)
        if fault and self.when=='before':
            record['fault']='before submission';self.calls.append(record)
            raise httpx.ReadTimeout('Injected before submission')
        result=self.original(world,operation,args,env_session_id,request_id)
        record['result']=result;self.calls.append(record)
        if fault:
            record['fault']='response lost after commit'
            raise httpx.ReadTimeout('Injected after committed response')
        return result


def clean(env):
    if env.closed:return
    env.client.call=getattr(env,'original_call',env.client.call)
    result=env.client.call(env.world,'Observe')
    if result['code']=='OK':
        env.world.update(result['observation'])
        env.leases[:]=[dict(actor_uuid=a['actor_uuid'],actor_session_id=a['actor_session_id'])
            for a in env.world['actors'] if a['actor_session_id']]
    env.close()


def pending_guards(env):
    tick,seed=env.world['tick'],env.reset_seed
    for operation in (lambda:env.step(0),lambda:env.reset(seed=99),lambda:env.handoff('different')):
        try:operation()
        except RuntimeError:pass
        else:raise AssertionError('Pending handoff allowed a conflicting operation')
    assert env.world['tick']==tick and env.reset_seed==seed
    assert env.last_transition is None
