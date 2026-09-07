import gzip,json,time
from pathlib import Path
from lab.rpc import Client

c=Client();records=[]
def call(method,**args):
    r=c.call(method,**args);records.append({'method':method,'args':args,'reply':r});assert r['ok'],r;return r
def configure(data):return call('SetSpawnConfig',expected_tick=call('Observe')['tick'],data=data)
def step(n):return call('Step',expected_tick=call('Observe')['tick'],ticks=n)
def action(sequence,ability):
    state=call('Observe')
    call('SubmitAction',expected_tick=state['tick'],episode_id=state['data']['episode_id'],
      action={'actor_id':'human','lease':lease,'sequence':sequence,'kind':'ability','ability':ability})
root=Path('evidence/spawning');root.mkdir(exist_ok=True)
try:
    call('InitScenario',data={'seed':712367,'natural_spawning':True})
    configure({'scope':'global','frequency':1,'cap':100})
    for region in ['west','east']:configure({'scope':region,'frequency':0,'cap':100,'sources':['scheduled']})
    call('Fixture',data={'op':'natural_window'})
    call('SetMode',data={'mode':'SPRINT'})
    for n in [400,800,1600]:
        step(n);ledger=call('GetSpawnConfig')['data']['ledger']
        if ledger.get('natural',{}).get('success',0)>0:break
    assert ledger.get('natural',{}).get('success',0)>0,ledger
    lease=call('AcquireControl',actor_id='human',controller='RL')['data']['lease']
    action(1,'summon');step(1);step(20)
    configure({'scope':'west','frequency':10,'cap':100,'sources':['scheduled','item']})
    action(2,'region');step(20)
    ledger=call('GetSpawnConfig')['data']['ledger']
    for source in ['natural','skill','item']:
        counts=ledger[source];assert counts['success']>0
        assert counts['attempt']==counts['success']+counts.get('rejected',0),counts
    result={'pass':True,'ledger':ledger,'tick':call('Observe')['tick']}
finally:
    with gzip.open(root/f'native-sources-{time.time_ns()}.json.gz','wt') as f:json.dump(records,f)
    c.close()
(root/f'native-sources-result-{time.time_ns()}.json').write_text(json.dumps(result,indent=2));print(json.dumps(result))
