"""Instrument real NumPy calls in the observer without changing their results."""
import time
from lab import observer

def timed_capture(client,**kwargs):
    original=observer.np;measurements={}
    class TimedOps:
        def __getattr__(self,name):return getattr(original,name)
        def memmap(self,*args,**kw):
            start=time.perf_counter();value=original.memmap(*args,**kw)
            measurements['map_seconds']=time.perf_counter()-start;return value
        def array(self,*args,**kw):
            start=time.perf_counter();value=original.array(*args,**kw)
            measurements['copy_seconds']=time.perf_counter()-start;return value
    observer.np=TimedOps();start=time.perf_counter()
    try:rgb,meta=observer.capture(client,**kwargs)
    finally:observer.np=original
    measurements['adapter_total_seconds']=time.perf_counter()-start
    measurements['transfer_seconds']=measurements['map_seconds']+measurements['copy_seconds']
    measurements['native_capture_seconds']=meta['craftground_capture_ns']/1e9
    meta['timings']=measurements;return rgb,meta
