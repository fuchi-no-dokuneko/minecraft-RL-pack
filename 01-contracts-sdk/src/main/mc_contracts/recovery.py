import time
import httpx


def operation(http,world_uuid,request_id,timeout=30):
    """Recover the original operation; never submit a second mutation."""
    deadline=time.monotonic()+timeout
    while time.monotonic()<deadline:
        try:
            response=http.get(f'/api/operations/{world_uuid}/{request_id}')
            response.raise_for_status()
            status=response.json()
            if status['status']=='COMPLETED':
                return status['result']
            if status['status'] in {'OUTCOME_UNKNOWN','ABORTED'}:
                if 'result' in status:return status['result']
                break
        except (httpx.TransportError,httpx.HTTPStatusError) as error:
            if isinstance(error,httpx.HTTPStatusError) and not error.response.is_server_error:raise
        time.sleep(.05)
    return dict(code='OUTCOME_UNKNOWN',request_id=request_id,world_uuid=world_uuid)
