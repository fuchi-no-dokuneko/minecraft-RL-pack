"""Validate archived final proofs and authored report/source limits."""
import gzip,json,re,subprocess
from pathlib import Path
from PIL import Image
from closure_common import ROOT,digest

index=json.load(gzip.open(ROOT/'evidence/closure/final-evidence-index.json.gz','rt'))
count=0
for row in index['files']:
    p=ROOT/row['archive'];assert p.is_file() and p.stat().st_size==row['bytes']>0
    assert digest(p)==row['sha256'],p
    if p.suffix=='.gz':
        with gzip.open(p,'rb') as f:raw=f.read()
        if p.name.endswith('.json.gz'):json.loads(raw)
    elif p.suffix=='.json':json.loads(p.read_text())
    elif p.suffix=='.png':
        with Image.open(p) as im:assert im.width>0 and im.height>0;im.verify()
    count+=1
exempt={'uv.lock','versions.lock.json','mod/gradle.lockfile','mod/gradlew','mod/gradle/verification-metadata.xml'}
names=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard','-z'],cwd=ROOT).decode().split('\0')
authored=0
for name in set(names)-{''}:
    p=ROOT/name
    if not p.is_file() or name.startswith(('evidence/','assets/')) or name in exempt:continue
    try:text=p.read_text()
    except UnicodeError:continue
    assert p.stat().st_size<=3072,(name,p.stat().st_size)
    if p.suffix=='.md':assert len(text.splitlines())<=200,name
    authored+=1
broken=[]
for p in [ROOT/'REPORT.md',ROOT/'README.md',ROOT/'RUNBOOK.md',*list((ROOT/'reports').glob('*.md'))]:
    for link in re.findall(r'\]\(([^)]+)\)',p.read_text()):
        if link.startswith(('http:','https:','#')):continue
        if not (p.parent/link).exists():broken.append({'file':str(p),'link':link})
assert not broken,broken
routes=json.loads((ROOT/'evidence/closure/routes.json').read_text())
assert routes['route_count']==20 and routes['criteria_count']==80
assert routes['total_criteria_count']==84 and len(routes['project_criteria'])==4
assert digest(ROOT/routes['review_source'])==routes['review_sha256']
result={'pass':True,'archived_evidence_files':count,'authored_files_checked':authored,
 'original_acceptance_criteria':84,'validation_scope':'Artifact integrity and review consistency; behavioral judgments are in the explicit requirement review.',
 'broken_report_links':broken,'route_counts':routes['status_counts'],
 'known_interrupted_files_excluded':'evidence/recovery/audit-1788807977368098253.json.gz',
 'generated_lock_and_installed_wrapper_size_exemptions':sorted(exempt)}
(ROOT/'evidence/closure/audit.json').write_text(json.dumps(result,indent=2));print(json.dumps(result))
