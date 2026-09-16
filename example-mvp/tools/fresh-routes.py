"""Execute locked checkout route experiments; preserve every command result."""
import concurrent.futures as futures
import json,subprocess,time
from pathlib import Path

ROOT=Path.cwd();results=[]
def run(label,args):
    started=time.time()
    p=subprocess.run(['./run-python','tools/record.py','fresh-'+label,*args],cwd=ROOT)
    result={'label':label,'command':args,'exit_code':p.returncode,'seconds':time.time()-started}
    results.append(result);return p.returncode
def python(label,*args):return run(label,['./run-python',*args])
try:
    for name in ['a','b']:
        assert python('start-'+name,'tools/restart-instance.py',name)==0
    assert python('core','-m','pytest','-q','server/src/test')==0
    assert run('gametest',['./mod/run-gametest.sh'])==0
    assert python('redstone','tools/test-reference-redstone.py')==0
    assert python('mechanisms','tools/test-mechanisms.py')==0
    assert python('world-reset','tools/test-scene-loader.py')==0
    assert python('persistence','tools/test-persistence.py')==0
    assert python('consumed-child','tools/test-consumed-restart.py')==0
    assert python('chunk-reload','tools/test-chunk-persistence.py')==0
    assert python('isolation','tools/test-isolation.py')==0
    with futures.ThreadPoolExecutor(2) as pool:
        codes=list(pool.map(lambda name:python('episodes-'+name,'tools/test-episodes.py',name),['a','b']))
    assert not any(codes)
    assert python('structured-policy','-m','lab.training','evidence/training/structured-fresh')==0
    assert python('browser','tools/run-browser-uat.py')==0
    assert python('native-suite','tools/native-suite.py')==0
finally:
    run('stop-all',['./run-python','tools/stop-all.py'])
    out=ROOT/'evidence/closure';out.mkdir(exist_ok=True)
    result={'pass':bool(results) and all(r['exit_code']==0 for r in results),'steps':results}
    (out/'fresh-routes.json').write_text(json.dumps(result,indent=2));print(json.dumps(result))
