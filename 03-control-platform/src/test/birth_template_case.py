from advancement_fixture import AdvancementWorld
from reset_probe import ResetProbe

class BirthProbe(AdvancementWorld):call=ResetProbe.call

TABLE=dict(item_id='minecraft:crafting_table',count=1)

def setup(t,kind,seed):
    t.call('Reset',dict(scene='gameplay',seed=seed,actors=[
        dict(key='parent',species='human_r',x=-4.5,z=-12.5,souls=20),
        dict(key='reference',species=kind,x=12.5,z=-14.5)],
        config=dict(birth_actor_kind=kind,initial_stock=[TABLE],day_minutes=600,pickup_species=[])))
    return t.world['actors'][1]

def compare_template(child,reference):
    assert child['body']['player_abilities']==reference['body']['player_abilities']
    assert child['body']['player_abilities']==dict(game_mode='survival',invulnerable=False,
        flying=False,allow_flying=False,creative=False,allow_modify_world=True,walk_speed=.1,fly_speed=.05)
    for key in ('inventory','food','saturation','exhaustion','life_index'):
        assert child[key]==reference[key],(key,child[key],reference[key])
    assert child['inventory']==[] and child['skills']['soul_balance']==0
    for key in ('type','slot_count'):
        assert child['player_screen'][key]==reference['player_screen'][key]
    assert child['max_health'] in (20,24) and child['attack_damage'] in (1,2) and child['armor'] in (0,2)
    assert child['health']==child['max_health']

def birth(t,frame,reference):
    result=t.step(1,[dict(frame,operation=dict(action_type='reproduce',args=dict(block_pos=[-5,64,-10])))])
    transaction=t.world['transactions'][-1]['payload'];child=transaction['actor_delta']
    actual=next(a for a in t.world['actors'] if a['actor_uuid']==child['actor_uuid'])
    compare_template(actual,reference)
    assert transaction['resource_delta']==-10 and transaction['status']=='COMMITTED'
    assert transaction['initial_advancements']==[]
    assert actual['actor_uuid'] not in (frame['actor_uuid'],reference['actor_uuid'])
    return actual,transaction,result

def progress(t,actor):
    rows=[];cursor=0
    while True:
        result=t.call('GetAdvancements',dict(actor_uuid=actor,cursor=cursor,page_size=256))
        rows.extend(result['advancements'])
        if result['next_cursor'] is None:break
        cursor=result['next_cursor']
    assert len(rows)==result['total']
    return rows

def earned(rows):
    return [(r['advancement_id'],r['done'],[c['criterion'] for c in r['criteria'] if c['obtained']])
        for r in rows if r['done'] or any(c['obtained'] for c in r['criteria'])]
