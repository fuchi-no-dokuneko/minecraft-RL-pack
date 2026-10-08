import time
from uuid import uuid4
import httpx


class Client:
    def __init__(self, url=None):
        if url is None:
            from .endpoint import control
            url=control()['url']
        self.http = httpx.Client(base_url=url, verify=False, timeout=12, trust_env=False)

    def worlds(self):
        response = self.http.get("/api/worlds")
        response.raise_for_status()
        return response.json()["worlds"]

    def wait_world(self, world_uuid, incarnation=None, timeout=60):
        deadline=time.monotonic()+timeout
        while True:
            try:
                for world in self.worlds():
                    if (world["world_uuid"]==world_uuid and world["connected"] and world["ready"]
                            and (incarnation is None or world["incarnation"]==incarnation)):
                        return world
            except httpx.HTTPError:
                pass
            if time.monotonic()>=deadline:
                raise TimeoutError(f"World {world_uuid} incarnation {incarnation} did not become READY")
            time.sleep(.25)

    def call(self, world, operation, args=None, env_session_id="", request_id=None):
        key = request_id or str(uuid4())
        request = dict(request_id=key, world_uuid=world["world_uuid"],
            incarnation=world["incarnation"], episode_id=world["episode_id"],
            env_session_id=env_session_id, args=args or {})
        try:
            response = self.http.post(f'/api/worlds/{world["world_uuid"]}/{operation}', json=request)
            response.raise_for_status()
            result = response.json()
        except (httpx.TransportError,httpx.HTTPStatusError) as error:
            if isinstance(error,httpx.HTTPStatusError) and not error.response.is_server_error:raise
            result = {'code':'RUNNING'}
        if result.get('code')=='RUNNING':
            from .recovery import operation as recover
            return recover(self.http,world['world_uuid'],key)
        return result

    def close(self):
        self.http.close()
