import json,shutil,subprocess,time
from pathlib import Path
from uuid import uuid4
import psutil
from mc_platform.prepare import prepare
from mc_contracts.process import stop


class AutomationProcess:
    def __init__(self,folder,probe='automation',properties=()):
        self.root=Path.cwd();self.app=self.root/'02-minecraft-runtime';self.folder=folder
        self.probe=probe;self.properties=list(properties);self.run=prepare(self.root,probe+'-probe',25566);self.process=None
        shutil.copy2(self.app/'build/libs/minecraft-runtime-dev-probe.jar',self.run/'mods/probe.jar')

    def start(self,phase):
        state=self.run/'probe-state.json';s=json.loads(state.read_text()) if state.exists() else {}
        s=dict(world_uuid=s.get('world_uuid',str(uuid4())),incarnation=s.get('incarnation',0)+1);state.write_text(json.dumps(s))
        command=[str(self.root/'.local-tool/jdk/bin/java'),'-Djava.net.preferIPv4Stack=true','-Xms128m','-Xmx1024m',
            f'-Dmc.probe.{self.probe}=true',f'-Dmc.world={s["world_uuid"]}',f'-Dmc.incarnation={s["incarnation"]}',
            '-Dmc.composition=control',f'-Dmc.ca={self.root}/03-control-platform/data/tls.crt']
        if phase!='immediate':command.append(f'-Dmc.probe.{self.probe}.'+phase+'=true')
        command+=self.properties+['-jar',str(self.app/'.local-tool-app/fabric-server.jar'),'nogui']
        name=self.probe+('-dirty.json' if phase=='save' else '-result.json')
        (self.run/name).unlink(missing_ok=True)
        with (self.folder/(phase+'.log')).open('wb') as log:
            self.process=subprocess.Popen(command,cwd=self.run,stdin=subprocess.DEVNULL,stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
        (self.folder/(phase+'-launch.json')).write_text(json.dumps(dict(command=command,pid=self.process.pid),indent=2))
        return name

    def wait(self,name):
        end=time.monotonic()+240
        while not (self.run/name).exists():
            assert self.process.poll() is None,('PROBE_EXIT',self.process.returncode)
            assert time.monotonic()<end,'PROBE_TIMEOUT'
            time.sleep(.25)
        shutil.copy2(self.run/name,self.folder/name)
        return json.loads((self.run/name).read_text())

    def close(self):
        if self.process is not None:
            if self.process.poll() is None:stop(psutil.Process(self.process.pid))
            self.process.wait();self.process=None
