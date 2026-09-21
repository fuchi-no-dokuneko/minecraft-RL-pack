import json,subprocess
from concurrent.futures import ThreadPoolExecutor


def start_competing(probe,other,port):
    spec=dict(name='lifecycle-c',port=port,composition='control',view_distance=2,simulation_distance=2,force=True)
    def cli():
        args=['02-minecraft-runtime/start.sh','lifecycle-c','--port',str(port),
            '--composition','control','--view-distance','2','--simulation-distance','2','--force']
        result=subprocess.run(args,capture_output=True,text=True,timeout=60)
        assert result.returncode==0,(result.stdout,result.stderr)
        value=json.loads(result.stdout);probe.rows.append(dict(command=args,exit_code=result.returncode,result=value))
        return value
    tick=other.world['tick'];episode=other.world['episode_id']
    with ThreadPoolExecutor(max_workers=9) as pool:
        futures=[pool.submit(cli)]+[pool.submit(probe.api,'POST','/api/instances',spec) for _ in range(8)]
        for _ in range(10):other.step(1)
        values=[f.result() for f in futures]
    assert len({v['pid'] for v in values})==1
    assert len({v['incarnation'] for v in values})==1
    assert other.world['tick']==tick+10 and other.world['episode_id']==episode
    return values
