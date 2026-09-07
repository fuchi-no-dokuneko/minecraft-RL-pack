import shutil,time
import grpc
from .paths import RUNTIME,ROOT
from .process_state import stop,status
from .manager import start

def baseline(instance='a'):
    stop(instance)
    source=RUNTIME/instance/'world'
    if not source.exists():raise FileNotFoundError('No Minecraft world to snapshot')
    target=ROOT/'assets/world-baseline'
    if target.exists():raise FileExistsError('Baseline already exists')
    shutil.copytree(source,target)
    return {'baseline':str(target),'instance':instance}

def reset(instance='a',world_copy='assets/world-baseline'):
    source=(ROOT/world_copy).resolve()
    if not source.is_relative_to(ROOT.resolve()/'assets'):raise ValueError('WORLD_COPY_OUTSIDE_ASSETS')
    if not source.exists():raise FileNotFoundError('Create baseline from a stopped Minecraft world')
    stop(instance)
    target=RUNTIME/instance/'world'
    if target.exists():shutil.rmtree(target)
    shutil.copytree(source,target)
    result=start(instance,refresh_mod=False)
    from .rpc import Client
    c=Client(instance)
    try:grpc.channel_ready_future(c.channel).result(timeout=120)
    finally:c.close()
    return result
