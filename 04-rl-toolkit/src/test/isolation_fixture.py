from dataclasses import dataclass
from pathlib import Path
import json,os,time
import gymnasium as gym
from mc_rl.vector import WorldFactory


class SlowInference(gym.Wrapper):
    def __init__(self,env,marker):
        super().__init__(env);self.marker=marker;self.first=True

    def step(self,action):
        if self.first:
            self.first=False
            Path(self.marker).write_text(json.dumps(dict(pid=os.getpid(),started=time.monotonic())))
            time.sleep(8)
        return self.env.step(action)


@dataclass(frozen=True)
class DelayedFactory(WorldFactory):
    marker: str = ''

    def __call__(self):
        return SlowInference(super().__call__(),self.marker)


def sample(group,phase,rows):
    started=time.monotonic()
    _,_,dones,infos=group.step([len(rows)%5])
    info=infos[0]
    assert info['job_id']=='isolation-B' and info['actual_ticks']==10
    assert info['tick_end']-info['tick_start']==10
    if rows:
        previous=rows[-1]
        assert info['world_uuid']==previous['world_uuid'] and info['incarnation']==previous['incarnation']
        if info['episode_id']==previous['episode_id']:assert info['tick_start']==previous['tick_end']
        else:assert info['tick_start']==0 and previous['done']
    rows.append(dict(info['provenance'],phase=phase,started=started,completed=time.monotonic(),
                     done=bool(dones[0]),truncated=info['TimeLimit.truncated']))


def crash(instance):
    import psutil
    process=psutil.Process(instance['pid'])
    assert abs(process.create_time()-instance['created'])<.01
    assert f"-Dmc.world={instance['world_uuid']}" in process.cmdline()
    process.kill()
    deadline=time.monotonic()+10
    while process.is_running() and process.status()!=psutil.STATUS_ZOMBIE:
        assert time.monotonic()<deadline
        time.sleep(.01)


def restart(client,b,rows):
    from concurrent.futures import ThreadPoolExecutor
    from mc_rl.settings import timeouts
    started=time.monotonic()
    response=client.http.post('/api/instances',json=dict(name='a',port=25565,composition='full'))
    response.raise_for_status();created=response.json()
    with ThreadPoolExecutor(max_workers=1) as pool:
        future=pool.submit(client.wait_world,created['world_uuid'],created['incarnation'],timeouts()['world_ready_timeout_ms']/1000)
        while not future.done():sample(b,'A_restarting',rows)
        world=future.result()
    return world,time.monotonic()-started
