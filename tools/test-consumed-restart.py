"""Continue the saved pregnancy; reject consumed/limited revival after restart."""
import gzip,json,time
from pathlib import Path
from lab.rpc import Client
from lab.manager import start
from lab.process_state import stop
import grpc

c=Client();records=[]
def call(method,**args):
    r=c.call(method,**args);records.append({'method':method,'args':args,'reply':r});return r
state=call('Observe');assert call('Step',expected_tick=state['tick'],ticks=40)['ok']
state=call('Observe');a=next(a for a in state['data']['actors'] if a['actor_id']=='advanced')
def revive():
    return call('SubmitAction',expected_tick=call('Observe')['tick'],episode_id=state['data']['episode_id'],
      action={'actor_id':'advanced','lease':a['lease'],'sequence':a['sequence']+1,'kind':'ability',
        'ability':'resurrect','target_id':'monster'})
assert revive()['code']=='RECORD_CONSUMED'
assert call('Fixture',data={'op':'damage','actor_id':'monster','amount':100})['ok']
assert revive()['code']=='REVIVAL_LIMIT:1'
children=[a for a in call('Observe')['data']['actors'] if a['source']=='birth']
assert len(children)==1 and children[0]['mature'] and len(children[0]['parents'])==2
assert call('Save')['ok'];c.close();records.append({'stop':stop('a'),'start':start('a',refresh_mod=False)})
c=Client();grpc.channel_ready_future(c.channel).result(timeout=120)
after=[a for a in call('Observe')['data']['actors'] if a['source']=='birth'];assert after==children
region=call('GetRegionSnapshot',data={'min':[-8,-61,-8],'max':[23,-54,23],'page_size':8192})
assert region['data']['state']['deaths']['monster']['revivals']==1
result={'pass':True,'consumed_rejected':True,'limit_rejected':True,'mature_child_persistent':True,'records':records}
with gzip.open(Path('evidence/persistence')/f'consumed-child-{time.time_ns()}.json.gz','wt') as f:json.dump(result,f)
print(json.dumps({k:v for k,v in result.items() if k!='records'}));c.close()
