"""Optional native framebuffer evidence, never a replacement for assertions."""
import json,sys,time
from pathlib import Path


def start(manifest,script,folder):
    if script not in manifest.get('record',[]):return None
    root=Path.cwd()
    for module in ['06-camera-runtime','09-camera-debug']:
        sys.path.insert(0,str(root/module/'src/test'))
    import debug_recording
    from debug_probe import config
    config()
    name='uat-'+Path(script).stem+'-'+str(time.time_ns())
    debug_recording.start(name)
    (folder/'recording-source.json').write_text(json.dumps(dict(clip=name,
        path=str(debug_recording.MEDIA/'recordings'/name)),indent=2))
    return name


def stop(name):
    if name is None:return None
    import debug_recording
    return debug_recording.stop(name)
