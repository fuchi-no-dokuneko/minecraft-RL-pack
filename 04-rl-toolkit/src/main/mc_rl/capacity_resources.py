from pathlib import Path
import psutil
from mc_contracts.drm import gpu_usage
from mc_contracts.process import owned


class Resources:
    def __init__(self,root,names,contexts=()):
        current=psutil.Process()
        self.processes={current.pid:current}
        self.roles={current.pid:'sampler'}
        files=[root/f'02-minecraft-runtime/data/{name}/instance.json' for name in names]
        files += [root/'03-control-platform/data/process.json',root/'06-camera-runtime/data/uat/process.json']
        files += [root/f'06-camera-runtime/data/{name}/process.json' for name in contexts]
        for path in files:
            try:
                p=owned(path)
                if p is None:continue
                role=('world:' if '02-minecraft-runtime' in path.parts else 'renderer:' if '06-camera-runtime' in path.parts else 'platform:')+path.parent.name
                for process in [p,*p.children(recursive=True)]:
                    if process.status()!='zombie':
                        self.processes[process.pid]=process;self.roles.setdefault(process.pid,role)
            except psutil.NoSuchProcess:pass
        for p in self.processes.values():p.cpu_percent()
        psutil.cpu_percent()

    def read(self):
        memory=psutil.virtual_memory();swap=psutil.swap_memory();processes={}
        for pid,p in self.processes.items():
            try:
                if not p.is_running():raise psutil.NoSuchProcess(pid)
                processes[str(pid)]=dict(name=p.name(),role=self.roles[pid],rss=p.memory_info().rss,cpu_percent=p.cpu_percent(),created=p.create_time())
            except psutil.NoSuchProcess:processes[str(pid)]=dict(missing=True)
        counters=dict(line.split() for line in Path('/proc/vmstat').read_text().splitlines())
        return dict(cpu_percent=psutil.cpu_percent(),ram_total=memory.total,ram_used=memory.total-memory.available,
            swap_used=swap.used,swap_written=swap.sout,oom_kill=int(counters['oom_kill']) if 'oom_kill' in counters else None,
            processes=processes,gpu=gpu_usage([int(pid) for pid,p in processes.items() if not p.get('missing')]))
