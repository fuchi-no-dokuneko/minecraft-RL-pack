from pathlib import Path
from uuid import uuid4
from mc_platform.instances import InstanceManager
from redstone_process import run
from redstone_compare import compare

root=Path.cwd();manager=InstanceManager(root)
world=str(uuid4());previous=manager.status('b');manager.stop('b')
try:
    for index,mode in enumerate(('VANILLA','PLAY','SPRINT'),1):run(root,mode,world,index)
    compare(root)
finally:
    if previous.get('running'):
        print('B_RESTORED',manager.start('b',previous['port'],previous['composition'],
              settings=previous.get('settings')),flush=True)
