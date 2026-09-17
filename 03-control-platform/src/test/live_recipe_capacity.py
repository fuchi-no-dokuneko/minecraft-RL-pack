import json
from pathlib import Path
from live_session import LiveWorld
from recipe_fixture import action,count

t=LiveWorld('b','recipe-capacity-trace');path=Path('fan-out/recipe-capacity-result.json')
try:
    dirt=dict(item_id='minecraft:dirt',count=1);log=dict(item_id='minecraft:oak_log',count=3)
    stone=dict(item_id='minecraft:cobblestone',count=64)
    t.call('Reset',dict(scene='gameplay',actors=[dict(key='r',species='human_r',x=.5,z=-12.5)],
        config=dict(initial_stock=[dirt,log]+[stone]*35)))
    f=t.acquire('human_r')
    def transfer(item,operation='withdraw'):
        t.step(1,[dict(f,operation=dict(action_type='storage',args=dict(operation=operation,human_r_uuid=f['actor_uuid'],item=item)))])
    transfer(dirt)
    for slot in (36,1):t.step(1,[action(t,f,'slot_click',slot=slot,button=0,slot_action='PICKUP')])
    transfer(log)
    for _ in range(35):transfer(stone)
    before=t.actor('human_r');tick=t.world['tick']
    assert len(before['inventory'])==36
    fill=action(t,f,'fill_recipe',recipe_id='minecraft:oak_planks',craft_all=False)
    rejected=t.step(1,[fill],code='NO_CAPACITY');t.call('Observe')
    assert rejected['actual_ticks']==0 and t.actor('human_r')==before and t.world['tick']==tick
    transfer(stone,'deposit');t.step(1,[fill])
    screen=t.actor('human_r')['player_screen']
    output=next(s['stack'] for s in screen['slots'] if s['slot']==0)
    assert output['item_id']=='minecraft:oak_planks' and output['count']==4
    assert count(t,'minecraft:dirt')==1 and count(t,'minecraft:oak_log')==2
    path.write_text(json.dumps(dict(status='PASS',world_uuid=t.world['world_uuid'],episode_id=t.world['episode_id'],
        rejected_tick=tick,tick=t.world['tick'],rejection=rejected,screen=screen),indent=2))
    print('NATIVE_RECIPE_RETURN_CAPACITY_REJECT_RECOVER_PASS',flush=True)
except Exception as error:
    path.write_text(json.dumps(dict(status='FAIL',error=repr(error)),indent=2));raise
finally:t.close()
