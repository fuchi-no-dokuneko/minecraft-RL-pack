import json
from pathlib import Path
from gameplay_probe import GameplayProbe
from reset_probe import ResetProbe
from clock_schedule_cases import parity,long_nights

class ClockProbe(GameplayProbe):call=ResetProbe.call

t=ClockProbe('a','clock-schedule-trace');result={};path=Path('fan-out/clock-schedule-result.json')
try:
    result['play']=parity(t,'PLAY');result['sprint']=parity(t,'SPRINT')
    assert result['play']['events']==result['sprint']['events'],'CLOCK_EVENT_DIFFERENCE'
    print('PLAY_SPRINT_CLOCK_REFILL_REVIVE_PARITY_PASS',flush=True)
    result['invalid']=[];before=t.world.copy()
    for config in (dict(night_minutes=[]),dict(day_minutes=-1),dict(night_minutes=[-1]),
                   dict(refill_minutes=.0001),dict(night_minutes=[.0001]),dict(day_minutes=.0001)):
        reply=t.call('Reset',dict(config=config),code='CONFIG_INVALID')
        assert reply['actual_ticks']==0 and t.world['tick']==before['tick'] and t.world['episode_id']==before['episode_id']
        result['invalid'].append(dict(config=config,result=reply))
    result['long_nights']=long_nights(t)
    result.update(status='PASS',world_uuid=t.world['world_uuid'],incarnation=t.world['incarnation'])
    print('NATIVE_CLOCK_FOUR_NIGHTS_CONFIGURATION_AND_PARITY_PASS',flush=True)
except Exception as error:result.update(status='FAIL',error=repr(error));raise
finally:path.write_text(json.dumps(result,indent=2));t.close()
