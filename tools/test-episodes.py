import gzip,hashlib,json,sys,time
from pathlib import Path
from lab.parallel_env import MinecraftEnv

instance=sys.argv[1];root=Path('evidence/episodes');root.mkdir(exist_ok=True)
name=f'{instance}-{time.time_ns()}';records=[];hashes=[]
env=MinecraftEnv(instance,max_cycles=4,reset_mode='cold')
def clean(actors):
    return [{k:v for k,v in a.items() if k not in ('uuid','lease')} for a in actors]
try:
    for episode in range(10):
        begin=time.perf_counter();obs,info=env.reset(seed=712367)
        states=[clean(env.snapshot['data']['actors'])];steps=[]
        for _ in range(4):
            result=env.step({'human':1,'advanced':0})
            states.append(clean(env.snapshot['data']['actors']))
            steps.append({'terminated':result[2],'truncated':result[3],'info':result[4]})
        assert not any(steps[-1]['terminated'].values())
        assert all(steps[-1]['truncated'].values())
        digest=hashlib.sha256(json.dumps(states,sort_keys=True).encode()).hexdigest();hashes.append(digest)
        record={'episode':episode,'seconds':time.perf_counter()-begin,'sha256':digest,
          'states':states,'steps':steps,'snapshot':env.snapshot}
        records.append(record)
        with gzip.open(root/f'{name}.json.gz','wt') as f:json.dump(records,f)
        print(json.dumps({k:v for k,v in record.items() if k not in ('states','steps','snapshot')}),flush=True)
finally:env.close()
result={'instance':instance,'episodes':len(records),'reset_mode':'cold','replay_equal':len(set(hashes))==1,
 'evidence':str(root/f'{name}.json.gz'),'seconds':[r['seconds'] for r in records]}
(root/f'{name}-result.json').write_text(json.dumps(result,indent=2))
assert result['replay_equal'],result
