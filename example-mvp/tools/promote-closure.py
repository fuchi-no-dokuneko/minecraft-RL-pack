"""Create a local-only final milestone from selected validated evidence."""
import json,shutil,time
from datetime import datetime
from pathlib import Path
from closure_common import ROOT,digest

stamp=datetime.now().strftime('%Y%m%d-%H%M%S')
target=Path('/mnt/agnet/AI-agent-media/milestone/minecraft')/stamp;target.mkdir(parents=True)
names=['REPORT.md','RUNBOOK.md','report-scope.md','versions.lock.json',
 'evidence/closure/audit.json','evidence/closure/fresh-result.json','evidence/closure/fresh-build-artifacts.json',
 'evidence/closure/performance.json','evidence/closure/routes.json',
 'evidence/closure/requirement-review.json.gz','evidence/closure/original-acceptance.json.gz',
 'evidence/final/training/image-timing/result.json.gz',
 'evidence/final/mcp/final-monster/report.md','evidence/final/render/object-rois.json',
 'evidence/final/render/cameras/follow-baseline/raw-1788813770289158854.png',
 'evidence/final/render/cameras/follow-training/raw-1788813773608407835.png',
 'evidence/final/browser/monster-1788813478940/monster.png']
names += [f'evidence/final/render/videos/1788813777216853792/{camera}/camera.mp4' for camera in ['fixed','top','follow']]
records=[]
for name in names:
    source=ROOT/name;assert source.stat().st_size>0
    dest=target/name.replace('/','__');shutil.copy2(source,dest)
    assert digest(source)==digest(dest)
    records.append({'source':name,'milestone_file':dest.name,'bytes':dest.stat().st_size,'sha256':digest(dest)})
start=int(Path('/mnt/agnet/AI-agent-media/process-cache/minecraft/.task-start').read_text())
receipt={'directory':str(target),'files':records,'elapsed_seconds':time.time()-start,
 'external_upload':False,'scope':'Selected final reports, locks, measurements, inspected images and decoded videos'}
(ROOT/f'evidence/milestones/{stamp}.json').write_text(json.dumps(receipt,indent=2))
print(json.dumps({'milestone':str(target),'files':len(records),'bytes':sum(r['bytes'] for r in records),
 'elapsed_hours':receipt['elapsed_seconds']/3600,'external_upload':False}))
