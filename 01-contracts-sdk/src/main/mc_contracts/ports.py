import psutil
import socket
import yaml
from .models import Port


def check_ports(app, force):
    for raw in yaml.safe_load((app / "config/port-config.yaml").read_text())["ports"]:
        config = Port.model_validate(raw)
        address = "127.0.0.1" if config.policy == "local" else "0.0.0.0"
        with socket.socket(socket.AF_INET) as sock:
            sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            try:
                sock.bind((address, config.port))
                continue
            except OSError:
                pass
        owners = {c.pid for c in psutil.net_connections("tcp4")
                  if c.laddr.port == config.port and c.status == "LISTEN"}
        names = [(pid, psutil.Process(pid).name() if pid else "unknown") for pid in owners]
        if not force or None in owners or not owners:
            raise SystemExit(f"PORT_IN_USE port={config.port} owners={names}; use --force explicitly")
        for pid in owners:
            p = psutil.Process(pid)
            p.terminate()
            try:
                p.wait(5)
            except psutil.TimeoutExpired:
                p.kill()
                p.wait(5)
