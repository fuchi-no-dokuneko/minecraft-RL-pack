import json
from pathlib import Path
from mc_rl.actor_env import ActorEnv

FIELDS=['x','y','z','vx','vy','vz','health','max_health','souls','command','revive','summon']


class Probe(ActorEnv):
    def __init__(self,task,label,world='a'):
        self.path=Path('fan-out/'+label+'.jsonl');self.path.write_text('')
        wid=json.loads(Path('02-minecraft-runtime/data/'+world+'/instance.json').read_text())['world_uuid']
        super().__init__(wid,task,job_id=label)

    def _call(self,method,args=None,request_id=None):
        try:result=super()._call(method,args,request_id)
        except Exception as error:
            self.save(dict(operation=method,args=args,error=repr(error)));raise
        self.save(dict(operation=method,args=args,result=result));return result

    def save(self,value):
        with self.path.open('a') as f:f.write(json.dumps(value)+'\n')


def task(kind,actions,ticks=20):
    return dict(stop_spec=dict(castle_success=False,tick_limit=2000),environment=dict(
        actor_kind=kind,step_ticks=ticks,observation_fields=FIELDS,actions=actions))


def moving():
    return [{}]+[dict(move=dict(world_dx=x,world_dz=z)) for x,z in [(0,-1),(0,1),(1,0),(-1,0)]]
