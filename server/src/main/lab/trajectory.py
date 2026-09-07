"""Server-scheduled input experiments avoid wall-clock RPC timing differences."""
import time
from .rpc import Client

def trial(instance,mode,entries,ticks=60,reference=False,mechanisms=False):
    c=Client(instance);log=[]
    def call(method,**args):
        r=c.call(method,**args);log.append({'method':method,'args':args,'reply':r});assert r['ok'],r;return r
    scene=call('InitScenario',data={'seed':712367,'reference':reference})
    call('Fixture',data={'op':'circuits'})
    call('Step',ticks=20,expected_tick=scene['tick'])
    if mechanisms:
        call('Fixture',data={'op':'actor','actor_id':'monster','species':'humanoid'})
        for actor in ['human','advanced']:call('AcquireControl',actor_id=actor,controller='RL')
    call('Fixture',data={'op':'script','entries':entries,'ticks':ticks})
    beginning=call('Fixture',data={'op':'trace_begin'})['data']['start_tick']
    from .process_state import read_process
    process=read_process(instance);cpu=process.cpu_times();rss=process.memory_info().rss
    start=time.perf_counter()
    call('SetMode',data={'mode':mode})
    if mode=='PLAY':
        deadline=time.monotonic()+ticks/20+15
        while True:
            state=call('Observe')
            if state['data']['mode']=='FROZEN':break
            if time.monotonic()>deadline:raise TimeoutError('PLAY_SCRIPT_TIMEOUT')
            time.sleep(.1)
    else:call('Step',ticks=ticks,expected_tick=beginning)
    elapsed=time.perf_counter()-start
    trace=call('Fixture',data={'op':'trace_read'})['data'];c.close()
    cpu_after=process.cpu_times()
    metrics={'cpu_percent':100*((cpu_after.user+cpu_after.system)-(cpu.user+cpu.system))/elapsed,
      'rss_before':rss,'rss_after':process.memory_info().rss}
    return {'metrics':metrics,'instance':instance,'mode':mode,'wall_seconds':elapsed,'trace':trace,'rpc':log}

def normalize(result,actors=False):
    frames=result['trace']['frames'];start=result['trace']['start_tick']
    orders=[t['order'] for f in frames for t in f['updates']['pending_block_ticks']]
    order=min(orders,default=0)
    def clean(value,key=''):
        if isinstance(value,dict):
            return {k:clean(v,k) for k,v in value.items() if k not in ['uuid','projectile_uuid','item_uuid','request_id','lease','episode_id']}
        if isinstance(value,list):return [clean(v,key) for v in value]
        if isinstance(value,(int,float)):
            if key=='order':return value-order
            if key=='tick' or key=='trigger_tick':return value-start
            if key in ['birth_tick','mature_tick','expiry_tick','shoot_ready','ability_ready','death_tick','expires','created_tick','due'] and value>0:return value-start
        return value
    keys=['relative_tick','circuits','updates']+(['actors','events','projectiles'] if actors else [])
    return [clean({k:f[k] for k in keys}) for f in frames]
