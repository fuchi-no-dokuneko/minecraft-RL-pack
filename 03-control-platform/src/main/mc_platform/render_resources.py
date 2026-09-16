import time
import psutil
from mc_contracts.process import owned
from mc_contracts.drm import gpu_usage


class RenderResources:
    def __init__(self,root):
        self.root=root;self.previous={};self.at=time.monotonic()

    def read(self):
        pids=set()
        for path in (self.root/'06-camera-runtime/data').glob('*/process.json'):
            try:
                process=owned(path)
                if process:pids.update(p.pid for p in [process,*process.children(recursive=True)])
            except (OSError,ValueError,psutil.NoSuchProcess):continue
        current=gpu_usage(pids);now=time.monotonic();elapsed=now-self.at;engines={}
        for key,gpu in current.items():
            old=self.previous.get(key,{}).get('engine_ns',{})
            for engine,count in gpu['engine_ns'].items():
                if engine in old and count>=old[engine] and elapsed>0:
                    engines[key+':'+engine]=100*(count-old[engine])/(elapsed*1e9)
        self.previous=current;self.at=now
        return dict(status='MEASURED' if current else 'UNAVAILABLE',clients=current,
            resident_bytes=sum(g['resident_bytes'] for g in current.values()) if current else None,
            engine_percent=engines,scope='local RenderWorker processes')
