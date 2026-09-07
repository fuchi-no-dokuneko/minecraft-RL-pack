import json,socket,subprocess,time
from pathlib import Path
from lab.paths import ROOT,PORTS
from lab.process_state import stop,status

subprocess.run(['./run-python','tools/stop-observer.py'],cwd=ROOT,check=True)
for name in ['api','a','b']:stop(name)
results={name:status(name) for name in ['api','a','b']}
ports={}
for spec in PORTS.values():
    port=spec['port']
    with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as s:
        s.settimeout(.3);ports[str(port)]=s.connect_ex(('127.0.0.1',port))==0
result={'instances':results,'listening_ports':ports,
 'remaining_managed_processes':sum(v['running'] for v in results.values()),
 'occupied_test_ports':sum(ports.values())}
out=ROOT/'evidence/process';out.mkdir(exist_ok=True)
(out/f'stop-{time.time_ns()}.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result));assert not result['remaining_managed_processes'] and not result['occupied_test_ports']
