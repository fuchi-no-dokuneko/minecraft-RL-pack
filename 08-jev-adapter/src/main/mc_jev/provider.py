import asyncio
import math
import time
import httpx
from .api_state import ApiState, credential
from .models import AdapterError


class Provider:
    def __init__(self, app, config):
        self.key_path=app/config['credentials_file']
        self.model=config['model']
        self.state=ApiState(app/'data/api-state.json', config['max_consecutive_failures'])
        transport=httpx.AsyncHTTPTransport(local_address='0.0.0.0', retries=0)
        self.http=httpx.AsyncClient(transport=transport, trust_env=False,
            timeout=config['request_timeout_ms']/1000)
        self.lock=asyncio.Lock()

    async def decide(self, state, instructions, choices):
        async with self.lock:
            key=credential(self.key_path)
            self.state.begin()
            body=dict(model=self.model, state=state, questions={'action':dict(
                type='choice', instructions=instructions, criteria=choices)})
            started=time.monotonic()
            try:
                response=await self.http.post('https://api.typesafe.ai/v1/systemone',
                    headers={'Authorization':'Bearer '+key}, json=body)
                response.raise_for_status()
                result=response.json();answer=result['answers']['action']
                if not isinstance(result.get('model'),str):raise ValueError('MODEL_MISSING')
                self.validate(answer, choices)
            except (httpx.HTTPError, ValueError, KeyError, TypeError, AttributeError) as error:
                connection=isinstance(error, (httpx.ConnectError, httpx.ConnectTimeout))
                status=error.response.status_code if isinstance(error,httpx.HTTPStatusError) else None
                reason=type(error).__name__+(f' HTTP {status}' if status else '')
                self.state.failed(reason, connection)
                raise AdapterError('JEV_UNAVAILABLE', reason=reason,
                    detail=str(error).replace(key,'[redacted]')[:400],provider_request=body,
                    blocked=self.state.data['blocked'], attempts=self.state.data['attempts']) from None
            self.state.success()
            return dict(request=body, response=result, milliseconds=(time.monotonic()-started)*1000)

    @staticmethod
    def validate(answer, choices):
        p=answer['probabilities'];values=[answer['confidence'], *p.values()]
        valid=answer['type']=='choice' and answer['choice'] in choices and set(p)==set(choices)
        valid &= all(isinstance(v,(int,float)) and math.isfinite(v) and 0<=v<=1 for v in values)
        if not valid or abs(sum(p.values())-1)>1e-4:raise ValueError('INVALID_CHOICE_RESPONSE')
