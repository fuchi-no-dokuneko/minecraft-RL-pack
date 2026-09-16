import json
import os
import re
import socket
import subprocess
from threading import Thread
from uuid import uuid4
import psutil
from mc_contracts.process import owned, stop
from mc_contracts.errors import DomainError
from .prepare import prepare


class InstanceManager:
    def __init__(self, root):
        self.root = root

    def path(self, name):
        if not re.fullmatch(r"[a-z0-9_-]{1,32}", name):
            raise DomainError("CONFIG_INVALID", field="instance_name")
        return self.root / "02-minecraft-runtime/data" / name

    def start(self, name, port, composition="full"):
        if composition not in {"full","control"}:raise DomainError("CONFIG_INVALID",field="composition")
        run = self.path(name)
        state = run / "instance.json"
        if owned(state):
            return self.status(name)
        if not 1024 <= port <= 65535:
            raise DomainError("CONFIG_INVALID", field="port")
        with socket.socket(socket.AF_INET) as test:
            test.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            try:
                test.bind(("0.0.0.0", port))
            except OSError:
                raise DomainError("PORT_IN_USE", port=port)
        previous = json.loads(state.read_text()) if state.exists() else {}
        world = previous.get("world_uuid", str(uuid4()))
        incarnation = previous.get("incarnation", 0) + 1
        run = prepare(self.root, name, port)
        command = [str(self.root / ".local-tool/jdk/bin/java"),
            "-Djava.net.preferIPv4Stack=true", "-Xms128m", "-Xmx1024m",
            f"-Dmc.world={world}", f"-Dmc.incarnation={incarnation}",
            f"-Dmc.composition={composition}",
            f'-Dmc.ca={self.root / "03-control-platform/data/tls.crt"}',
            "-jar", str(self.root / "02-minecraft-runtime/.local-tool-app/fabric-server.jar"), "nogui"]
        with (run / "console.log").open("ab") as log:
            p = subprocess.Popen(command, cwd=run, stdin=subprocess.DEVNULL,
                stdout=log, stderr=subprocess.STDOUT, start_new_session=True)
        data = dict(world_uuid=world, incarnation=incarnation, port=port, pid=p.pid,composition=composition,
                    created=psutil.Process(p.pid).create_time(), status="STARTING")
        state.write_text(json.dumps(data))
        Thread(target=p.wait, daemon=True, name=f"reap-{name}").start()
        return data

    def stop(self, name):
        state = self.path(name) / "instance.json"
        stop(owned(state))
        return {"status": "STOPPED"}

    def status(self, name):
        state = self.path(name) / "instance.json"
        if not state.exists():return {"running":False,"status":"STOPPED"}
        running=bool(owned(state))
        return dict(json.loads(state.read_text()),running=running,status="RUNNING" if running else "STOPPED")
