import time
from uuid import uuid4
import httpx


class Client:
    def __init__(self, url="https://127.0.0.1:8443"):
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
        response = self.http.post(f'/api/worlds/{world["world_uuid"]}/{operation}', json=request)
        response.raise_for_status()
        result = response.json()
        deadline = time.monotonic() + 30
        while result.get("code") == "RUNNING" and time.monotonic() < deadline:
            time.sleep(.05)
            status = self.http.get(f'/api/operations/{world["world_uuid"]}/{key}').json()
            if status["status"] == "COMPLETED":
                result = status["result"]
            elif status["status"] == "OUTCOME_UNKNOWN":
                return {"code": "OUTCOME_UNKNOWN", "request_id": key}
        return result

    def close(self):
        self.http.close()
