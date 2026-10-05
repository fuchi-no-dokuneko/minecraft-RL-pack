from concurrent.futures import ThreadPoolExecutor
from mc_contracts.client import Client


def frame(lease,item,operation='withdraw'):
    return dict(lease,operation=dict(action_type='storage',args=dict(
        operation=operation,human_r_uuid=lease['actor_uuid'],item=item)))


def race(t,item):
    leases=[]
    for actor in t.world['actors']:
        result=t.call('AcquireActor',dict(actor_uuid=actor['actor_uuid'],controller_id='storage-kinds'))
        lease=dict(actor_uuid=actor['actor_uuid'],actor_session_id=result['actor_session_id'])
        leases.append(lease);t.leases.append(lease)
    def submit(lease):
        client=Client()
        try:return client.call(t.world,'Step',dict(expected_tick=0,n_ticks=1,actions=[frame(lease,item)]),t.env)
        finally:client.close()
    with ThreadPoolExecutor(2) as pool:results=list(pool.map(submit,leases))
    assert sum(r['code']=='OK' for r in results)==1,results
    t.call('Observe')
    inventory=[s['stack'] for a in t.world['actors'] for s in a['inventory']]
    assert inventory==[item],inventory
    winner=next(a for a in t.world['actors'] if a['inventory'])
    lease=next(a for a in leases if a['actor_uuid']==winner['actor_uuid'])
    return lease,dict(results=results,inventory=inventory)
