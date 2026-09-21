import json
from pathlib import Path
from gameplay_probe import GameplayProbe

t=GameplayProbe('a','player-xp-trace');out={};path=Path('fan-out/player-xp-result.json')
item=dict(item_id='minecraft:experience_bottle',count=4,components={})


def state():
    value=next(e for e in t.entities() if e['entity_uuid']==t.actor('human_r')['entity_uuid'])['nbt']
    return {k:value[k] for k in ('XpLevel','XpP','XpTotal','XpSeed')}


try:
    t.call('Reset',dict(scene='gameplay',actors=[dict(key='r',species='human_r',x=-9.5,z=-14.5)],
        config=dict(initial_stock=[item])))
    frame=t.acquire('human_r');t.call('SetConfig',dict(mode='SPRINT'));out['initial']=state()
    assert out['initial']['XpLevel']==out['initial']['XpTotal']==0
    t.step(1,[dict(frame,operation=dict(action_type='storage',args=dict(operation='withdraw',
        human_r_uuid=frame['actor_uuid'],item=item)))])
    for _ in range(4):
        t.step(40,[dict(frame,look=dict(yaw=0,pitch=90),operation=dict(action_type='player_interact',
            args=dict(operation_id='use_item')))])
    out['earned']=state();out['actor']=t.actor('human_r')
    assert out['earned']['XpTotal']>=12 and out['earned']['XpLevel']>=1
    assert not any(v['stack']['item_id']==item['item_id'] for v in t.actor('human_r')['player_screen']['slots'])
    t.call('Reset');out['reset']=state()
    assert out['reset']['XpLevel']==out['reset']['XpTotal']==0
    out['status']='PASS';print('NATIVE_PLAYER_XP_BOTTLE_PICKUP_RESET_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:path.write_text(json.dumps(out,indent=2));t.close()
