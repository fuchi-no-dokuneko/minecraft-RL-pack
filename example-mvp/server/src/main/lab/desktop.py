"""Resolve only this account's Xwayland socket and authority file."""
import os
from pathlib import Path
import psutil

def x11_environment():
    uid=os.getuid();env=os.environ.copy()
    for p in psutil.process_iter(['name','cmdline','uids']):
        args=p.info['cmdline'] or []
        if p.info['uids'].real==uid and p.info['name']=='Xwayland' and '-auth' in args:
            env.update(DISPLAY=args[1],XAUTHORITY=args[args.index('-auth')+1]);break
    else:
        sockets=sorted((p for p in Path('/tmp/.X11-unix').glob('X*') if p.stat().st_uid==uid),key=lambda p:int(p.name[1:]))
        auth=list(Path(f'/run/user/{uid}').glob('.mutter-Xwaylandauth.*'))
        if not sockets or len(auth)!=1:raise RuntimeError('OWN_XWAYLAND_UNAVAILABLE')
        env.update(DISPLAY=':'+sockets[0].name[1:],XAUTHORITY=str(auth[0]))
    env['XDG_SESSION_TYPE']='x11';env.pop('WAYLAND_DISPLAY',None)
    return env
