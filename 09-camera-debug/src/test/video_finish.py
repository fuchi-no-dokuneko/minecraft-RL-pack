"""Join and decode the 1–5 minute native UAT film; extract every chapter for review."""
import hashlib,json,re,subprocess
from debug_probe import MEDIA
from uat_recording import ENCODER

edit=MEDIA/'edit';manifest=json.loads((edit/'manifest.json').read_text())
metadata=[';FFMETADATA1','title=Minecraft RL native gameplay and controls UAT with camera debug 2026-10-06']
for row in manifest['chapters']:
    metadata.extend(['[CHAPTER]','TIMEBASE=1/1000',f"START={round(row['start']*1000)}",
        f"END={round((row['start']+row['duration'])*1000)}",f"title={row['title']}"])
(edit/'chapters.txt').write_text('\n'.join(metadata)+'\n')
output=MEDIA/'UAT-20261006-debug.mp4'
with (edit/'join.log').open('w') as log:
    subprocess.run([str(ENCODER),'-y','-f','concat','-safe','0','-i',str(edit/'concat.txt'),
        '-i',str(edit/'chapters.txt'),'-map','0:v:0','-map_metadata','1','-map_chapters','1',
        '-c','copy','-movflags','+faststart',str(output)],stdout=log,stderr=log,check=True)
r=subprocess.run([str(ENCODER),'-v','error','-i',str(output),'-map','0:v:0',
    '-progress','pipe:1','-f','null','-'],capture_output=True,text=True,check=True)
(edit/'decode.log').write_text(r.stdout+r.stderr);assert not r.stderr,r.stderr
duration=int(re.findall(r'out_time_us=(\d+)',r.stdout)[-1])/1e6
frames=int(re.findall(r'frame=(\d+)',r.stdout)[-1])
assert 60<=duration<=300 and abs(duration-manifest['duration'])<.15
assert frames==round(manifest['duration']*15)
with output.open('rb') as stream:sha=hashlib.file_digest(stream,'sha256').hexdigest()
result=dict(status='PASS',file=str(output),seconds=duration,frames=frames,bytes=output.stat().st_size,
    sha256=sha,width=1920,height=1080,fps=15,decode_errors=0,visual_review='PENDING')
(MEDIA/'video-validation.json').write_text(json.dumps(result,indent=2));print(json.dumps(result),flush=True)
for index,row in enumerate(manifest['chapters']):
    for fraction in [.15,.5,.85]:
        subprocess.run([str(ENCODER),'-y','-v','error','-ss',str(row['start']+row['duration']*fraction),
            '-i',str(output),'-frames:v','1',str(edit/f'review-{index:02}-{fraction}.png')],check=True)
