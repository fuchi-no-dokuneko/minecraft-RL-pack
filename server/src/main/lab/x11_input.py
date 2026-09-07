"""Send bounded keyboard events only to this project's native Minecraft window."""
import ctypes as C
import os,time,psutil

def connect():
    for p in psutil.process_iter(['name','cmdline']):
        args=p.info['cmdline'] or []
        if p.info['name']=='Xwayland' and '-auth' in args:
            os.environ['DISPLAY']=args[1];os.environ['XAUTHORITY']=args[args.index('-auth')+1];break
    x=C.CDLL('libX11.so.6');t=C.CDLL('libXtst.so.6');ptr=C.c_void_p;ul=C.c_ulong
    x.XOpenDisplay.restype=ptr;x.XOpenDisplay.argtypes=[C.c_char_p]
    display=x.XOpenDisplay(None)
    if not display:raise RuntimeError('X_DISPLAY_UNAVAILABLE')
    x.XDefaultRootWindow.argtypes=[ptr];x.XDefaultRootWindow.restype=ul
    x.XInternAtom.argtypes=[ptr,C.c_char_p,C.c_int];x.XInternAtom.restype=ul
    x.XGetWindowProperty.argtypes=[ptr,ul,ul,C.c_long,C.c_long,C.c_int,ul,
      C.POINTER(ul),C.POINTER(C.c_int),C.POINTER(ul),C.POINTER(ul),C.POINTER(ptr)]
    x.XFree.argtypes=[ptr]
    def property(window,name):
        kind=ul();fmt=C.c_int();count=ul();left=ul();data=ptr()
        x.XGetWindowProperty(display,window,x.XInternAtom(display,name,1),0,4096,0,0,
          C.byref(kind),C.byref(fmt),C.byref(count),C.byref(left),C.byref(data))
        result=list((ul*count.value).from_address(data.value)) if data.value else []
        if data.value:x.XFree(data)
        return result
    for window in property(x.XDefaultRootWindow(display),b'_NET_CLIENT_LIST'):
        pid=property(window,b'_NET_WM_PID')
        if not pid:continue
        try:args=psutil.Process(pid[0]).cmdline()
        except psutil.Error:continue
        if 'net.fabricmc.devlaunchinjector.Main' in args and any('/AI-agent/OPENAI/minecraft/' in a for a in args):break
    else:raise RuntimeError('PROJECT_MINECRAFT_WINDOW_MISSING')
    x.XSetInputFocus.argtypes=[ptr,ul,C.c_int,ul];x.XRaiseWindow.argtypes=[ptr,ul]
    x.XRaiseWindow(display,window);x.XSetInputFocus(display,window,2,0)
    x.XStringToKeysym.argtypes=[C.c_char_p];x.XStringToKeysym.restype=ul
    x.XKeysymToKeycode.argtypes=[ptr,ul];x.XKeysymToKeycode.restype=C.c_uint
    x.XFlush.argtypes=[ptr];t.XTestFakeKeyEvent.argtypes=[ptr,C.c_uint,C.c_int,ul]
    def press(name):
        code=x.XKeysymToKeycode(display,x.XStringToKeysym(name.encode()))
        if not code:raise ValueError('UNKNOWN_KEYSYM')
        t.XTestFakeKeyEvent(display,code,1,0);x.XFlush(display);time.sleep(.05)
        t.XTestFakeKeyEvent(display,code,0,0);x.XFlush(display)
    return press,{'pid':pid[0],'window':window,'transport':'XTest'}
