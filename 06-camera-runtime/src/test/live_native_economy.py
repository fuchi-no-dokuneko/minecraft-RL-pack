import json,time
from pathlib import Path
from native_ready import wait_view
from native_economy_fixture import setup
from economy_probe import EconomyProbe
from economy_purchase_case import purchase

world=setup();p=EconomyProbe();result={};path=Path('fan-out/native-economy-result.json')
try:
    wait_view(world_uuid=world['world_uuid'],incarnation=world['incarnation'],episode_id=world['episode_id'])
    p.menu(0);p.wait(lambda s:bool(s.get('lease')));time.sleep(.4)
    p.button(3);view=p.view();assert view['station']['kind']=='birth'
    before=p.read();assert before['tick']==0
    p.queue();p.point(75,125);p.point(75,125);time.sleep(.3)
    assert p.read()['tick']==0 and p.actor()['skills']['soul_balance']==20
    after=p.apply();children=[a for a in after['actors'] if a['species']=='human_s']
    assert len(children)==1 and len(after['transactions'])==1
    assert p.actor(after)['skills']['soul_balance']==10
    child=children[0]
    assert child['actor_uuid'] not in {a['actor_uuid'] for a in before['actors']}
    assert child['inventory']==[] and child['life_index']==1
    assert child['max_health'] in (20,24) and child['attack_damage'] in (1,2) and child['armor'] in (0,2)
    result['birth']=after['transactions'][0];result['birth_image']=p.capture('native-economy-birth')
    result['birth_events']=p.call('GetEvents')
    purchase(p,result)
    result.update(status='PASS',world_uuid=world['world_uuid'],initial_episode_id=world['episode_id'],final_state=p.read())
    p.menu(sum(a['species'] in ('human_r','witch_r') for a in p.read()['actors']))
    p.wait(lambda s:not s.get('lease'))
    print('NATIVE_ECONOMY_BIRTH_PURCHASE_COMPONENTS_REJECTION_RESET_PASS',flush=True)
except Exception as error:result.update(status='FAIL',error=repr(error));raise
finally:path.write_text(json.dumps(result,indent=2));p.close('native-economy')
