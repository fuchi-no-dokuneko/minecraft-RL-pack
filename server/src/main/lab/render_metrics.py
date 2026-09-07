"""Linux process and i915 per-client counters; no privileged tooling."""
from pathlib import Path
import psutil,time

def sample():
    for process in psutil.process_iter(['pid','cmdline']):
        if 'net.fabricmc.devlaunchinjector.Main' not in (process.info['cmdline'] or []):continue
        cpu=process.cpu_times();clients={}
        for file in Path(f'/proc/{process.pid}/fdinfo').iterdir():
            try:text=file.read_text()
            except OSError:continue
            if 'drm-client-id:' not in text:continue
            fields=dict(line.split(':',1) for line in text.splitlines() if ':' in line)
            clients[fields['drm-client-id'].strip()]=fields
        return {'wall_ns':time.time_ns(),'pid':process.pid,'rss_bytes':process.memory_info().rss,
          'cpu_seconds':cpu.user+cpu.system,'drm_clients':clients}
    return {'error':'OBSERVER_PROCESS_MISSING'}

def difference(before,after):
    duration=(after['wall_ns']-before['wall_ns'])/1e9
    gpu_ns=0
    for key,value in after['drm_clients'].items():
        previous=before['drm_clients'].get(key,{})
        for engine,v in value.items():
            if engine.startswith('drm-engine-') and not engine.startswith('drm-engine-capacity-'):
                gpu_ns+=int(v.split()[0])-int(previous.get(engine,'0 ns').split()[0])
    return {'wall_seconds':duration,'cpu_seconds':after['cpu_seconds']-before['cpu_seconds'],
      'rss_bytes':after['rss_bytes'],'gpu_engine_seconds':gpu_ns/1e9,
      'gpu_engine_percent':100*gpu_ns/1e9/duration,'gpu_counter_source':'i915 proc fdinfo',
      'gpu_memory':after['drm_clients']}
