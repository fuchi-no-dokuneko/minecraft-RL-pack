import gzip,json,shutil,subprocess,time
from pathlib import Path
import imageio_ffmpeg
from lab.rpc import Client
from lab.observer import capture
from lab.render_metrics import sample,difference

c=Client();root=Path('evidence/render/videos')/str(time.time_ns());root.mkdir(parents=True)
records=[];commands=[];start=sample()
cameras=json.loads(Path('client-observer/cameras.json').read_text())
def command(args):
    result=subprocess.run(args,capture_output=True,text=True)
    commands.append({'command':args,'exit_code':result.returncode,'stderr':result.stderr})
    assert result.returncode==0,result.stderr
try:
    scene=c.call('InitScenario',data={'seed':712367});assert scene['ok']
    lease=c.call('AcquireControl',actor_id='human',controller='RL')['data']['lease'];sequence=0
    for camera in ['fixed','top','follow']:
        directory=root/camera;directory.mkdir()
        for index in range(8):
            state=c.call('Observe');sequence+=1
            result=c.call('SubmitAction',expected_tick=state['tick'],episode_id=state['data']['episode_id'],
              action={'actor_id':'human','lease':lease,'sequence':sequence,'kind':'move','dx':1})
            assert result['ok'],result
            result=c.call('Step',expected_tick=state['tick'],ticks=cameras[camera]['sample_ticks']);assert result['ok'],result
            rgb,meta=capture(c,camera=camera,output=directory)
            assert meta['ready'] and meta['tick_after_capture']==meta['server_tick'],meta
            assert [meta['width'],meta['height']]==[640,480]
            meta['frame_index']=index;records.append(meta)
            shutil.copy2(directory/f"raw-{meta['frame_id']}.png",directory/f'{index:03d}.png')
        video=directory/'camera.mp4';ffmpeg=imageio_ffmpeg.get_ffmpeg_exe()
        command([ffmpeg,'-y','-v','error','-framerate','4','-i',str(directory/'%03d.png'),
          '-c:v','libx264','-pix_fmt','yuv420p',str(video)])
        command([ffmpeg,'-v','error','-i',str(video),'-f','null','-'])
    result={'frames':records,'commands':commands,'metrics':difference(start,sample()),'pass':True}
finally:
    with gzip.open(root/'frames.json.gz','wt') as f:json.dump(records,f)
    with gzip.open(root/'commands.json.gz','wt') as f:json.dump(commands,f)
    c.close()
with gzip.open(root/'result.json.gz','wt') as f:json.dump(result,f)
print(json.dumps({'pass':True,'frames':len(records),'videos':3,'evidence':str(root),'metrics':result['metrics']}))
