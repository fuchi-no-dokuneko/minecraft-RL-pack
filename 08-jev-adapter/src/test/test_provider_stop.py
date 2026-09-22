import tempfile,unittest
from pathlib import Path
from unittest.mock import patch
import httpx
from mc_jev.provider import Provider
from mc_jev.models import AdapterError


class StopTests(unittest.IsolatedAsyncioTestCase):
    async def exercise(self,connection):
        with tempfile.TemporaryDirectory(prefix='mc-jev-stop-') as folder:
            app=Path(folder);config=dict(credentials_file='unused',model='jev-latest',
                max_consecutive_failures=3,request_timeout_ms=1000)
            provider=Provider(app,config);await provider.http.aclose();requests=[]
            def transport(request):
                requests.append(request)
                if connection:raise httpx.ConnectError('offline',request=request)
                return httpx.Response(503,request=request,json={'error':'unavailable'})
            provider.http=httpx.AsyncClient(transport=httpx.MockTransport(transport))
            count=1 if connection else 3
            with patch('mc_jev.provider.credential',return_value='fixture-key'):
                for _ in range(count):
                    with self.assertRaises(AdapterError) as error:
                        await provider.decide({},'move',{'north':'north'})
                    self.assertEqual(error.exception.result['code'],'JEV_UNAVAILABLE')
                with self.assertRaises(AdapterError) as error:
                    await provider.decide({},'move',{'north':'north'})
                self.assertEqual(error.exception.result['code'],'JEV_BLOCKED')
            self.assertEqual(len(requests),count)
            self.assertEqual(provider.state.data['attempts'],count)
            restored=Provider(app,config)
            self.assertTrue(restored.state.data['blocked'])
            self.assertNotIn('fixture-key',(app/'data/api-state.json').read_text())
            await provider.http.aclose();await restored.http.aclose()

    async def test_connection_stops_immediately(self):await self.exercise(True)
    async def test_three_service_failures_stop(self):await self.exercise(False)


if __name__=='__main__':unittest.main()
