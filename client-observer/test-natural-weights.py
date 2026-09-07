import gzip,json,time
from pathlib import Path
from lab.rpc import Client

c=Client();records=[]
def call(method,**args):
    r=c.call(method,**args);records.append({'method':method,'args':args,'reply':r});assert r['ok'],r;return r
call('InitScenario',data={'seed':712367,'natural_spawning':True})
call('SetSpawnConfig',expected_tick=call('Observe')['tick'],data={
 'scope':'global','frequency':1,'sources':['natural'],'weights':{'sentinel':1,'humanoid':0},'cap':100})
for region in ['west','east']:
    call('SetSpawnConfig',expected_tick=call('Observe')['tick'],data={
      'scope':region,'frequency':0,'sources':['scheduled'],'cap':100})
call('Fixture',data={'op':'natural_window'});call('SetMode',data={'mode':'SPRINT'})
for ticks in [400,800,1600]:
    state=call('Step',expected_tick=call('Observe')['tick'],ticks=ticks)
    actors=[a for a in state['data']['actors'] if a['source']=='natural']
    if actors:break
assert actors and all(a['species_id']=='sentinel' for a in actors)
ledger=call('GetSpawnConfig')['data']['ledger']['natural']
assert ledger['success']==len(actors) and ledger['attempt']==ledger['success']+ledger.get('rejected',0)
root=Path('evidence/spawning');root.mkdir(exist_ok=True)
result={'pass':True,'actors':len(actors),'ledger':ledger,'records':records}
with gzip.open(root/f'natural-weights-{time.time_ns()}.json.gz','wt') as f:json.dump(result,f)
print(json.dumps({k:v for k,v in result.items() if k!='records'}));c.close()
