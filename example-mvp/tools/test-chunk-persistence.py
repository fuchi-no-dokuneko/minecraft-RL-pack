"""Unload a real remote chunk, then reload both custom monster variants."""
import gzip,json,time
from pathlib import Path
from lab.rpc import Client

c=Client();records=[]
def call(method,**args):
    r=c.call(method,**args);records.append({'method':method,'args':args,'reply':r});assert r['ok'],r;return r
def probe(mode='status'):return call('Fixture',data={'op':'chunk_probe','mode':mode})['data']
call('InitScenario');probe('load')
for id,x in [('monster',514),('advanced',518)]:call('Fixture',data={'op':'actor','actor_id':id,'x':x,'z':514})
call('Step',expected_tick=call('Observe')['tick'],ticks=5)
before=[call('Observe',actor_id=id)['data'] for id in ['monster','advanced']]
call('Save');probe('unload');deadline=time.monotonic()+20
while probe()['loaded']:
    if time.monotonic()>deadline:break
    time.sleep(.2)
if probe()['loaded']:
    call('SetMode',data={'mode':'SPRINT'});call('Step',expected_tick=call('Observe')['tick'],ticks=400)
    deadline=time.monotonic()+20
    while probe()['loaded'] and time.monotonic()<deadline:time.sleep(.2)
unloaded=probe();assert not unloaded['loaded'],unloaded
assert 'monster' not in unloaded['actors'] and 'advanced' not in unloaded['actors']
probe('load');deadline=time.monotonic()+20
while True:
    state=call('Observe');actors={a['actor_id']:a for a in state['data']['actors']}
    if all(id in actors for id in ['monster','advanced']):break
    assert time.monotonic()<deadline,'ENTITY_RELOAD_TIMEOUT';time.sleep(.2)
after=[actors[id] for id in ['monster','advanced']];equal=before==after
result={'pass':equal,'before':before,'after':after,'records':records}
with gzip.open(Path('evidence/persistence')/f'chunk-reload-{time.time_ns()}.json.gz','wt') as f:json.dump(result,f)
print(json.dumps({'pass':equal,'unloaded':unloaded,'variants':[a['variant_id'] for a in after]}));c.close();assert equal
