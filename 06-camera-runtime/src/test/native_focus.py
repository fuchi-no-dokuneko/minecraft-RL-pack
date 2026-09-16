import ctypes as C
import time


class Message(C.Structure):
    _fields_=[('type',C.c_int),('serial',C.c_ulong),('send_event',C.c_int),
        ('display',C.c_void_p),('window',C.c_ulong),('message_type',C.c_ulong),
        ('format',C.c_int),('data',C.c_long*5)]


class Event(C.Union):
    _fields_=[('message',Message),('padding',C.c_long*24)]


def activate(x,d,root,window):
    x.XInternAtom.argtypes=[C.c_void_p,C.c_char_p,C.c_int]
    x.XInternAtom.restype=C.c_ulong
    x.XSendEvent.argtypes=[C.c_void_p,C.c_ulong,C.c_int,C.c_long,C.c_void_p]
    event=Event();m=event.message
    m.type=33;m.send_event=1;m.display=d;m.window=window;m.format=32
    m.message_type=x.XInternAtom(d,b'_NET_ACTIVE_WINDOW',0)
    m.data[0]=2;m.data[1]=0
    x.XSendEvent(d,root,False,(1<<19)|(1<<20),C.byref(event));x.XFlush(d)
    time.sleep(.3)
