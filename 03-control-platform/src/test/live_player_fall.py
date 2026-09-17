import json,time
from pathlib import Path
from gameplay_probe import GameplayProbe
from fall_fixture import reset,open_door
from boat_state import equal

t=GameplayProbe('b','player-fall-trace');cycles=[]
try:
    for mode in ('FROZEN','SPRINT','SPRINT'):
        frame=reset(t,mode);rows=[];landings=[]
        for species,x in [('human_s',3),('human_r',0)]:
            assert t.actor(species)['position'][1]==64
            before=len(t.events());open_door(t,frame,x)
            for _ in range(25):
                a=t.actor(species);rows.append(dict(tick=t.world['tick'],species=species,
                    actor={k:a[k] for k in ('position','velocity','body','health','simulation_updates')}))
                if a['position'][1]==59:break
                t.step(1)
            a=t.actor(species);assert a['position'][1]==59,a
            events=[e for e in t.events()[before:] if e['event_type']=='DAMAGE' and e['payload']['actor_uuid']==a['actor_uuid']]
            assert len(events)==1 and events[0]['payload']['damage']==2 and events[0]['payload']['damage_type']=='fall',(species,events,a)
            landings.append(dict(species=species,tick=t.world['tick'],health=a['health'],events=events))
            state=a;tick=t.world['tick'];time.sleep(.4);t.call('Observe')
            assert t.world['tick']==tick and t.actor(species)==state
        cycles.append(dict(mode=mode,rows=rows,landings=landings));t.release_actors()
    assert equal(cycles[0]['rows'],cycles[1]['rows']) and equal(cycles[0]['rows'],cycles[2]['rows'])
    result=dict(status='PASS',world_uuid=t.world['world_uuid'],cycles=cycles)
    print('NATIVE_HUMAN_R_S_FIVE_BLOCK_FALL_DAMAGE_FREEZE_REPLAY_PASS',flush=True)
except Exception as error:
    result=dict(status='FAIL',error=repr(error),cycles=cycles);raise
finally:
    Path('fan-out/player-fall-result.json').write_text(json.dumps(result,indent=2));t.close()
