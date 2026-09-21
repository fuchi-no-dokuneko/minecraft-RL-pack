import argparse,json,math
from pathlib import Path
from portal_fixture import PortalWorld
from dimension_soul_case import prepare,orbs

parser=argparse.ArgumentParser();parser.add_argument('--output',default='fan-out/dimension-souls-result.json')
args=parser.parse_args();t=PortalWorld('a','dimension-souls-trace');out={}
try:
    f,actor=prepare(t);out['traveler']=actor
    result=t.step(1,[dict(f,operation=dict(action_type='drop_souls',args=dict(amount=1)))])
    out.update(drop=result,nether=orbs(t,'minecraft:the_nether',actor['position']),overworld=orbs(t,'minecraft:overworld',actor['position']))
    assert sum(r['soul_count'] for r in out['nether'])==1 and not out['overworld'],'SOUL_SPAWN_DIMENSION_MISMATCH'
    assert t.actor('human_r')['skills']['soul_balance']==4
    t.call('Reset');out['after_reset']=orbs(t,'minecraft:the_nether',actor['position'])
    assert not out['after_reset'],'RESET_LEFT_NETHER_SOUL'
    assert t.world['ground_souls']==0 and t.actor('human_r')['skills']['soul_balance']==5
    t.release_actors();f,actor=prepare(t,['human_s'],(actor['position'][0],actor['position'][2]))
    t.step(1,[dict(f,operation=dict(action_type='drop_souls',args=dict(amount=1)))])
    home=t.actor('human_s');out['other_dimension_actor']=home
    out['attraction_case']=orbs(t,'minecraft:the_nether',actor['position'])
    orb=out['attraction_case'][0]
    assert home['life_state']=='ALIVE' and math.dist(home['position'],orb['position'])<=10
    assert home['dimension_id']!=actor['dimension_id'] and not orb['attraction']['eligible']
    out['status']='PASS';print('NATIVE_NETHER_SOUL_DROP_RESET_PASS')
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    t.close();Path(args.output).write_text(json.dumps(out,indent=2))
