import httpx
from mc_contracts.client import Client


def test_server_error_recovers_original_request_without_second_post():
    posts=[];gets=[]
    def serve(request):
        if request.method=='POST':
            posts.append(request)
            return httpx.Response(500,text='response persistence failed')
        gets.append(str(request.url))
        return httpx.Response(200,json=dict(status='COMPLETED',result=dict(code='OK',request_id='fixed',actual_ticks=10)))
    client=Client('https://test');client.http.close()
    client.http=httpx.Client(transport=httpx.MockTransport(serve),base_url='https://test')
    try:
        result=client.call(dict(world_uuid='w',incarnation=1,episode_id='e'),'Step',request_id='fixed')
        assert result['code']=='OK' and result['actual_ticks']==10
        assert len(posts)==1 and gets==['https://test/api/operations/w/fixed']
    finally:client.close()
