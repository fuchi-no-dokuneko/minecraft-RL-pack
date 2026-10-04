import os
from pathlib import Path
from urllib.parse import urlsplit
import yaml


def control(root=None):
    root=Path(root) if root else Path(__file__).resolve().parents[4]
    app=root/'03-control-platform'
    config=yaml.safe_load((app/'config/config.yaml').read_text())
    port=yaml.safe_load((app/'config/port-config.yaml').read_text())['ports'][0]['port']
    url=os.environ.get('MC_CONTROL_URL') or config.get('control_url') or f'https://127.0.0.1:{port}'
    parsed=urlsplit(url)
    if (parsed.scheme!='https' or not parsed.hostname or ':' in parsed.hostname or parsed.username
            or parsed.password or parsed.path not in {'','/'} or parsed.query or parsed.fragment):
        raise ValueError('CONFIG_INVALID: control_url requires an IPv4 HTTPS origin')
    port=parsed.port or 443
    if not 1024<=port<=65535:raise ValueError('CONFIG_INVALID: control port')
    ca=Path(os.environ.get('MC_CONTROL_CA') or config.get('control_ca') or app/'data/tls.crt')
    if not ca.is_absolute():ca=app/ca
    return dict(url=url.rstrip('/'),host=parsed.hostname,port=port,ca=str(ca))
