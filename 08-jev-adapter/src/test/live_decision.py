import asyncio,json
from pathlib import Path
from live_session import LiveWorld
from mcp_wire import connected,call
from decision_case import run


async def main(out):
    t=LiveWorld('a','jev-native-actions');trace=[]
    try:
        t.call('Reset',dict(scene='gameplay',seed=11,actors=[
            dict(key='h',species='human_r',x=6.5,z=-12.5),
            dict(key='w',species='witch_r',x=-8.5,z=-12.5)],
            config=dict(day_minutes=600,initial_potions=0)))
        frames=[t.acquire(kind) for kind in ('human_r','witch_r')]
        async with connected('/jev/mcp') as jev,connected('/mcp') as native:
            before,_=await call(jev,'jev_status',{},trace);out['api_before']=before
            out['cases']=[]
            for frame,format,execute in zip(frames,('json','text'),(False,True)):
                case=await run(t,jev,native,frame,format,execute,trace);out['cases'].append(case)
                if case['status']=='BLOCKED':
                    out['status']='BLOCKED';break
            after,_=await call(jev,'jev_status',{},trace);out['api_after']=after
            out['events']=t.call('GetEvents',dict(after=0))['events']
            if out.get('status')!='BLOCKED':
                assert after['attempts']-before['attempts']==2 and not after['blocked']
                out['status']='PASS'
    finally:
        out['trace']=trace;t.close()


out={}
try:asyncio.run(main(out))
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    Path('fan-out/jev-decision-result.json').write_text(json.dumps(out,indent=2))
    print('JEV_NATIVE_DECISION_'+out.get('status','FAIL'),flush=True)
if out['status']!='PASS':raise SystemExit(2)
