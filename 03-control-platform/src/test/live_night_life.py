import json
from pathlib import Path
from gameplay_probe import GameplayProbe
from night_source_fixture import run

t=GameplayProbe('b','night-life-trace');path=Path('fan-out/night-life-result.json');result={}
try:
    result=run(t,1,health=5,armor=1)
    for field in ('spawned','revived'):
        a=result[field]
        assert a['health']==a['max_health']==25,a
        assert a['attributes']['max_health']['base']==20
        assert a['attributes']['armor']['value']==a['attributes']['armor']['base']+1
        assert a['attributes']['night_damage_add']==1
    assert result['spawned']['life_index']==1 and result['revived']['life_index']==2
    assert t.world['day_cycle']['night_stage']==1
    result['status']='PASS';print('NATIVE_NIGHT_NEWBORN_REVIVED_HEALTH_ARMOR_PASS',flush=True)
except Exception as error:result.update(status='FAIL',error=repr(error));raise
finally:path.write_text(json.dumps(result,indent=2));t.close()
