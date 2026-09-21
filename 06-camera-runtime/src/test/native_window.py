import ctypes as C
import json
from pathlib import Path
import psutil


def owned_window(x,d,root):
    app=Path(__file__).resolve().parents[2]
    record=json.loads((app/'data/uat/process.json').read_text())
    owner=psutil.Process(record['pid'])
    if abs(owner.create_time()-record['created'])>.01:raise RuntimeError('UAT_PROCESS_CHANGED')
    pids={owner.pid}|{p.pid for p in owner.children(recursive=True)}
    x.XInternAtom.argtypes=[C.c_void_p,C.c_char_p,C.c_int];x.XInternAtom.restype=C.c_ulong
    x.XGetWindowProperty.argtypes=[C.c_void_p,C.c_ulong,C.c_ulong,C.c_long,C.c_long,C.c_int,
        C.c_ulong,C.c_void_p,C.c_void_p,C.c_void_p,C.c_void_p,C.c_void_p]
    x.XFree.argtypes=[C.c_void_p]
    atom=x.XInternAtom(d,b'_NET_WM_PID',0)
    def children_of(window):
        parent=C.c_ulong();r=C.c_ulong();n=C.c_uint();children=C.POINTER(C.c_ulong)()
        x.XQueryTree(d,window,C.byref(r),C.byref(parent),C.byref(children),C.byref(n))
        values=list(children[:n.value]);x.XFree(children);return values
    windows=[(w,0) for w in children_of(root)]
    for window,depth in windows:
        actual=C.c_ulong();fmt=C.c_int();count=C.c_ulong();left=C.c_ulong();data=C.c_void_p()
        x.XGetWindowProperty(d,window,atom,0,1,False,0,C.byref(actual),C.byref(fmt),
            C.byref(count),C.byref(left),C.byref(data))
        pid=C.cast(data,C.POINTER(C.c_ulong))[0] if data.value and fmt.value==32 and count.value else None
        if data.value:x.XFree(data)
        if pid not in pids:
            if depth<3:windows.extend((w,depth+1) for w in children_of(window))
            continue
        title=C.c_char_p();x.XFetchName(d,window,C.byref(title));name=title.value or b''
        if title:x.XFree(title)
        if b'Minecraft' in name:return window
    raise RuntimeError('PROJECT_UAT_WINDOW_NOT_FOUND')
