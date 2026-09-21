import json
import re
import socket
from uuid import uuid4
from mc_contracts.process import owned, stop
from mc_contracts.errors import DomainError
from .prepare import prepare
from .instance_settings import validate
from .instance_launch import launch


class InstanceManager:
    def __init__(self, root):
        self.root = root

    def path(self, name):
        if not re.fullmatch(r"[a-z0-9_-]{1,32}", name):
            raise DomainError("CONFIG_INVALID", field="instance_name")
        return self.root / "02-minecraft-runtime/data" / name

    def start(self, name, port, composition="full",settings=None):
        if composition not in {"full","control"}:raise DomainError("CONFIG_INVALID",field="composition")
        run = self.path(name)
        state = run / "instance.json"
        previous = json.loads(state.read_text()) if state.exists() else {}
        options=validate(previous.get('settings',{}),settings)
        if owned(state):
            if port!=previous['port'] or composition!=previous.get('composition','full') or options!=validate(previous.get('settings',{})):
                raise DomainError('BUSY',reason='Stop the instance before changing launch settings')
            return self.status(name)
        if not 1024 <= port <= 65535:
            raise DomainError("CONFIG_INVALID", field="port")
        with socket.socket(socket.AF_INET) as test:
            test.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            try:
                test.bind(("0.0.0.0", port))
            except OSError:
                raise DomainError("PORT_IN_USE", port=port)
        world = previous.get("world_uuid", str(uuid4()))
        incarnation = previous.get("incarnation", 0) + 1
        run = prepare(self.root, name, port,options)
        return launch(self.root,run,name,world,incarnation,port,composition,options)

    def stop(self, name):
        state = self.path(name) / "instance.json"
        stop(owned(state))
        return {"status": "STOPPED"}

    def status(self, name):
        state = self.path(name) / "instance.json"
        if not state.exists():return {"running":False,"status":"STOPPED"}
        running=bool(owned(state))
        return dict(json.loads(state.read_text()),running=running,status="RUNNING" if running else "STOPPED")
