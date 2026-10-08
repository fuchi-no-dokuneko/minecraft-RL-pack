"""Two isolated native clients; process ownership is saved for scoped cleanup."""
import json,os,subprocess,sys,time
from pathlib import Path
import psutil
from mc_contracts.desktop import x11_environment
from mc_contracts.process import owned,stop

ROOT=Path(__file__).resolve().parents[3]
AREA=Path('/mnt/agnet/AI-agent-media/process-cache/minecraft/review-fixes-20261008/render')

def folder(name):
    path=AREA/name;path.mkdir(parents=True,exist_ok=True)
    (path/'options.txt').write_text('onboardAccessibility:false\nlang:en_us\nnarrator:0\ntutorialStep:none\n'
        'pauseOnLostFocus:false\nmaxFps:30\nguiScale:1\nresourcePacks:[]\n'
        'fullscreen:false\nenableVsync:false\ngamma:1.0\nrenderDistance:8\n')
    return path

def launch(name,command,env):
    path=folder(name)
    with (path/'launch.log').open('ab') as log:
        p=subprocess.Popen(command,cwd=path,env=env,stdout=log,stderr=log,start_new_session=True)
    state=dict(pid=p.pid,created=psutil.Process(p.pid).create_time(),command=command)
    (path/'process.json').write_text(json.dumps(state));return psutil.Process(p.pid)

def start():
    for name in ('fixa','fixb'):
        if owned(AREA/name/'process.json'):raise RuntimeError('Renderer already running: '+name)
    env=dict(os.environ);env.update(x11_environment());env.pop('WAYLAND_DISPLAY',None)
    path=folder('fixa')
    command=[str(ROOT/'06-camera-runtime/build.sh'),'--offline','--no-daemon','-I',
        str(Path(__file__).with_name('review-render.gradle')),'runClient','-PcameraId=fixa',
        '-PserverAddress=127.0.0.1:25585',f'-PreviewRenderDir={path}']
    parent=launch('fixa',command,env);deadline=time.monotonic()+150
    while True:
        candidates=[p for p in parent.children(recursive=True) if '-Dcamera.id=fixa' in p.cmdline()]
        if candidates:break
        if time.monotonic()>deadline:raise RuntimeError('Renderer launch timeout')
        time.sleep(.5)
    command=candidates[0].cmdline();second=folder('fixb')
    command=[v.replace('-Dcamera.id=fixa','-Dcamera.id=fixb').replace(str(path),str(second))
        .replace('Render_fixa','Render_fixb') for v in command]
    launch('fixb',command,env);print('ISOLATED_RENDERERS_STARTED',flush=True)

if __name__=='__main__':
    if sys.argv[1]=='start':start()
    elif sys.argv[1]=='stop':
        for name in ('fixb','fixa'):stop(owned(AREA/name/'process.json'),grace_seconds=15)
