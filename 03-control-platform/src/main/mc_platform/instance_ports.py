import json
import socket
import psutil
from mc_contracts.errors import DomainError
from mc_contracts.process import owned
from mc_contracts.process_exit import terminate


def owners(root,port):
    found={c.pid for c in psutil.net_connections('tcp4')
        if c.laddr.port==port and c.status=='LISTEN'}
    for state in (root/'02-minecraft-runtime/data').glob('*/instance.json'):
        data=json.loads(state.read_text())
        if data['port']==port and (process:=owned(state)):found.add(process.pid)
    result=[]
    for pid in found:
        try:result.append(dict(pid=pid,name=psutil.Process(pid).name() if pid else 'unknown'))
        except psutil.NoSuchProcess:pass
    return result


def require_port(root,port,force=False):
    holders=owners(root,port)
    if not holders:
        with socket.socket(socket.AF_INET) as sock:
            sock.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)
            try:sock.bind(('0.0.0.0',port));return
            except OSError:holders=[dict(pid=None,name='unknown')]
    if not force or any(p['pid'] is None for p in holders):
        raise DomainError('PORT_IN_USE',port=port,owners=holders)
    for owner in holders:
        try:
            terminate(psutil.Process(owner['pid']),12)
        except psutil.NoSuchProcess:pass
    require_port(root,port)
