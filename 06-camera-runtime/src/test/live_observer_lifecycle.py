import json,os,subprocess
from pathlib import Path
from mc_contracts.process import owned
from observer_trial import ObserverTrial
from observer_life_cases import life_cases
from system_compare import difference
from observer_acceptance import validate

root=Path.cwd();app=root/'06-camera-runtime';rows=[];out={}
env=dict(os.environ,MC_SERVER_ADDRESS='127.0.0.1:25566')


def context(name,start):
    args=[str(app/'start.sh'),'--context',name]+([] if start else ['--stop'])
    result=subprocess.run(args,env=env,capture_output=True,text=True,timeout=30)
    assert result.returncode==0,(result.stdout,result.stderr)


def run(label,render):
    t=ObserverTrial('b','observer-lifecycle-'+label);t.contexts=('uat','train')
    try:
        value,frames=t.run('lifecycle-'+label,render)
        count=len(t.native_observers);assert count==(2 if render else 0),count
    finally:t.close()
    result=dict(facts=value,life=life_cases(render))
    rows.append(dict(label=label,observer_count=count,frames=frames,result=result))
    validate(rows[-1])
    Path('fan-out/observer-lifecycle-'+label+'.json').write_text(json.dumps(rows[-1],indent=2))
    print('OBSERVER_LIFECYCLE_RUN',label,count,flush=True)
    return result


try:
    for name in ('uat','train'):assert owned(app/f'data/{name}/process.json') is None,name
    before=run('off',False)
    for name in ('uat','train'):context(name,True)
    during=run('on',True)
    for name in ('uat','train'):context(name,False)
    after=run('off-again',False)
    for name,value in [('on',during),('off-again',after)]:
        path=difference(before,value)
        if path:
            Path('fan-out/observer-lifecycle-difference.json').write_text(json.dumps(dict(run=name,path=path,expected=before,actual=value),indent=2))
            raise AssertionError((name,path))
    out.update(status='PASS',observer_counts=[r['observer_count'] for r in rows],runs=3,
        scene_ticks=600,scope='Actors spawning day/night sleep corpse removal and native Nether return')
    print('NATIVE_OBSERVER_ZERO_TWO_ZERO_LIFECYCLE_PARITY_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error),completed_runs=len(rows));raise
finally:
    context('train',False);context('uat',True)
    Path('fan-out/observer-lifecycle-result.json').write_text(json.dumps(out,indent=2))
