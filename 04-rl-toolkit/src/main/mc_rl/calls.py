def available(env):
    if getattr(env,'pending_handoff',None):
        raise RuntimeError('CONTROL_CONFLICT: resolve or close the pending handoff first')


def invoke(env,method,args,request_id):
    result=env.client.call(env.world,method,args,getattr(env,'session',''),request_id)
    if result['code']!='OK':raise RuntimeError(f'discard transition: {result}')
    if 'observation' in result:env.world.update(result['observation'])
    return result
