import json
import time
import psutil
from mc_contracts.process import owned
from .render_resources import RenderResources


class ResourceMonitor:
    def __init__(self,manager):
        self.manager=manager
        self.processes={}
        self.cpu=psutil.cpu_times()
        self.renderers=RenderResources(manager.root)

    def read(self,worlds):
        memory=psutil.virtual_memory();swap=psutil.swap_memory()
        entries=[];active=set()
        for path in (self.manager.root/'02-minecraft-runtime/data').glob('*/instance.json'):
            try:info=json.loads(path.read_text());process=owned(path)
            except (OSError,ValueError,KeyError):continue
            world=next((w for w in worlds if w['world_uuid']==info['world_uuid']),None)
            if world is None:continue
            value=dict(instance_name=path.parent.name,running=bool(process),
                **{k:world[k] for k in ('world_uuid','incarnation','episode_id','tick')})
            value['chunk_loading']=world.get('chunk_loading',{})
            if process:
                try:
                    key=(process.pid,process.create_time());active.add(key)
                    previous=self.processes.get(key)
                    if previous is None:self.processes[key]=process;process.cpu_percent()
                    else:process=previous
                    value.update(pid=process.pid,rss_bytes=process.memory_info().rss,
                        cpu_percent=process.cpu_percent() if previous else None)
                except psutil.NoSuchProcess:value['running']=False
            entries.append(value)
        self.processes={k:p for k,p in self.processes.items() if k in active}
        now=psutil.cpu_times();changes={k:max(0,v-getattr(self.cpu,k)) for k,v in now._asdict().items()}
        self.cpu=now
        total=sum(v for k,v in changes.items() if k not in {'guest','guest_nice'})
        idle=changes.get('idle',0)+changes.get('iowait',0)
        cpu=100*(total-idle)/total if total else None
        return dict(sampled_at_unix_ms=int(time.time()*1000),cpu_percent=cpu,
            ram_total_bytes=memory.total,ram_used_bytes=memory.total-memory.available,
            swap_used_bytes=swap.used,swap_written_bytes=swap.sout,worlds=entries,gpu=self.renderers.read())
