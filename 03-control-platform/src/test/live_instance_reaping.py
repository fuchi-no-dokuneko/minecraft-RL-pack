import json
import socket
import subprocess
import time
from pathlib import Path
import psutil
from mc_contracts.client import Client


def main():
    client=Client(); rows=[]
    try:
        for index in range(2):
            response=client.http.post('/api/instances',json=dict(name='a',port=25565,composition='full'))
            response.raise_for_status();instance=response.json()
            world=client.wait_world(instance['world_uuid'],instance['incarnation'],timeout=180)
            assert world['ready'],world
            started=time.monotonic()
            result=subprocess.run(['02-minecraft-runtime/start.sh','a','--stop'],capture_output=True,text=True,timeout=25)
            elapsed=time.monotonic()-started
            assert result.returncode==0,(result.stdout,result.stderr)
            assert not psutil.pid_exists(instance['pid']),instance
            with socket.socket(socket.AF_INET) as sock:
                sock.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)
                sock.bind(('0.0.0.0',25565))
            row=dict(instance=instance,stop_seconds=elapsed,exit_code=result.returncode,
                     pid_exists=False,port_released=True,stdout=result.stdout)
            rows.append(row);print('REAPED',index,instance['pid'],elapsed,flush=True)
    finally:
        Path('fan-out/instance-reaping.json').write_text(json.dumps(rows,indent=2));client.close()
    print('NATIVE_INSTANCE_REAPING_PASS')


if __name__=='__main__':main()
