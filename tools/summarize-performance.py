"""Extract measurements from completed fresh experiments without rerunning them."""
import gzip,json,sys
from pathlib import Path
from closure_common import ROOT

fresh=(ROOT/sys.argv[1]).resolve();base=fresh/'evidence'
def read(p):return json.load(gzip.open(p,'rt')) if p.suffix=='.gz' else json.loads(p.read_text())
def latest(pattern):return max(base.glob(pattern),key=lambda p:p.stat().st_mtime)
mechanisms=read(latest('trajectories/mechanism-result-*.json'));play=mechanisms[0]['wall_seconds']
for row in mechanisms:
    data=read(fresh/row['file']);row['metrics']=data['metrics'];row['speedup_over_play']=play/row['wall_seconds']
image=read(base/'training/images-fresh/image-training.json.gz')
timing=read(base/'training/image-timing/result.json.gz');assert timing['pass']
command=read(latest('commands/*-fresh-native-image-policy.json'))
captures=image['captures'];capture_seconds=sum(f['wall_seconds'] for f in captures)
result={'structured_ticks':mechanisms,'image':{
 'samples':len(captures),'capture_wall_seconds':capture_seconds,
 'capture_frames_per_second':len(captures)/capture_seconds,
 'native_capture_ns':[f['craftground_capture_ns'] for f in captures],
 'command_seconds':command['seconds'],'command_game_ticks_per_second':len(captures)/command['seconds'],
 'command_timing_scope':'includes Python/import startup, four Step/capture calls, policy update and reload',
 'inference_and_update_seconds':image['inference_and_update_seconds'],
 'model_wait_tick_delta':image['model_wait_tick_delta'],'policy_gpu_bytes':image['policy_gpu_bytes']},
 'image_stage_timings':{k:v for k,v in timing.items() if k!='captures'},
 'image_capture_stages':[f['timings'] for f in timing['captures']],
 'camera':read(latest('render/cameras/experiment-*.json.gz'))['metrics'],
 'videos':read(latest('render/videos/*/result.json.gz'))['metrics']}
out=ROOT/'evidence/closure/performance.json';out.write_text(json.dumps(result,indent=2));print(str(out))
