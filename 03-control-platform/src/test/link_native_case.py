import asyncio,time
from mc_contracts.heartbeat import Heartbeat


async def exercise(client,state,proxy,other):
    world=await asyncio.to_thread(client.wait_world,state['world_uuid'],state['incarnation'])
    async def call(operation,args=None,env=''):
        result=await asyncio.to_thread(client.call,world,operation,args,env)
        if result.get('code')=='OK' and 'observation' in result:world.update(result['observation'])
        return result
    env=(await call('AcquireEnvironment',dict(job_id='link-stall',mode='TRAINING')))['env_session_id']
    actor=next(a for a in world['actors'] if a['species']=='witch_r')
    lease=(await call('AcquireActor',dict(actor_uuid=actor['actor_uuid'],controller_id='probe'),env))['actor_session_id']
    frame=dict(actor_uuid=actor['actor_uuid'],actor_session_id=lease,move=dict(world_dx=1,world_dz=0))
    heartbeat=Heartbeat(world,env,[dict(actor_uuid=actor['actor_uuid'],actor_session_id=lease)])
    try:
        assert (await call('SetConfig',dict(mode='PLAY'),env))['code']=='OK'
        assert (await call('Act',dict(frame=frame,duration_ticks=1000),env))['code']=='OK'
        proxy.paused=True;started=time.monotonic();before=other.world['tick']
        for _ in range(10):
            await asyncio.to_thread(other.step,1);await asyncio.sleep(.8)
        listing=await asyncio.to_thread(client.worlds)
        stalled=next(w for w in listing if w['world_uuid']==world['world_uuid'])
        assert not stalled['connected'] and not stalled['ready'],stalled
        assert other.world['tick']==before+10 and proxy.dropped>0
        outage=time.monotonic()-started;proxy.paused=False
        restored=await asyncio.to_thread(client.wait_world,world['world_uuid'],world['incarnation'],45)
        world.update(restored)
        assert restored['mode']=='FROZEN' and all(not a.get('actor_session_id') for a in restored['actors'])
        tick=restored['tick'];await asyncio.sleep(1.2)
        assert (await call('Observe'))['observation']['tick']==tick
        rejected=await call('Step',dict(expected_tick=tick,n_ticks=1,actions=[frame]),env)
        assert rejected['code']=='CONTROL_CONFLICT',rejected
        acquired=await call('AcquireEnvironment',dict(job_id='recovered',mode='TRAINING'))
        env=acquired['env_session_id']
        assert (await call('Step',dict(expected_tick=tick,n_ticks=1,actions=[]),env))['actual_ticks']==1
        assert (await call('ReleaseEnvironment',dict(mode='FROZEN'),env))['code']=='OK'
        return dict(status='PASS',outage_seconds=outage,other_world_steps=10,paused_tick=tick,
                    dropped_bytes=proxy.dropped,world_uuid=world['world_uuid'])
    finally:heartbeat.close()
