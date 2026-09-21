import glob,shutil
from pathlib import Path


def collect(patterns,folder,start):
    rows=[]
    for pattern in patterns:
        native=pattern.startswith('process:')
        base=Path('/mnt/agnet/AI-agent-media/process-cache/minecraft') if native else Path('fan-out')
        pattern=pattern.removeprefix('process:')
        for name in sorted(glob.glob(str(base/pattern),recursive=True)):
            source=Path(name)
            if not source.is_file() or source.stat().st_mtime_ns<start:continue
            relative=source.relative_to(base)
            if native:relative=Path('native-captures')/relative
            target=folder/'artifacts'/relative
            target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(source,target)
            rows.append(dict(source=str(source),copy=str(target.relative_to(folder)),bytes=source.stat().st_size))
    return rows
