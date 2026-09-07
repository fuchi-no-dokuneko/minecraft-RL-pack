import gzip,json,time
from pathlib import Path
from lab.rpc import Client
from lab.x11_input import connect
from lab.observer import capture

c=Client();records=[];root=Path('evidence/controls');root.mkdir(exist_ok=True)
def call(method,**args):
    r=c.call(method,**args);records.append({'method':method,'args':args,'reply':r});assert r['ok'],r;return r
def actor(id='human'):return call('Observe',actor_id=id)['data']
def step(n):return call('Step',ticks=n,expected_tick=call('Observe')['tick'])
def wait(predicate):
    end=time.monotonic()+8
    while True:
        value=call('Observe')
        if predicate(value):return value
        assert time.monotonic()<end,'NATIVE_KEY_NOT_APPLIED'
        time.sleep(.1)
def key(name,kind):
    before=call('Observe');count=sum(e['type']=='native_input' and e['details']['kind']==kind for e in before['data']['events'])
    press(name)
    return wait(lambda s:sum(e['type']=='native_input' and e['details']['kind']==kind for e in s['data']['events'])>count)
try:
    call('InitScenario',data={'seed':712367})
    call('Fixture',data={'op':'actor','actor_id':'human','x':0,'z':4})
    step(3)
    _,frame=capture(c,output=root/'native-input-start');assert frame['ready'],frame
    press,transport=connect();key('r','take');assert actor()['controller']=='HUMAN'
    before=actor();key('w','move');assert actor()['z']==before['z']
    step(1);assert actor()['z']==before['z']-.25
    key('space','jump');step(1);assert actor()['y']>before['y'];step(12)
    key('Right','aim');step(1);assert actor()['yaw']==90
    health=actor('monster')['health'];key('j','attack');step(1)
    assert actor('monster')['health']==health-4;step(5)
    ammo=actor()['ammo'];key('f','shoot');step(2);assert actor()['ammo']==ammo-1
    key('k','ability');step(1)
    assert sum(a['source']=='skill' for a in call('Observe')['data']['actors'])==2
    key('u','release');assert actor()['lease']==''
    before=actor();press('w')
    wait(lambda s:any(e['type']=='native_rejected' and 'NO_CONTROL' in e['details']['reason'] for e in s['data']['events']))
    assert actor()==before
    result={'pass':True,'transport':transport,'actions':['move','jump','aim','attack','shoot','ability','release'],
      'frozen_move_waited':True,'released_input_rejected':True}
finally:
    with gzip.open(root/f'native-input-{time.time_ns()}.json.gz','wt') as f:json.dump(records,f)
    c.close()
(root/f'native-input-result-{time.time_ns()}.json').write_text(json.dumps(result,indent=2));print(json.dumps(result))
