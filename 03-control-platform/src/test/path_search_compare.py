import json
from pathlib import Path
from system_compare import difference

folder=Path('fan-out/system-replay')
rows=[[json.loads(line) for line in (folder/f'path-search-{i}.jsonl').read_text().splitlines()] for i in range(3)]
result={'search_counts':[len(r) for r in rows],'comparisons':[]}
for cycle in (1,2):
    report={'cycle':cycle,'equal':True}
    for index,(a,b) in enumerate(zip(rows[0],rows[cycle])):
        path=difference(a,b)
        if not path:continue
        report.update(equal=False,search_index=index,tick=a['tick'],actor_uuid=a['actor_uuid'],path=path,
            expected_header={k:v for k,v in a.items() if k not in ('expansions','result')},
            actual_header={k:v for k,v in b.items() if k not in ('expansions','result')},
            expected_expansions=len(a['expansions']),actual_expansions=len(b['expansions']))
        for node_index,(x,y) in enumerate(zip(a['expansions'],b['expansions'])):
            diff=difference(x,y)
            if diff:
                report['first_expansion']=dict(index=node_index,path=diff,expected=x,actual=y)
                break
        break
    if len(rows[0])!=len(rows[cycle]):report.update(equal=False,count_mismatch=True)
    result['comparisons'].append(report)
(folder/'path-search-diagnosis.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
