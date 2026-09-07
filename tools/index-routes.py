"""Validate and index explicit acceptance reviews; never infer PASS from prose."""
import gzip,hashlib,json,re
import yaml
from closure_common import ROOT,OUT,digest

def read(name):return json.load(gzip.open(OUT/name,'rt'))
review=read('requirement-review.json.gz');spec=read('original-acceptance.json.gz')
raw=gzip.open(ROOT/spec['source_archive'],'rb').read()
assert hashlib.sha256(raw).hexdigest()==spec['source_sha256']
criteria={r['id']:r for r in review['criteria']}
assert len(criteria)==len(review['criteria'])==84
assert set(criteria)==set(spec['requirements'])
for id,row in criteria.items():
    assert row['status'] in ['PASS','FAIL','BLOCKED']
    assert row['original_requirement']==spec['requirements'][id]
    assert row['review_observation'] and row['evidence_paths']
    for name in row['evidence_paths']:assert (ROOT/name).is_file(),name
for name,expected in review['execution_and_assertion_sha256'].items():
    assert digest(ROOT/name)==expected,name
routes=[]
for number in range(1,21):
    path=ROOT/f'reports/{number:02}.md';text=path.read_text()
    status=re.search(r'^(PASS|FAIL|BLOCKED)\b',text,re.M).group(1)
    checks=[criteria[f'{number:02}.{n}'] for n in range(1,5)]
    for n,row in enumerate(checks,1):
        note=re.search(rf'^{n}\. (.+)$',text,re.M).group(1)
        assert note==row['review_observation'],(number,n,'REVIEW_STALE')
    routes.append({'route':number,'status':status,'report':str(path.relative_to(ROOT)),
      'criteria':checks})
cap=yaml.safe_load((ROOT/'server/config/content-config/capabilities.yaml').read_text())
routes[14]['capability_failures']=cap['vanilla_gaps']
result={'evaluation_complete':True,'routes':routes,'route_count':len(routes),
 'criteria_count':80,'project_criteria':[criteria[f'project.{n}'] for n in range(1,5)],
 'total_criteria_count':84,'review_source':'evidence/closure/requirement-review.json.gz',
 'review_sha256':digest(OUT/'requirement-review.json.gz'),
 'status_counts':{s:sum(r['status']==s for r in routes) for s in ['PASS','FAIL','BLOCKED']},
 'status_policy':review['status_meaning']+' Route 15 retains full vanilla capability FAIL.',
 'known_limits':review['known_limits']}
(OUT/'routes.json').write_text(json.dumps(result,indent=2,ensure_ascii=False))
print(json.dumps({k:result[k] for k in ['evaluation_complete','route_count','total_criteria_count','status_counts']}))
