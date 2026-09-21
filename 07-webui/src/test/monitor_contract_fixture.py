import json
from pathlib import Path
from advancement_fixture import AdvancementWorld

out={}
for index,name in enumerate(('a','b')):
    t=AdvancementWorld(name,'monitor-contract-'+name)
    try:
        actors=[dict(key='watch-'+s,species=s,x=x,z=-12.5,souls=40 if s=='human_r' else 0)
            for s,x in [('witch_r',.5),('human_r',5.5),('human_s',7.)]]
        table=dict(item_id='minecraft:crafting_table',count=1)
        t.call('Reset',dict(scene='gameplay',seed=11+index,actors=actors,config=dict(
            initial_stock=[table],initial_potions=1,hunger_enabled=index==0)))
        t.call('SetConfig',dict(mode='SPRINT'))
        r=t.actor('human_r')['actor_uuid'];s=t.actor('human_s')['actor_uuid'];f=t.control(r)
        t.item(f,table)
        t.step(1,[dict(f,operation=dict(action_type='purchase',args=dict(block_pos=[5,64,-10],soul_amount=15)))])
        t.step(1,[dict(f,operation=dict(action_type='trade_souls',args=dict(recipient_actor_uuid=s,amount=1)))])
        achievement=t.query(r,'mc:soul_trade');assert achievement['done']
        t.step(61)
        before=t.actor('human_s')['health']
        t.step(1,[dict(f,operation=dict(action_type='attack',args=dict(target_actor_uuid=s)))])
        assert t.actor('human_s')['health']<before
        events=t.call('GetEvents')['events']
        purchase=next(e for e in events if e['event_type']=='PURCHASE')
        reward=next(e for e in events if e['event_id']==achievement['reward_event_id'])
        damage=t.call('GetDamageLedger',dict(region_id='score',page_size=16))
        assert damage['total_damage']>0
        if name=='b':t.call('SetCamera',dict(camera_id='uat',mode='tracking',actor_uuid=r,offset=[-3,4,0],fov=50))
        out[name]=dict(world=t.world,purchase=purchase,achievement=achievement,reward=reward,damage=damage)
    finally:t.close()
Path('fan-out/monitor-contract-fixture.json').write_text(json.dumps(out,indent=2))
print('NATIVE_MONITOR_TRANSACTION_ADVANCEMENT_DAMAGE_FIXTURES_PASS')
