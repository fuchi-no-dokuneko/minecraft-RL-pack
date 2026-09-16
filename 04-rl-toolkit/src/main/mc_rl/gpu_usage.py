from pathlib import Path
import re


def gpu_usage(pids):
    result={}
    for pid in pids:
        folder=Path(f'/proc/{pid}/fdinfo')
        try:
            files=list(folder.iterdir())
        except OSError:
            continue
        for path in files:
            try:
                text=path.read_text()
            except OSError:
                continue
            if 'drm-driver:' not in text:
                continue
            fields=dict(line.split(':',1) for line in text.splitlines() if ':' in line)
            client=fields.get('drm-client-id','').strip()
            key=f'{pid}:{client}'
            if key in result:
                continue
            engines={k.removeprefix('drm-engine-'):int(v.split()[0]) for k,v in fields.items()
                     if k.startswith('drm-engine-') and v.strip().endswith(' ns')}
            resident=0
            for k,v in fields.items():
                if k.startswith('drm-resident-'):
                    match=re.fullmatch(r'\s*(\d+)\s*(KiB|MiB|bytes)?\s*',v)
                    if match:
                        resident+=int(match[1])*{'KiB':1024,'MiB':1048576,'bytes':1,None:1}[match[2]]
            result[key]=dict(pid=pid,driver=fields['drm-driver'].strip(),engine_ns=engines,
                             resident_bytes=resident,memory_kind='DRM resident; integrated/shared on i915')
    return result
