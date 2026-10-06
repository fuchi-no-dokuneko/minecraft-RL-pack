"""Execute UAT assertion scripts serially; retain fresh evidence per attempt."""
import argparse,json,os,subprocess,time
from datetime import datetime
from pathlib import Path
from acceptance_artifacts import collect
from uat_versions import versions
import uat_capture

root=Path(__file__).resolve().parents[3];os.chdir(root)
p=argparse.ArgumentParser();p.add_argument('manifest');p.add_argument('--output',required=True)
p.add_argument('--start',type=int,default=0);p.add_argument('--end',type=int);args=p.parse_args()
manifest=json.loads(Path(args.manifest).read_text())
apps={v.name[:2]:v for v in root.glob('[0-9][0-9]-*') if v.is_dir()}
env=dict(os.environ,PYTHONPATH=os.pathsep.join(str(v/'src/test') for v in apps.values()))
out=Path(args.output)/Path(args.manifest).stem/datetime.now().strftime('%Y%m%d-%H%M%S')
out.mkdir(parents=True,exist_ok=False);summary=[]
for index,row in enumerate(manifest['commands']):
    if index<args.start:continue
    if args.end is not None and index>=args.end:break
    uat,module,script,*options=row;folder=out/f'{index:03d}-{Path(script).stem}'
    folder.mkdir();app=apps[module]
    python=apps[{'07':'03','09':'06'}.get(module,module)]/'.local-tool-app/venv/bin/python'
    cmd=[str(python),str(app/'src/test'/script),*options]
    result=dict(uat=uat,argv=cmd,status='RUNNING',scope='Assertions in named script',versions=versions())
    result['test_options']={k:env[k] for k in ('UAT_ALLOW_RESOURCE_SAMPLING','UAT_TRAINING_JOB',
        'MC_UAT_MODEL','MC_UAT_PAUSE') if k in env}
    started=time.time_ns();print('START',index,uat,script,flush=True)
    recording=None
    try:
        recording=uat_capture.start(manifest,script,folder)
        with (folder/'console.log').open('w') as log:
            run=subprocess.run(cmd,env=env,stdout=log,stderr=subprocess.STDOUT,
                               timeout=manifest.get('timeout',1800))
        result.update(exit_code=run.returncode,status='PASS' if run.returncode==0 else 'FAIL')
    except Exception as error:result.update(status='FAIL',error=repr(error))
    finally:
        try:result['recording']=uat_capture.stop(recording)
        except Exception as error:result.update(status='FAIL',recording_error=repr(error))
    result['seconds']=(time.time_ns()-started)/1e9
    result['artifacts']=collect(manifest.get('artifacts',['*.json','*.jsonl']),folder,started)
    (folder/'result.json').write_text(json.dumps(result,indent=2))
    summary.append(dict(index=index,uat=uat,script=script,status=result['status'],result=str(folder/'result.json')))
    (out/'summary.json').write_text(json.dumps(summary,indent=2))
    print(result['status'],index,script,round(result['seconds'],2),flush=True)
    if result['status']!='PASS':raise SystemExit(1)
