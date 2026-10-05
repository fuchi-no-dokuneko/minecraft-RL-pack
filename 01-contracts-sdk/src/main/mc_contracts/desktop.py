"""Resolve the current user's desktop X connection, including on-demand XWayland."""
import ctypes as C
import os
from pathlib import Path
import psutil


def x11_environment():
    for p in psutil.process_iter(['name','cmdline','uids']):
        args=p.info['cmdline'] or []
        if p.info['name']=='Xwayland' and p.info['uids'].real==os.getuid() and '-auth' in args:
            return dict(DISPLAY=args[1],XAUTHORITY=args[args.index('-auth')+1])
    runtime=Path(os.environ.get('XDG_RUNTIME_DIR',f'/run/user/{os.getuid()}'))
    authorities=sorted(runtime.glob('.mutter-Xwaylandauth.*'))
    x=C.CDLL('libX11.so.6');x.XOpenDisplay.restype=C.c_void_p
    x.XOpenDisplay.argtypes=[C.c_char_p];x.XCloseDisplay.argtypes=[C.c_void_p]
    previous=os.environ.get('XAUTHORITY')
    try:
        for auth in authorities:
            if auth.stat().st_uid!=os.getuid():continue
            os.environ['XAUTHORITY']=str(auth)
            for socket in sorted(Path('/tmp/.X11-unix').glob('X[0-9]*')):
                if socket.stat().st_uid!=os.getuid():continue
                display=':'+socket.name[1:];connection=x.XOpenDisplay(display.encode())
                if connection:
                    x.XCloseDisplay(connection)
                    return dict(DISPLAY=display,XAUTHORITY=str(auth))
    finally:
        if previous is None:os.environ.pop('XAUTHORITY',None)
        else:os.environ['XAUTHORITY']=previous
    raise RuntimeError('Owned desktop X connection unavailable')
