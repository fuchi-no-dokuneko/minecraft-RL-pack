import os
from pathlib import Path
import psutil
from .paths import RUNTIME

def state_path(name):
    if name not in ('a', 'b', 'api'):
        raise ValueError('unknown instance')
    return RUNTIME/name/'process.json'

def read_process(name):
    import json
    path = state_path(name)
    if not path.exists():
        return None
    state = json.loads(path.read_text())
    try:
        p = psutil.Process(state['pid'])
        if p.create_time() != state['create_time'] or p.status()=='zombie':
            return None
        return p
    except psutil.NoSuchProcess:
        return None

def status(name):
    p = read_process(name)
    return {'instance':name, 'running':p is not None,
            'pid':p.pid if p else None}

def stop(name):
    p = read_process(name)
    if p:
        children = p.children(recursive=True)
        p.terminate()
        _, live = psutil.wait_procs([p]+children, timeout=15)
        for child in live:
            child.kill()
        psutil.wait_procs(live, timeout=5)
    return status(name)
