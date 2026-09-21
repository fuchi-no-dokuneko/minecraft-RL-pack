"""Validate human-reviewed evidence records; never infer PASS from file presence."""
import argparse,json
from collections import Counter
from datetime import datetime,timezone
from pathlib import Path
from review_identity import identity_examples

p=argparse.ArgumentParser();p.add_argument('--reviews',required=True);p.add_argument('--output',required=True);a=p.parse_args()
root=Path.cwd();out=Path(a.output);out.mkdir(parents=True,exist_ok=True);records=[]
(out/'summary.json').unlink(missing_ok=True)
for number in range(1,48):
    source=Path(a.reviews)/f'{number:02}.json';review=json.loads(source.read_text())
    assert review['requirement']==f'{number:02}' and len(review['criteria'])==3,source
    for index,criterion in enumerate(review['criteria'],1):
        row=dict(requirement=review['requirement'],criterion=f'{number:02}.{index}',
            owner=review['owner'],review_method='manual evidence review',reproduction=review['reproduction'])
        row.update(criterion)
        row['evidence']=review.get('evidence',[])+criterion.get('evidence',[])
        for field in ('input','expected','actual','status'):assert row.get(field),(source,field)
        assert row['status'] in {'PASS','FAIL','BLOCKED'},row
        assert row['evidence'],row
        row['evidence_files']=[]
        row['identity_examples']=[]
        for name in row['evidence']:
            path=root/name;assert path.is_file(),(source,name)
            row['evidence_files'].append(dict(path=name,bytes=path.stat().st_size))
            row['identity_examples'].extend(identity_examples(name))
        row['identity_scope']='Previews only; complete identities and event cursors remain in linked evidence.'
        if row['status']!='PASS':assert row.get('missing_condition') and row.get('next_experiment'),row
        records.append(row)
        (out/(row['criterion']+'.json')).write_text(json.dumps(row,ensure_ascii=False,indent=2))
counts=Counter(r['status'] for r in records);requirements={}
for number in range(1,48):
    statuses={r['status'] for r in records if r['requirement']==f'{number:02}'}
    requirements[f'{number:02}']='FAIL' if 'FAIL' in statuses else 'BLOCKED' if 'BLOCKED' in statuses else 'PASS'
summary=dict(reviewed_at=datetime.now(timezone.utc).isoformat(),criteria=len(records),
    criterion_counts=dict(counts),requirements=requirements,
    requirement_counts=dict(Counter(requirements.values())),assessment_complete=True,
    functionality_complete=counts['PASS']==141,
    scope='Local 1-2 game JVMs; original LAN/128GB/20-30-world cases remain explicitly unverified')
(out/'summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary))
