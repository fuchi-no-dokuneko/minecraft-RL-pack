import json,socket,subprocess,sys,threading,time
from pathlib import Path
import psutil
from mc_contracts.client import Client


class LifecycleProbe:
    def __init__(self):
        self.client=Client();self.rows=[];self.peak=0;self.samples=[]
        self.done=threading.Event();self.thread=threading.Thread(target=self.monitor,daemon=True)
        self.thread.start()

    def monitor(self):
        while not self.done.is_set():
            pids=[]
            for p in psutil.process_iter(['pid','cmdline']):
                if any(a.startswith('-Dmc.world=') for a in p.info['cmdline'] or []):pids.append(p.pid)
            self.peak=max(self.peak,len(pids))
            if not self.samples or self.samples[-1]['pids']!=pids:
                self.samples.append(dict(time=time.time(),pids=pids))
            self.done.wait(.1)

    def api(self,method,path,data=None,status=200):
        result=self.client.http.request(method,path,json=data,timeout=60)
        value=result.json();self.rows.append(dict(method=method,path=path,input=data,status=result.status_code,result=value))
        assert result.status_code==status,(result.status_code,value)
        return value

    def stopped(self,name,pid,port):
        value=self.api('DELETE','/api/instances/'+name);assert value['status']=='STOPPED'
        end=time.monotonic()+5
        while psutil.pid_exists(pid) and time.monotonic()<end:time.sleep(.05)
        assert not psutil.pid_exists(pid),pid
        with socket.socket(socket.AF_INET) as sock:
            sock.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1);sock.bind(('0.0.0.0',port))

    def listener(self,port):
        code='import socket,time;s=socket.socket();s.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1);s.bind(("0.0.0.0",'+str(port)+'));s.listen();print("READY",flush=True);time.sleep(300)'
        process=subprocess.Popen([sys.executable,'-c',code],stdout=subprocess.PIPE,text=True)
        assert process.stdout.readline().strip()=='READY';return process

    def close(self,out):
        self.done.set();self.thread.join();self.client.close()
        out.update(peak_world_processes=self.peak,process_samples=self.samples,requests=self.rows)
        Path('fan-out/lifecycle-result.json').write_text(json.dumps(out,indent=2))
