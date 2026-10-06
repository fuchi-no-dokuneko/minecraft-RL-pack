import argparse,csv,json
from functools import lru_cache
from pathlib import Path

p=argparse.ArgumentParser();p.add_argument('review');a=p.parse_args();folder=Path(a.review)
summary=json.loads((folder/'summary.json').read_text());assert summary['criteria']==141
fields=['criterion','owner','status','input','expected','actual','reproduction','evidence',
    'version_receipts','identity_examples','video_context','video_scope','missing_condition','next_experiment']
contexts=[json.loads(p.read_text()) for p in (folder.parent/'traceability').glob('U*.json')]
@lru_cache(maxsize=None)
def has_versions(path):
    if not path.is_file():return False
    value=json.loads(path.read_text())
    return isinstance(value,dict) and bool(value.get('versions'))

rows=[]
for number in range(1,48):
    for index in range(1,4):
        row=json.loads((folder/f'{number:02}.{index}.json').read_text())
        receipts={str(folder.parent/'closure/versions.lock.json')}
        for name in row['evidence']:
            for parent in Path(name).parents:
                candidate=parent/'result.json'
                if has_versions(candidate):receipts.add(str(candidate))
        row['version_receipts']=';'.join(sorted(receipts))
        row['identity_examples']=json.dumps(row.get('identity_examples',[])[:3],ensure_ascii=False)
        clips={(c['start_seconds'],c['end_seconds'],c['title']) for context in contexts
            if row['requirement'] in context['requirements'] for c in context['video_context']}
        row['video_context']=';'.join(f'{start}-{end}s {title}' for start,end,title in sorted(clips))
        row['video_scope']='Overview context only; not proof of every assertion.' if clips else 'No direct short-film chapter; see complete test evidence.'
        row['evidence']=';'.join(row['evidence']);rows.append({k:row.get(k,'') for k in fields})
with (folder/'criteria.csv').open('w',encoding='utf-8-sig',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields);writer.writeheader();writer.writerows(rows)
print('EXPORTED',len(rows),'REVIEW_ROWS')
