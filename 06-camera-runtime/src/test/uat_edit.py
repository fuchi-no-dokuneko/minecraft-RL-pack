"""Edit native clips with readable captions and chapter metadata."""
import json,subprocess
from uat_recording import MEDIA,ENCODER
from uat_subtitles import write
from uat_script import scenes
from uat_cards import cards
from uat_timing import align

out=MEDIA/'edit';out.mkdir(exist_ok=True)
manifest=[];elapsed=0

def encode(name,duration,captions,card=False):
    global elapsed
    ass=out/f'{name}.ass'
    detail=dict(clip=name,start=elapsed,duration=duration,kind='test_summary' if card else 'native_game')
    if card:
        args=['-f','lavfi','-i',f'color=c=0x101823:s=1920x1080:r=15:d={duration}'];filters=[]
    else:
        folder=MEDIA/'recordings'/name
        meta=json.loads((folder/'recording.json').read_text())
        frames=[json.loads(r) for r in (folder/'frames.jsonl').read_text().splitlines()]
        assert meta['exit_code']==0 and not meta['error'] and meta['dropped']==0
        assert len(frames)==meta['frames'] and meta['width']==1920 and meta['height']==1080
        for i,r in enumerate(frames):
            assert r['frame_index']==i and r['code']=='OK' and r['episode_id']==frames[0]['episode_id']
            assert r['world_uuid']==frames[0]['world_uuid'] and r['camera_id']=='uat'
            if i:assert r['captured_ns']>frames[i-1]['captured_ns'] and r['tick']>=frames[i-1]['tick']
        source=meta['frames']/meta['fps'];scale=duration/source
        captions=align(name,captions,frames,duration)
        detail.update(source_seconds=source,time_scale=scale,source_frames=len(frames),
            episode_id=frames[0]['episode_id'],world_uuid=frames[0]['world_uuid'],
            tick_start=frames[0]['tick'],tick_end=frames[-1]['tick'])
        args=['-i',str(folder/'raw.mp4')]
        filters=[f'setpts={scale}*PTS','fps=15','tpad=stop_mode=clone:stop_duration=1']
        if name=='natural2':filters.append('eq=gamma=1.5');detail['display_gamma']=1.5
    write(ass,captions,card)
    filters.append(f'ass={ass}:fontsdir=/usr/share/fonts/opentype/noto')
    with (out/f'{name}.log').open('w') as log:
        subprocess.run([str(ENCODER),'-y',*args,'-vf',','.join(filters),'-t',str(duration),'-an',
            '-c:v','libx264','-threads','4','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',
            str(out/f'{name}.mp4')],stdout=log,stderr=log,check=True)
    manifest.append(detail);elapsed+=duration;print(name,'ENCODED',flush=True)

for name,duration,rows in scenes():encode(name,duration,rows)
for name,duration,body in cards():encode(name,duration,[(0,duration,body)],True)
assert elapsed<=300
(out/'manifest.json').write_text(json.dumps(dict(duration=elapsed,chapters=manifest),indent=2))
(out/'concat.txt').write_text(''.join(f"file '{out/r['clip']}.mp4'\n" for r in manifest))
