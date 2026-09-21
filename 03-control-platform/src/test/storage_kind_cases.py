from mc_contracts.client import Client
from live_session import LiveWorld
from storage_kind_pages import read
from storage_kind_race import race,frame


def before(ids):
    initial=[dict(item_id=k,count=1,components={'minecraft:custom_data':{'ordinal':i}}) for i,k in enumerate(ids)]
    t=LiveWorld('storage-probe','storage-kinds-before');out=dict(readers=[])
    try:
        t.call('Reset',dict(scene='gameplay',seed=11,config=dict(initial_stock=initial),actors=[
            dict(key='a',species='human_r',x=-3,z=-12),dict(key='b',species='human_r',x=3,z=-12)]))
        for label in ('human-a','human-b','agent'):
            client=Client()
            try:items,meta=read(client,t.world,t.env,label)
            finally:client.close()
            assert items==initial and meta['distinct_item_ids']==10000
            out['readers'].append(meta)
        lease,out['race']=race(t,initial[0])
        t.call('SetConfig',dict(shared_storage_enabled=False))
        t.step(1,[frame(lease,initial[1])],code='FEATURE_DISABLED')
        items,out['disabled']=read(t.client,t.world,t.env,'disabled')
        assert items==initial[1:] and not out['disabled']['enabled']
        assert sum(s['stack']['count'] for a in t.world['actors'] for s in a['inventory'])==1
        out.update(world_uuid=t.world['world_uuid'],incarnation=t.world['incarnation'],episode_id=t.world['episode_id'],tick=t.world['tick'])
        return initial,out
    finally:t.close()


def after(initial,prior):
    t=LiveWorld('storage-probe','storage-kinds-after');out={}
    try:
        assert t.world['world_uuid']==prior['world_uuid'] and t.world['incarnation']==prior['incarnation']+1
        assert t.world['episode_id']==prior['episode_id'] and t.world['tick']==prior['tick']
        items,out['reloaded']=read(t.client,t.world,t.env,'reloaded')
        assert items==initial[1:] and not out['reloaded']['enabled']
        inventory=[s['stack'] for a in t.world['actors'] for s in a['inventory']]
        assert inventory==[initial[0]]
        t.call('Reset');items,out['reset']=read(t.client,t.world,t.env,'reset')
        assert items==initial and out['reset']['enabled'] and out['reset']['tick']==0
        assert all(not a['inventory'] for a in t.world['actors'])
        out.update(status='PASS',restored_inventory=inventory)
        return out
    finally:t.close()
