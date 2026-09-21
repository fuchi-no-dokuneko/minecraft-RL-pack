import json,time
from pathlib import Path
from uuid import uuid4
from sleep_probe import SleepProbe

t=SleepProbe('a','sleep-trace');out={'cycles':[]};path=Path('fan-out/sleep-result.json')
try:
    for mode in ('SPRINT','FROZEN'):
        initial=t.setup(mode);t.enter();entered=t.sleep_state()
        assert entered['sleeping'] and entered['bed_position']==[0,64,-11]
        assert entered['spawn_position']==[0,64,-11] and entered['spawn_dimension']=='minecraft:overworld'
        t.step(20);before=t.actor('human_r');tick=t.world['tick'];time.sleep(1);t.call('Observe')
        assert t.world['tick']==tick and t.actor('human_r')==before
        assert t.sleep_state()['sleep_ticks']==entered['sleep_ticks']+20
        key=str(uuid4());args=dict(expected_tick=t.world['tick'],n_ticks=1,actions=[t.use('wake_up')])
        first=t.call('Step',args,request_id=key)
        for _ in range(2):assert t.call('Step',args,request_id=key)==first
        left=t.sleep_state();assert not left['sleeping'] and left['spawn_position']==entered['spawn_position']
        events=[e for e in t.events() if e['event_type']=='PLAYER_INTERACT' and e['payload'].get('request_id')==key]
        assert len(events)==1
        before=t.actor('human_r');tick=t.world['tick'];t.step(1,[t.use('wake_up')],code='ACTION_UNSUPPORTED')
        t.call('Observe');assert t.world['tick']==tick and t.actor('human_r')==before
        out['cycles'].append(dict(mode=mode,entered=entered,left=left,event=events[0]))
        t.call('Reset');assert not t.sleep_state()['sleeping'] and not t.sleep_state().get('spawn_position')
    assert out['cycles'][0]['entered']==out['cycles'][1]['entered']
    assert out['cycles'][0]['left']==out['cycles'][1]['left']
    t.setup(solo=True);t.enter();start=t.world['tick'];t.step(99)
    before=t.actor('human_r');tick=t.world['tick'];time.sleep(1);t.call('Observe')
    assert t.world['tick']==tick and t.actor('human_r')==before
    t.step(1);assert not t.sleep_state()['sleeping']
    assert t.world['day_cycle']['phase']=='NIGHT' and t.world['tick']==start+100
    out['solo']=dict(before=before,after=t.actor('human_r'),day_cycle=t.world['day_cycle'])
    t.setup(night=False);t.enter();assert not t.sleep_state()['sleeping']
    t.setup();t.enter();assert t.sleep_state()['sleeping']
    t.call('Reset');assert not t.sleep_state()['sleeping'] and not t.sleep_state().get('spawn_position')
    out['reset_asleep']='PASS'
    out['status']='PASS';print('NATIVE_SLEEP_WAKE_FREEZE_QUOTA_RETRY_RESET_DAY_SCHEDULE_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:path.write_text(json.dumps(out,indent=2));t.close()
