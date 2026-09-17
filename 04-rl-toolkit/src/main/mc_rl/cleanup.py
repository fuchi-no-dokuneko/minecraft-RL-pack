import warnings
import httpx
from mc_contracts.client import Client
from mc_contracts.heartbeat import Heartbeat
from .settings import timeouts


def connect(env,world_uuid,url,job_id):
    env.closed=False
    env.job_id=job_id
    env.client=Client(url)
    try:
        env.world=env.client.wait_world(world_uuid,timeout=timeouts()['world_ready_timeout_ms']/1000)
        env.session=env._call('AcquireEnvironment',dict(job_id=job_id,mode='TRAINING'))['env_session_id']
    except BaseException:
        env.client.close()
        raise
    env.leases=[]
    env.heartbeat=Heartbeat(env.world,env.session,env.leases,url)


def release(env):
    if env.closed:return
    env.heartbeat.close()
    operations=[("ReleaseActor",dict(a,next_mode="EXTERNAL_WAIT")) for a in env.leases]
    operations.append(("ReleaseEnvironment",{"mode":"FROZEN"}))
    try:
        for method,args in operations:
            try:
                result=env.client.call(env.world,method,args,env.session)
                if result["code"]!="OK":
                    warnings.warn(f"{method} cleanup: {result['code']}")
            except httpx.HTTPError as error:
                warnings.warn(f"{method} cleanup transport: {error}")
    finally:
        env.client.close();env.closed=True
