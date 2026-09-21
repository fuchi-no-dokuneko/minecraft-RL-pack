from pathlib import Path
import time

_cache={}


def descriptors(pid):
    folder=Path(f'/proc/{pid}')
    try:start=folder.joinpath('stat').read_text().rsplit(') ',1)[1].split()[19]
    except (OSError,IndexError):
        _cache.pop(pid,None);return []
    now=time.monotonic();old=_cache.get(pid)
    if old and old[0]==start and now-old[1]<30 and all(p.exists() for p in old[2]):return old[2]
    files=[]
    try:
        for path in folder.joinpath('fdinfo').iterdir():
            try:
                if 'drm-driver:' in path.read_text():files.append(path)
            except OSError:pass
    except OSError:return []
    _cache[pid]=(start,now,files)
    return files


def invalidate(pid):
    _cache.pop(pid,None)
