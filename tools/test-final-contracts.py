"""Close explicit effective-multiplier and inheritance evidence gaps on live A."""
import gzip,json,time
from pathlib import Path
from lab.rpc import Client

c=Client();records=[]
def call(method,**args):
    r=c.call(method,**args);records.append({'method':method,'args':args,'reply':r});assert r['ok'],r;return r
def step(n):return call('Step',ticks=n,expected_tick=call('Observe')['tick'])
def actor(id):return call('Observe',actor_id=id)['data']
def control():return call('AcquireControl',actor_id='human',controller='RL')['data']['lease']
def ability(lease,sequence,name,**extra):
    s=call('Observe');return call('SubmitAction',expected_tick=s['tick'],episode_id=s['data']['episode_id'],
      action={'actor_id':'human','lease':lease,'sequence':sequence,'kind':'ability','ability':name,**extra})
def multiplier():return call('GetSpawnConfig',data={'point':[0,-60,16],'source':'scheduled'})['data']['effective']['multiplier']
try:
    call('InitScenario',data={'seed':712367});lease=control()
    ability(lease,1,'region');step(20);assert multiplier()==2
    call('Fixture',data={'op':'regulator','multiplier':3,'duration_ticks':60})
    ability(lease,2,'region');step(1);assert multiplier()==3
    step(20);assert multiplier()==3
    step(40);assert multiplier()==1
    call('InitScenario',data={'seed':712367});assert not call('GetSpawnConfig')['data']['effects']
    call('Fixture',data={'op':'actor','actor_id':'monster','species':'humanoid'});lease=control()
    parents={id:actor(id) for id in ['human','monster']}
    config=json.loads(Path('server/config/content-config/lifecycle.json').read_text())['breeding']
    tick=call('Observe')['tick'];ability(lease,1,'breed',target_id='monster');step(config['gestation_ticks'])
    state=call('Observe');child=next(a for a in state['data']['actors'] if a['source']=='birth')
    assert child['parents']==['human','monster'] and child['lineage_seed']==712367
    assert child['birth_tick']==tick+config['gestation_ticks'] and not child['mature']
    assert set(child['abilities'])==set(parents['human']['abilities'])&set(parents['monster']['abilities'])
    assert child['actor_id'] not in parents and child['login_account']==''
    for id,before in parents.items():assert actor(id)['resources']==before['resources']-config['resource_cost']
    step(config['growth_ticks']);assert actor(child['actor_id'])['mature']
    print(json.dumps({'pass':True,'multipliers':[2,3,3,1],'birth':child['birth_tick'],'mature':child['mature_tick']}))
finally:
    out=Path('evidence/integration/final-contracts.json.gz')
    with gzip.open(out,'wt') as f:json.dump(records,f)
    c.close()
