"""Edit explicitly chosen native UAT segments; captions never assert unseen tests."""
import argparse,json,subprocess
from debug_probe import MEDIA
from uat_recording import ENCODER
from uat_subtitles import write
from video_source import source

p=argparse.ArgumentParser();p.add_argument('selection');a=p.parse_args()
rows=json.loads(open(a.selection).read());out=MEDIA/'edit';out.mkdir(exist_ok=True)
prior=json.loads((out/'manifest.json').read_text())['chapters'] if (out/'manifest.json').exists() else []
manifest=[];elapsed=0
for index,row in enumerate(rows):
    detail=source(row);duration=row['duration'];assert duration>0
    detail.update(clip=row['clip'],title=row['title'],start=elapsed,duration=duration)
    scale=duration/detail['source_seconds'];detail['time_scale']=scale
    detail['wall_time_scale']=duration/max(detail['capture_wall_seconds'],.001)
    ass=out/f'{index:02}.ass'
    previous_ass=ass.read_text() if ass.exists() else ''
    text=row['title']+(' | TIME-COMPRESSED' if detail['wall_time_scale']<.95 else '')
    captions=[(0,duration,text),*row.get('captions',[])]
    write(ass,captions)
    # Reserve the right third for the native debug panel; captions stay left.
    value=ass.read_text()
    value=value.replace(',7,40,40,80,1',',7,32,710,90,1')
    ass.write_text(value)
    filters=[f"trim=start_frame={detail['start_frame']}:end_frame={detail['end_frame']}",
        f'setpts={scale}*(PTS-STARTPTS)','fps=15','tpad=stop_mode=clone:stop_duration=1',
        f'ass={ass}:fontsdir=/usr/share/fonts/opentype/noto']
    target=out/f'{index:02}.mp4';detail['encoded']=str(target)
    keys=['source','start_frame','end_frame','time_scale','duration','title']
    if index<len(prior) and target.exists() and previous_ass==value and all(prior[index].get(k)==detail[k] for k in keys):
        manifest.append(detail);elapsed+=duration;print('REUSED',index,flush=True);continue
    cmd=[str(ENCODER),'-y','-i',detail['source'],'-vf',','.join(filters),'-t',str(duration),
        '-an','-c:v','libx264','-threads','4','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',str(target)]
    with (out/f'{index:02}.log').open('w') as log:
        subprocess.run(cmd,stdout=log,stderr=log,check=True)
    manifest.append(detail);elapsed+=duration;print('ENCODED',index,row['clip'],flush=True)
assert 60<=elapsed<=300
(out/'manifest.json').write_text(json.dumps(dict(duration=elapsed,chapters=manifest),indent=2))
(out/'concat.txt').write_text(''.join(f"file '{r['encoded']}'\n" for r in manifest))
