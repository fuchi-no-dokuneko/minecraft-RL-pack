"""Verify grounded jump on the still-running earlier server artifact."""
import gzip,json,time
from pathlib import Path
from lab.rpc import Client

c=Client('b');records=[]
def call(method,**args):
    r=c.call(method,**args);records.append({'method':method,'args':args,'reply':r});assert r['ok'],r;return r
scene=call('InitScenario');lease=call('AcquireControl',actor_id='human',controller='HUMAN')['data']['lease']
call('Step',expected_tick=scene['tick'],ticks=3)
before=call('Observe',actor_id='human')
call('SubmitAction',expected_tick=before['tick'],episode_id=scene['data']['episode_id'],
 action={'actor_id':'human','lease':lease,'sequence':1,'kind':'jump'})
call('Step',expected_tick=before['tick'],ticks=1)
after=call('Observe',actor_id='human')
result={'pass':after['data']['y']>before['data']['y'],'before_y':before['data']['y'],'after_y':after['data']['y'],'records':records}
with gzip.open(Path('evidence/controls')/f'grounded-jump-{time.time_ns()}.json.gz','wt') as f:json.dump(result,f)
print(json.dumps({k:v for k,v in result.items() if k!='records'}));c.close();assert result['pass']
