from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[4]
RUNTIME = ROOT / 'runtime'
VENV = ROOT / 'server/.local-tool-app/venv/bin/python'
TLS = ROOT / 'server/.local-tool-app/tls'
CONFIG = yaml.safe_load((ROOT/'server/config/config.yaml').read_text())
PORTS = yaml.safe_load((ROOT/'server/config/port-config.yaml').read_text())

def environment():
    import os
    return dict(os.environ, PYTHONPATH=':'.join(map(str,[
        ROOT/'server/src/main', ROOT/'server/.local-tool-app/generated'])))
