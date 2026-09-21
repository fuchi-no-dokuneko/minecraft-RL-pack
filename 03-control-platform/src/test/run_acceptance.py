import argparse,json,os,subprocess,time
from datetime import datetime
from pathlib import Path

root=Path(__file__).resolve().parents[3];os.chdir(root)
p=argparse.ArgumentParser();p.add_argument('--output',required=True);p.add_argument('cases',nargs='*');args=p.parse_args()
out=Path(args.output);out.mkdir(parents=True,exist_ok=True)
apps={v.name[:2]:v for v in root.glob('[0-9][0-9]-*') if v.is_dir()}
env=dict(os.environ,PYTHONPATH=os.pathsep.join(str(v/'src/test') for v in apps.values()))
definitions=[]
for path in sorted((Path(__file__).parent/'acceptance').glob('*.json')):
    definitions.extend(json.loads(path.read_text()))
selected=sorted((c for c in definitions if not args.cases or c['id'] in args.cases),key=lambda c:c['id'])
assert selected and set(args.cases)<={c['id'] for c in selected}
for case in selected:
    folder=out/(case['id']+'-'+datetime.now().strftime('%H%M%S'));folder.mkdir()
    result=dict(id=case['id'],description=case['description'],commands=[],status='RUNNING',scope=case.get('scope','Table G case'))
    start=time.time_ns()
    try:
        for index,command in enumerate(case['commands']):
            app=apps[command[0]];cmd=[str(app/'.local-tool-app/venv/bin/python'),str(app/'src/test'/command[1]),*command[2:]]
            with (folder/f'command-{index}.log').open('w') as log:
                run=subprocess.run(cmd,env=env,stdout=log,stderr=subprocess.STDOUT,timeout=900)
            result['commands'].append(dict(argv=cmd,exit_code=run.returncode,log=f'command-{index}.log'))
            print(case['id'],command[1],run.returncode,flush=True)
            if run.returncode:raise RuntimeError('Case command failed')
        result['status']='PASS'
    except Exception as error:result.update(status='FAIL',error=repr(error))
    finally:
        from acceptance_artifacts import collect
        result['artifacts']=collect(case.get('artifacts',[]),folder,start)
        result['seconds']=(time.time_ns()-start)/1e9
        (folder/'result.json').write_text(json.dumps(result,indent=2))
    if result['status']!='PASS':raise SystemExit(1)
