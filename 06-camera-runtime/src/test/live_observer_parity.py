import json,os,subprocess
from pathlib import Path
from mc_contracts.process import owned
from observer_trial import ObserverTrial
from system_compare import difference

root=Path.cwd();app=root/'06-camera-runtime';state=app/'data/train/process.json'
assert owned(state) is None,'TRAIN_CONTEXT_ALREADY_RUNNING'
result=Path('fan-out/observer-parity-result.json');result.unlink(missing_ok=True)
Path('fan-out/observer-difference.json').unlink(missing_ok=True)
t=ObserverTrial('b','observer-parity-trace');runs=[];frames=[];started=False
try:
    assert t.world['composition']=='full','START_B_WITH_FULL_COMPOSITION'
    base,_=t.run('off',False);runs.append(base)
    address='127.0.0.1:'+str(json.loads(Path('02-minecraft-runtime/data/b/instance.json').read_text())['port'])
    command=[str(app/'start.sh'),'--context','train']
    env=dict(os.environ,MC_SERVER_ADDRESS=address)
    launch=subprocess.run(command,env=env,capture_output=True,text=True,check=True)
    started=True
    Path('fan-out/observer-launch.json').write_text(json.dumps(dict(command=command,
        server_address=address,stdout=launch.stdout,returncode=launch.returncode),indent=2))
    on,frames=t.run('on',True);runs.append(on)
    subprocess.run(command+['--stop'],check=True);started=False
    after,_=t.run('off-again',False);runs.append(after)
    for i,actual in enumerate(runs[1:],1):
        path=difference(base,actual)
        if path:
            Path('fan-out/observer-difference.json').write_text(json.dumps(dict(run=i,path=path,expected=base,actual=actual)))
            raise AssertionError(('OBSERVER_PARITY_DIFFERENCE',i,path))
    kinds={e['event_type'] for e in base['events']}
    assert {'PHASE_CHANGED','POTION_REFILL','REVIVED','POTION_THROW','POTION_HIT'}<=kinds,kinds
    ledger=base['rows'][-1]['spawn']['ledger']['NATURAL:observer:zombie_r']
    assert ledger['attempts']==30 and ledger['successes']>0,ledger
    assert len(base['rows'])==61 and base['rows'][-1]['tick']==600
    result.write_text(json.dumps(dict(status='PASS',runs=3,
        ticks=600,snapshots_per_run=61,events_per_run=len(base['events']),spawn=ledger,frames=frames),indent=2))
    print('NATIVE_OBSERVER_OFF_ON_OFF_TRAJECTORY_PASS',ledger,flush=True)
except Exception as error:
    result.write_text(json.dumps(dict(status='FAIL',completed_runs=len(runs),error=str(error),heartbeat_error=t.heartbeat.error),indent=2))
    raise
finally:
    if started:subprocess.run([str(app/'start.sh'),'--context','train','--stop'],check=True)
    t.close()
