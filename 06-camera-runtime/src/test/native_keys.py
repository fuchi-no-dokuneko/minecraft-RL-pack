import ctypes as C
import os
import time
import psutil


class Keys:
    def __init__(self):
        for p in psutil.process_iter(['name','cmdline','uids']):
            a=p.info['cmdline'] or []
            if p.info['name']=='Xwayland' and p.info['uids'].real==os.getuid() and '-auth' in a:
                os.environ.update(DISPLAY=a[1],XAUTHORITY=a[a.index('-auth')+1]);break
        self.x=C.CDLL('libX11.so.6');self.t=C.CDLL('libXtst.so.6')
        self.x.XOpenDisplay.restype=C.c_void_p
        self.d=self.x.XOpenDisplay(None)
        assert self.d,'XWayland display unavailable'
        for name in ['XDefaultRootWindow','XFlush','XCloseDisplay']:
            getattr(self.x,name).argtypes=[C.c_void_p]
        self.x.XDefaultRootWindow.restype=C.c_ulong
        self.x.XStringToKeysym.argtypes=[C.c_char_p];self.x.XStringToKeysym.restype=C.c_ulong
        self.x.XKeysymToKeycode.argtypes=[C.c_void_p,C.c_ulong]
        self.x.XQueryTree.argtypes=[C.c_void_p,C.c_ulong,C.c_void_p,C.c_void_p,C.c_void_p,C.c_void_p]
        self.x.XFetchName.argtypes=[C.c_void_p,C.c_ulong,C.c_void_p]
        self.x.XSetInputFocus.argtypes=[C.c_void_p,C.c_ulong,C.c_int,C.c_ulong]
        self.x.XRaiseWindow.argtypes=[C.c_void_p,C.c_ulong]
        for name in ['XTestFakeKeyEvent','XTestFakeButtonEvent']:
            getattr(self.t,name).argtypes=[C.c_void_p,C.c_uint,C.c_int,C.c_ulong]
        self.t.XTestFakeMotionEvent.argtypes=[C.c_void_p,C.c_int,C.c_int,C.c_int,C.c_ulong]
        self.t.XTestFakeRelativeMotionEvent.argtypes=[C.c_void_p,C.c_int,C.c_int,C.c_ulong]
    def focus(self):
        root=self.x.XDefaultRootWindow(self.d);parent=C.c_ulong();r=C.c_ulong();n=C.c_uint();children=C.POINTER(C.c_ulong)()
        self.x.XQueryTree(self.d,root,C.byref(r),C.byref(parent),C.byref(children),C.byref(n))
        for window in list(children[:n.value]):
            title=C.c_char_p();self.x.XFetchName(self.d,window,C.byref(title))
            if title.value and b'Minecraft' in title.value:
                from native_focus import activate
                activate(self.x,self.d,root,window);return window
        raise RuntimeError('Minecraft window not found')
    def key(self,name,down):
        code=self.x.XKeysymToKeycode(self.d,self.x.XStringToKeysym(name.encode()))
        self.t.XTestFakeKeyEvent(self.d,code,down,0);self.x.XFlush(self.d)
    def tap(self,name):
        self.key(name,True);time.sleep(.08);self.key(name,False)
    def move(self,x,y):
        self.t.XTestFakeMotionEvent(self.d,-1,x,y,0);self.x.XFlush(self.d)
    def button(self,button,down):
        self.t.XTestFakeButtonEvent(self.d,button,down,0);self.x.XFlush(self.d)
    def close(self):self.x.XCloseDisplay(self.d)
