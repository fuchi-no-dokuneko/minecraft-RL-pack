import gzip,json,subprocess,time
from pathlib import Path
from lab.rpc import Client
from lab.x11_input import connect

c=Client();assert c.call('InitScenario')['ok'];press,transport=connect();press('r')
deadline=time.monotonic()+8
while c.call('Observe',actor_id='human')['data']['controller']!='HUMAN':
    assert time.monotonic()<deadline;time.sleep(.1)
before=c.call('Observe',actor_id='human');press('w');time.sleep(.3)
assert c.call('Observe',actor_id='human')['data']['z']==before['data']['z']
subprocess.run(['./run-python','tools/stop-observer.py'],check=True)
deadline=time.monotonic()+8
while True:
    state=c.call('Observe');actor=c.call('Observe',actor_id='human')
    if not actor['data']['lease']:break
    assert time.monotonic()<deadline;time.sleep(.1)
assert state['tick']==before['tick'] and state['data']['mode']=='FROZEN'
assert any(e['type']=='control_disconnected' for e in state['data']['events'])
queued=[e['details']['request_id'] for e in state['data']['events']
 if e['type']=='native_input' and e['details']['kind']=='move']
assert queued
assert c.call('AcquireControl',actor_id='human',controller='RL')['ok']
assert c.call('Step',expected_tick=state['tick'],ticks=1)['ok']
after=c.call('Observe',actor_id='human');assert after['data']['z']==before['data']['z']
assert not any(e['type']=='action' and e['details'].get('request_id') in queued
 for e in c.call('Observe')['data']['events'])
result={'pass':True,'transport':transport,'before':before,'disconnected':state,'after':after}
with gzip.open(Path('evidence/controls')/f'native-disconnect-{time.time_ns()}.json.gz','wt') as f:json.dump(result,f)
print(json.dumps({'pass':True,'tick_wait_delta':state['tick']-before['tick'],'old_action_executed':False}));c.close()
