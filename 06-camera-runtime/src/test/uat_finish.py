import json,re,subprocess
from uat_recording import MEDIA,ENCODER

edit=MEDIA/'edit';manifest=json.loads((edit/'manifest.json').read_text())
metadata=[';FFMETADATA1','title=Minecraft RL bugfix UAT 2026-10-05']
for row in manifest['chapters']:
    metadata.extend(['[CHAPTER]','TIMEBASE=1/1000',f"START={row['start']*1000}",
        f"END={(row['start']+row['duration'])*1000}",f"title={row['clip']}"])
(edit/'chapters.txt').write_text('\n'.join(metadata)+'\n')
output=MEDIA/'UAT-20261005.mp4'
with (edit/'join.log').open('w') as log:
    subprocess.run([str(ENCODER),'-y','-f','concat','-safe','0','-i',str(edit/'concat.txt'),
        '-i',str(edit/'chapters.txt'),'-map','0:v:0','-map_metadata','1','-map_chapters','1',
        '-c','copy','-movflags','+faststart',str(output)],stdout=log,stderr=log,check=True)
decoded=subprocess.run([str(ENCODER),'-v','error','-i',str(output),'-map','0:v:0',
    '-progress','pipe:1','-f','null','-'],capture_output=True,text=True,check=True)
(edit/'decode.log').write_text(decoded.stdout+decoded.stderr)
assert not decoded.stderr,decoded.stderr
duration=int(re.findall(r'out_time_us=(\d+)',decoded.stdout)[-1])/1e6
frames=int(re.findall(r'frame=(\d+)',decoded.stdout)[-1])
assert 0<duration<=300 and abs(duration-manifest['duration'])<.15
assert frames==manifest['duration']*15,(frames,manifest['duration'])
result=dict(status='PASS',file=str(output),seconds=duration,frames=frames,
    bytes=output.stat().st_size,decode_errors=0,width=1920,height=1080,fps=15,
    native_source_frames=sum(r.get('source_frames',0) for r in manifest['chapters']))
(MEDIA/'video-validation.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result),flush=True)
for row in manifest['chapters']:
    subprocess.run([str(ENCODER),'-y','-v','error','-ss',str(row['start']+row['duration']/2),
        '-i',str(output),'-frames:v','1',str(edit/f"review-{row['clip']}.png")],check=True)
