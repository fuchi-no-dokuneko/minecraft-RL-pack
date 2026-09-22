import asyncio,base64,json,sys
from pathlib import Path
from uuid import uuid4
import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client
sys.path.insert(0,str(Path('03-control-platform/src/test').resolve()))
from live_session import LiveWorld

out={'cases':[]}


async def main():
    t=LiveWorld('b','mcp-image-native')
    try:
        t.call('Reset',dict(scene='gameplay',actors=[dict(key=s,species=s,x=x,z=-12.5)
            for s,x in [('witch_r',.5),('human_r',4.5),('human_s',-4.5)]]))
        f=t.acquire();key={k:t.world[k] for k in ('world_uuid','incarnation','episode_id')}
        def factory(**kw):return httpx.AsyncClient(**kw,verify=False,trust_env=False,follow_redirects=True)
        async with streamablehttp_client('https://127.0.0.1:8444/mcp',httpx_client_factory=factory) as streams:
            async with ClientSession(streams[0],streams[1]) as session:
                await session.initialize();assert 'observe_image' in [v.name for v in (await session.list_tools()).tools]
                async def capture(label,expected='OK',**override):
                    args=dict(key,camera_id='uat',request_id=str(uuid4()));args.update(override)
                    r=await session.call_tool('observe_image',args);assert not r.isError,r
                    value=json.loads(r.content[0].text);assert value['code']==expected,value
                    images=[v for v in r.content if v.type=='image'];assert len(images)==int(expected=='OK')
                    if images:
                        frame=value['frame'];assert frame['tick']==t.world['tick']
                        for k in key:assert frame[k]==key[k]
                        assert frame['snapshot_id']==value['observation']['snapshot_id']
                        assert images[0].mimeType=='image/png' and r.meta['game_type']=='game_state_public'
                        Path('fan-out/mcp-image-'+label+'.png').write_bytes(base64.b64decode(images[0].data))
                    out['cases'].append(dict(label=label,request=args,result=value,image_count=len(images)))
                for a in t.world['actors']:
                    t.call('SetCamera',dict(camera_id='uat',mode='tracking',actor_uuid=a['actor_uuid'],offset=[0,3,-3],fov=52))
                    await capture(a['species'])
                t.step(10,[dict(f,move=dict(world_dx=0,world_dz=1))]);await capture('after-step')
                await capture('old-episode','STALE_EPISODE',episode_id=str(uuid4()))
                t.call('SetCamera',dict(camera_id='missing-mcp-worker',mode='tracking'))
                await capture('timeout','OBSERVATION_UNAVAILABLE',camera_id='missing-mcp-worker')
                tick=t.world['tick'];t.call('Observe');assert t.world['tick']==tick
        out['status']='PASS'
    finally:t.close()


try:asyncio.run(main());print('MCP_NATIVE_IMAGES_IDENTITY_AND_TIMEOUT_PASS')
finally:Path('fan-out/mcp-image-result.json').write_text(json.dumps(out,indent=2))
