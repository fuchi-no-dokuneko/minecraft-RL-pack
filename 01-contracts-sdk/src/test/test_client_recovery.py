import httpx
from mc_contracts.client import Client


def test_lost_post_response_recovers_original_result_without_reposting():
    calls=[]
    def handle(request):
        calls.append((request.method,request.url.path))
        if request.method=='POST':raise httpx.ReadTimeout('reply lost',request=request)
        return httpx.Response(200,json=dict(status='COMPLETED',result=dict(code='OK',actual_ticks=10,request_id='id')))
    client=Client('https://127.0.0.1:8443');client.http.close()
    client.http=httpx.Client(transport=httpx.MockTransport(handle),base_url='https://127.0.0.1:8443')
    try:
        result=client.call(dict(world_uuid='w',incarnation=1,episode_id='e'),'Step',request_id='id')
        assert result['actual_ticks']==10 and result['request_id']=='id'
        assert calls==[('POST','/api/worlds/w/Step'),('GET','/api/operations/w/id')]
    finally:client.close()


def test_uncertain_transport_is_discardable_and_keeps_request_identity():
    def handle(request):
        if request.method=='POST':raise httpx.WriteTimeout('uncertain',request=request)
        return httpx.Response(200,json=dict(status='OUTCOME_UNKNOWN'))
    client=Client('https://127.0.0.1:8443');client.http.close()
    client.http=httpx.Client(transport=httpx.MockTransport(handle),base_url='https://127.0.0.1:8443')
    try:
        result=client.call(dict(world_uuid='w',incarnation=1,episode_id='e'),'Step',request_id='same')
        assert result==dict(code='OUTCOME_UNKNOWN',world_uuid='w',request_id='same')
    finally:client.close()
