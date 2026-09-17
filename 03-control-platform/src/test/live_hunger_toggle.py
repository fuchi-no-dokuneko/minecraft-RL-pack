import json
from pathlib import Path
from live_session import LiveWorld

t=LiveWorld('b','hunger-toggle-trace');path=Path('fan-out/hunger-toggle-result.json');rows=[]
def record(phase):
    row=dict(phase=phase,tick=t.world['tick'],actors=[{k:a[k] for k in ('species','food','saturation','exhaustion','health','position','simulation_updates')} for a in t.world['actors']])
    rows.append(row);return row
try:
    t.call('Reset',dict(scene='gameplay',actors=[dict(key=s,species=s,x=-5,z=z) for s,z in [('human_r',-13.5),('human_s',-10.5)]],config=dict(hunger_enabled=True,day_minutes=600)))
    f=t.acquire('human_r');s=t.actor('human_s')
    t.call('SetConfig',dict(mode='SPRINT'))
    t.step(1,[dict(f,operation=dict(action_type='set_patrol',args=dict(human_s_uuid=s['actor_uuid'],
        waypoints=[dict(x=x,y=64,z=-10.5) for x in (-5,5)],dwell_ticks=0,loop=True)))])
    for enabled,ticks in ((True,500),(False,1000),(True,1000)):
        before=t.world['tick'];change=t.call('SetConfig',dict(hunger_enabled=enabled))
        assert change['applied_tick']==before,change
        start=record('enabled' if enabled else 'disabled')
        if not enabled:assert all(a['food']==20 and a['exhaustion']==0 for a in start['actors'])
        for i in range(ticks//10):
            east=i%4<2
            t.step(10,[dict(f,look=dict(yaw=270 if east else 90,pitch=0),move=dict(world_dx=1 if east else -1,world_dz=0,jump=True,sprint=True))])
            row=record('enabled' if enabled else 'disabled')
            if not enabled:assert all(a['food']==20 and a['exhaustion']==0 and a['health']==20 for a in row['actors']),row
        assert t.world['tick']==before+ticks
        if enabled:
            assert any(r['actors'][0]['exhaustion']>0 for r in rows if before<r['tick']<=before+ticks)
            assert t.actor('human_r')['saturation']<start['actors'][0]['saturation'] or t.actor('human_r')['food']<20
    disabled=[r for r in rows if r['phase']=='disabled']
    for index in (0,1):assert len({tuple(r['actors'][index]['position']) for r in disabled})>20
    t.call('Reset');assert t.world['effective_config']['hunger_enabled'] and t.world['tick']==0
    assert all(a['food']==20 and a['exhaustion']==0 for a in t.world['actors'])
    path.write_text(json.dumps(dict(status='PASS',world_uuid=t.world['world_uuid'],rows=rows,reset=record('reset')),indent=2))
    print('HUMAN_R_S_HUNGER_1000_TICKS_TOGGLE_RESET_PASS',flush=True)
except Exception as error:
    path.write_text(json.dumps(dict(status='FAIL',error=repr(error),rows=rows),indent=2));raise
finally:t.close()
