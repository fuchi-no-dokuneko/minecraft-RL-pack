"""Join reviewed requirements, executed commands and optional film context."""
import argparse,csv,json,re
from pathlib import Path
from uat_extensions import read

p=argparse.ArgumentParser();p.add_argument('evidence');p.add_argument('film');a=p.parse_args()
root=Path(a.evidence);film=json.loads(Path(a.film).read_text())['chapters']
index=json.loads((root/'executed-index.json').read_text())['results']
mapping=json.loads((root/'video-context.json').read_text())
reviews={f'{n:02}':json.loads((root/'reviews'/f'{n:02}.json').read_text()) for n in range(1,48)}
out=root/'traceability';out.mkdir(exist_ok=True);rows=[]
for code,title,refs in re.findall(r'^(U\d{2})｜([^〔\n]+)〔([^〕]+)〕',
        Path('fan-out/uat20261006.txt').read_text(),re.M):
    ids=[]
    for token in re.findall(r'\d{2}(?:–\d{2})?',refs):
        ends=list(map(int,token.split('–')))
        ids.extend(f'{n:02}' for n in range(ends[0],ends[-1]+1))
    statuses={c['status'] for k in ids for c in reviews[k]['criteria']}
    commands=[r for r in index if code in r['uat'].split()]
    evidence=sorted({e for k in ids for e in reviews[k].get('evidence',[])})
    extensions=read(root,code)
    chapters=[]
    for number in mapping.get(code,[]):
        c=film[number-1]
        chapters.append(dict(chapter=number,start_seconds=c['start'],end_seconds=c['start']+c['duration'],
            title=c['title'],source=c['source']))
    row=dict(uat=code,title=title,requirements=ids,requirement_statuses=sorted(statuses),
        commands=commands,review_evidence=evidence,extensions=extensions,video_context=chapters,
        video_scope='Edited overview only; assertions and complete recordings are separate.' if chapters else
            'No direct chapter in the short film; use linked test evidence and original recordings.')
    (out/(code+'.json')).write_text(json.dumps(row,ensure_ascii=False,indent=2))
    rows.append(dict(uat=code,title=title,requirements=','.join(ids),
        requirement_statuses=','.join(sorted(statuses)),executed_commands=len(commands),
        extension_statuses=','.join(e['extension']+':'+e['status'] for e in extensions),
        latest_failed_commands=sum(c['status']!='PASS' for c in commands),
        video_seconds=';'.join(f"{c['start_seconds']}-{c['end_seconds']}" for c in chapters),
        video_scope=row['video_scope'],detail=str(out/(code+'.json'))))
assert len(rows)==34
with (out/'uat.csv').open('w',encoding='utf-8-sig',newline='') as stream:
    writer=csv.DictWriter(stream,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
print('UAT_GROUPS',len(rows),'REQUIREMENT_REVIEWS',len(reviews))
