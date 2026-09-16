import warnings
import httpx


def release(env):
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
        env.client.close()
