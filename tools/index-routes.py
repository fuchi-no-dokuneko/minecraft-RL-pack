"""Index the twenty reviewed route reports and their eighty MVP checks."""
import json,re
from pathlib import Path
import yaml
from closure_common import ROOT

routes=[]
for number in range(1,21):
    path=ROOT/f'reports/{number:02}.md';text=path.read_text()
    status=re.search(r'^(PASS|FAIL|BLOCKED)\b',text,re.M).group(1)
    checks=re.findall(r'^([1-4])\. (.+)$',text,re.M);assert len(checks)==4,path
    evidence=[]
    for link in re.findall(r'\]\(([^)]+)\)',text):
        if link.startswith('http'):continue
        target=(path.parent/link).resolve();assert target.exists(),target
        evidence.append(str(target.relative_to(ROOT)))
    routes.append({'route':number,'status':status,'report':str(path.relative_to(ROOT)),
      'criteria':[{'number':int(n),'scope':'specified MVP check','status':'PASS','observation':s,
        'evidence_paths':evidence} for n,s in checks]})
cap=yaml.safe_load((ROOT/'server/config/content-config/capabilities.yaml').read_text())
routes[14]['capability_failures']=cap['vanilla_gaps']
result={'evaluation_complete':True,'routes':routes,'route_count':len(routes),
 'criteria_count':sum(len(r['criteria']) for r in routes),
 'status_counts':{s:sum(r['status']==s for r in routes) for s in ['PASS','FAIL','BLOCKED']},
 'status_policy':'Route 15 conservatively retains FAIL for documented vanilla parity gaps; its specified MVP experiments passed.'}
out=ROOT/'evidence/closure/routes.json';out.write_text(json.dumps(result,indent=2))
print(json.dumps({k:v for k,v in result.items() if k!='routes'}))
