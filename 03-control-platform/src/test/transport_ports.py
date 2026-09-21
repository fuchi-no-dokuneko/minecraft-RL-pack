import json,socket,ssl
from pathlib import Path
import psutil


def inspect_transport():
    connections=psutil.net_connections('tcp4');services={};worlds={};tls={}
    for module,port in [('03-control-platform',8443),('05-mcp-gateway',8444)]:
        pid=json.loads(Path(module+'/data/process.json').read_text())['pid']
        process=psutil.Process(pid);pids={pid,*[p.pid for p in process.children(recursive=True)
            if not any(a.startswith('-Dmc.world=') for a in p.cmdline())]}
        listeners=sorted({c.laddr.port for c in connections if c.pid in pids and c.status=='LISTEN'})
        assert listeners==[port],(module,listeners)
        services[module]=dict(pid=pid,listeners=listeners)
        context=ssl._create_unverified_context();context.set_alpn_protocols(['h2'])
        with socket.socket(socket.AF_INET) as raw:
            raw.settimeout(5)
            with context.wrap_socket(raw,server_hostname='127.0.0.1') as stream:
                stream.connect(('127.0.0.1',port));assert stream.selected_alpn_protocol()=='h2'
                tls[port]=dict(tls=stream.version(),alpn=stream.selected_alpn_protocol())
    for name in ('a','b'):
        state=json.loads(Path('02-minecraft-runtime/data',name,'instance.json').read_text());pid=state['pid']
        listeners=sorted({c.laddr.port for c in connections if c.pid==pid and c.status=='LISTEN'})
        assert listeners==[state['port']]
        links=[dict(local=list(c.laddr),remote=list(c.raddr)) for c in connections
            if c.pid==pid and c.status=='ESTABLISHED' and c.raddr.port==8443]
        assert len(links)==1,(name,links)
        worlds[name]=dict(world_uuid=state['world_uuid'],pid=pid,listeners=listeners,world_link=links)
    return dict(platforms=services,worlds=worlds,tls=tls,platform_tcp_ports=2,game_tcp_ports=2)
