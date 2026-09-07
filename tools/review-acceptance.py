"""Attach original conditions and proofs to explicit reviewer decisions."""
import gzip,json,re,time
from closure_common import ROOT,OUT,digest

def read(name):return json.load(gzip.open(OUT/name,'rt'))
spec=read('original-acceptance.json.gz');decisions=read('review-decisions.json.gz')
def paths(alias):
    if alias.startswith('test_'):
        pats=[f'evidence/final/integration/*-{alias}*.json.gz',
          'evidence/final/commands/*-fresh-core.json','evidence/final/commands/*-fresh-core.log.gz']
        tests=[p for p in (ROOT/'server/src/test').glob('*.py') if f'def {alias}(' in p.read_text()]
        assert len(tests)==1,alias;pats.append(str(tests[0].relative_to(ROOT)))
    else:pats=decisions['aliases'][alias]
    result=[]
    for pattern in pats:
        matched=sorted(ROOT.glob(pattern));assert matched,pattern
        for p in matched:
            assert p.is_file() and p.stat().st_size,p
            result.append(str(p.relative_to(ROOT)))
    return result

reviews=[]
for line in decisions['decisions']:
    id,status,*proofs=line.split();route,n=id.split('.');n=int(n)
    assert status in ['PASS','FAIL','BLOCKED']
    if route=='project':note=decisions['project_observations'][str(n)]
    else:note=re.search(rf'^{n}\. (.+)$',(ROOT/f'reports/{route}.md').read_text(),re.M).group(1)
    row={'id':id,'status':status,'original_requirement':spec['requirements'][id],
      'review_observation':note,'evidence_paths':sorted({p for key in proofs for p in paths(key)})}
    if route=='15':row['functional_scope']='MVP executed; full vanilla parity FAIL. See reports/15.md and capabilities.yaml.'
    reviews.append(row)
assert len(reviews)==84 and {r['id'] for r in reviews}==set(spec['requirements'])
proofs={p for r in reviews for p in r['evidence_paths']}
immutable={p:digest(ROOT/p) for p in sorted(proofs) if p.startswith(
 ('evidence/final/','server/src/','tools/','client-observer/test','client-browser/uat'))}
result={'reviewed_at_unix':time.time(),'reviewer':'Codex root completion audit',
 'method':'Original conditions, live assertions, execution records and observed artifacts reviewed; explicit decisions are separate from file validation.',
 'status_meaning':'Acceptance evaluation obligation met; functional conclusions remain separate.',
 'original_spec':'evidence/closure/original-acceptance.json.gz',
 'decision_source':'evidence/closure/review-decisions.json.gz',
 'application_commit':json.loads((ROOT/'versions.lock.json').read_text())['source_commit'],
 'criteria':reviews,'execution_and_assertion_sha256':immutable,'known_limits':decisions['known_limits']}
with gzip.open(OUT/'requirement-review.json.gz','wt') as f:json.dump(result,f,ensure_ascii=False)
print(json.dumps({'reviewed_criteria':len(reviews),'immutable_proofs':len(immutable)}))
