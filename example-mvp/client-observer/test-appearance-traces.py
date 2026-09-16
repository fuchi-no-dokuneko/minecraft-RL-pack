import gzip,json,sys,time
from pathlib import Path
from lab.rpc import Client
from lab.observer import capture
from lab.trajectory import trial,normalize
from lab.mechanism_script import ENTRIES

root=Path('evidence/trajectories');label=sys.argv[1] if len(sys.argv)>1 else 'observer-on'
reports=[];baseline_path=root/'appearance-baseline.json.gz'
if label=='observer-off':
    with gzip.open(baseline_path,'rt') as f:baseline=json.load(f)
    packs=['baseline']
else:baseline=None;packs=['baseline','training']
for pack in packs:
    if label!='observer-off':
        c=Client();assert c.call('InitScenario',data={'seed':712367})['ok']
        _,frame=capture(c,pack=pack,output=root/f'appearance-{pack}');c.close();assert frame['ready'],frame
    for mode in ['PLAY','SPRINT']:
        result=trial('a',mode,ENTRIES,ticks=96,mechanisms=True)
        normalized=normalize(result,actors=True)
        if baseline is None:
            baseline=normalized
            with gzip.open(baseline_path,'wt') as f:json.dump(baseline,f)
        path=root/f'{label}-{pack}-{mode}-{time.time_ns()}.json.gz'
        with gzip.open(path,'wt') as f:json.dump(result,f)
        report={'condition':label,'pack':pack,'mode':mode,'equal':baseline==normalized,'file':str(path),
          'wall_seconds':result['wall_seconds'],'metrics':result['metrics']}
        if not report['equal']:
            with gzip.open(path.with_name('diff-'+path.name),'wt') as f:json.dump({'expected':baseline,'actual':normalized},f)
        reports.append(report);print(json.dumps(report),flush=True)
(root/f'{label}-appearance-result-{time.time_ns()}.json').write_text(json.dumps(reports,indent=2))
assert all(r['equal'] for r in reports),reports
