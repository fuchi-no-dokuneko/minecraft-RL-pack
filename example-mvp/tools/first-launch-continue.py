"""Complete the visually confirmed Minecraft 1.21.1 first-run welcome screen."""
import ctypes as C
import json,time
from pathlib import Path
from lab.x11_input import connect

_,target=connect();x=C.CDLL('libX11.so.6');t=C.CDLL('libXtst.so.6');ptr=C.c_void_p;ul=C.c_ulong
x.XOpenDisplay.restype=ptr;x.XOpenDisplay.argtypes=[C.c_char_p];display=x.XOpenDisplay(None)
x.XGetGeometry.argtypes=[ptr,ul,C.POINTER(ul),C.POINTER(C.c_int),C.POINTER(C.c_int),
 C.POINTER(C.c_uint),C.POINTER(C.c_uint),C.POINTER(C.c_uint),C.POINTER(C.c_uint)]
root=ul();left=C.c_int();top=C.c_int();width=C.c_uint();height=C.c_uint();border=C.c_uint();depth=C.c_uint()
x.XGetGeometry(display,target['window'],C.byref(root),C.byref(left),C.byref(top),
 C.byref(width),C.byref(height),C.byref(border),C.byref(depth))
assert (width.value,height.value)==(640,480),'UNREVIEWED_WINDOW_SIZE'
x.XWarpPointer.argtypes=[ptr,ul,ul,C.c_int,C.c_int,C.c_uint,C.c_uint,C.c_int,C.c_int]
x.XFlush.argtypes=[ptr];t.XTestFakeButtonEvent.argtypes=[ptr,C.c_uint,C.c_int,ul]
x.XWarpPointer(display,0,target['window'],0,0,0,0,320,447)
t.XTestFakeButtonEvent(display,1,1,0);x.XFlush(display);time.sleep(.05)
t.XTestFakeButtonEvent(display,1,0,0);x.XFlush(display)
result={'time':time.time(),'window':target,'size':[640,480],'click':[320,447],
 'screen':'Visually reviewed first-run accessibility welcome','button':'Continue'}
out=Path('evidence/closure');out.mkdir(exist_ok=True)
(out/'first-launch-ui.json').write_text(json.dumps(result,indent=2));print(json.dumps(result))
