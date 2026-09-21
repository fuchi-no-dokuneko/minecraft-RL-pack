import json,time
from pathlib import Path
from uuid import uuid4
from flight_probe import FlightProbe
from boat_state import equal

t=FlightProbe('a','gliding-trace');out={'cycles':[]}


def reject():
    before=t.actor('human_r');tick=t.world['tick']
    t.step(1,[t.use('start_gliding')],code='ACTION_UNSUPPORTED')
    t.call('Observe');assert t.world['tick']==tick and t.actor('human_r')==before


try:
    for mode in ('FROZEN','SPRINT','SPRINT'):
        t.setup(mode);assert not t.actor('human_r')['body']['can_glide'];reject();t.jump()
        assert t.actor('human_r')['body']['can_glide']
        key=str(uuid4());args=dict(expected_tick=t.world['tick'],n_ticks=1,actions=[t.use('start_gliding')])
        first=t.call('Step',args,request_id=key)
        for _ in range(2):assert t.call('Step',args,request_id=key)==first
        assert t.actor('human_r')['body']['gliding'];reject()
        before=t.selected();tick=t.world['tick'];time.sleep(.5);t.call('Observe')
        assert t.selected()==before and t.world['tick']==tick
        rows=[before]
        for _ in range(80):
            t.step(1);rows.append(t.selected())
            if t.actor('human_r')['body']['on_ground']:break
        assert t.actor('human_r')['body']['on_ground'] and not t.actor('human_r')['body']['gliding']
        assert any(abs(r['position'][2]-rows[0]['position'][2])>.2 for r in rows)
        events=[e for e in t.events() if e['event_type']=='PLAYER_INTERACT' and e['payload'].get('request_id')==key]
        assert len(events)==1
        out['cycles'].append(dict(mode=mode,rows=rows,event=events[0]))
    assert all(equal(out['cycles'][0]['rows'],v['rows']) for v in out['cycles'][1:])
    for args in (dict(equipped=False),dict(damage=431)):
        t.setup(**args);t.jump();assert not t.actor('human_r')['body']['can_glide'];reject()
    t.setup();t.jump();t.step(1,[t.use('start_gliding')]);assert t.actor('human_r')['body']['gliding']
    t.call('Reset');assert not t.actor('human_r')['body']['gliding'] and t.actor('human_r')['inventory']==[]
    out['status']='PASS';print('NATIVE_ELYTRA_GLIDE_PHYSICS_FREEZE_REPLAY_EQUIPMENT_RETRY_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:Path('fan-out/gliding-result.json').write_text(json.dumps(out,indent=2));t.close()
