import json
import subprocess
from threading import Thread
import psutil


def launch(root,run,name,world,incarnation,port,composition,settings):
    command=[str(root/'.local-tool/jdk/bin/java'),'-Djava.net.preferIPv4Stack=true',
        '-Xms128m','-Xmx1024m',f'-Dmc.world={world}',f'-Dmc.incarnation={incarnation}',
        f'-Dmc.composition={composition}',f'-Dmc.ca={root / "03-control-platform/data/tls.crt"}',
        '-jar',str(root/'02-minecraft-runtime/.local-tool-app/fabric-server.jar'),'nogui']
    with (run/'console.log').open('ab') as log:
        child=subprocess.Popen(command,cwd=run,stdin=subprocess.DEVNULL,
            stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
    data=dict(world_uuid=world,incarnation=incarnation,port=port,pid=child.pid,
        composition=composition,settings=settings,created=psutil.Process(child.pid).create_time(),status='STARTING')
    temporary=run/'instance.json.tmp';temporary.write_text(json.dumps(data))
    temporary.replace(run/'instance.json')
    Thread(target=child.wait,daemon=True,name=f'reap-{name}').start()
    return data
