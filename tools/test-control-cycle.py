import gzip,json,time
from pathlib import Path
from lab.rpc import Client

c=Client();records=[]
def call(method,**args):
    r=c.call(method,**args);records.append({'method':method,'args':args,'reply':r});return r
assert call('InitScenario',data={'seed':712367})['ok']
initial=call('Observe',actor_id='advanced')['data'];queued=[]
for owner in ['HUMAN','RL','MCP','BUILTIN']:
    lease=call('AcquireControl',actor_id='advanced',controller=owner)['data']['lease']
    s=call('Observe');action={'actor_id':'advanced','lease':lease,'sequence':1,'kind':'move','dx':1}
    r=call('SubmitAction',episode_id=s['data']['episode_id'],expected_tick=s['tick'],action=action)
    assert r['ok'];queued.append(r['request_id'])
    assert call('ReleaseControl',actor_id='advanced',data={'lease':lease})['ok']
    r=call('SubmitAction',episode_id=s['data']['episode_id'],expected_tick=s['tick'],action={**action,'sequence':2})
    assert r['code']=='INVALID_LEASE',r
assert call('AcquireControl',actor_id='advanced',controller='RL')['ok']
assert call('Step',expected_tick=call('Observe')['tick'],ticks=1)['ok']
state=call('Observe');actor=call('Observe',actor_id='advanced')['data']
assert actor['x']==initial['x']
assert not any(e['type']=='action' and e['details'].get('request_id') in queued for e in state['data']['events'])
out=Path('evidence/controls');out.mkdir(exist_ok=True)
with gzip.open(out/f'four-owner-monster-{time.time_ns()}.json.gz','wt') as f:json.dump(records,f)
print(json.dumps({'pass':True,'actor_id':'advanced','owners':4,'old_actions_executed':0}));c.close()
