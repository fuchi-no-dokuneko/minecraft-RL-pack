import asyncio
from pathlib import Path
import ssl
from aiohttp import web
import grpc
from .paths import ROOT, TLS, PORTS
from .rpc import Client

METHODS = {'Observe','Step','SetMode','InitScenario','AcquireControl',
 'ReleaseControl','SubmitAction','SetSpawnConfig','GetSpawnConfig',
 'GetRegionSnapshot','Save'}

async def call(request):
    method = request.match_info['method']
    if method not in METHODS:
        raise web.HTTPNotFound()
    data = await request.json()
    instance = data.pop('instance','a')
    if instance not in ('a','b'):
        raise web.HTTPBadRequest(text='unknown instance')
    client = Client(instance)
    try:
        reply = await asyncio.to_thread(client.call, method, **data)
        return web.json_response(reply)
    except grpc.RpcError as exc:
        return web.json_response({'ok':False,'code':'RPC_UNAVAILABLE',
          'ready':False,'detail':exc.code().name},status=503)
    except (ValueError, TypeError) as exc:
        return web.json_response({'ok':False,'code':'INVALID_ARGUMENT',
          'detail':str(exc)},status=400)
    finally:
        client.close()

async def index(request):
    return web.FileResponse(ROOT/'client-browser/index.html')

def main():
    app = web.Application(client_max_size=1024*1024)
    app.router.add_get('/', index)
    app.router.add_post('/api/{method}', call)
    app.router.add_static('/assets', ROOT/'client-browser/src')
    app.router.add_static('/vendor', ROOT/'client-browser/.local-tool-app/node_modules/three/build')
    tls = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    tls.load_cert_chain(TLS/'server.pem', TLS/'server.key')
    web.run_app(app, host='0.0.0.0',port=PORTS['api']['port'],ssl_context=tls)

if __name__=='__main__':
    main()
