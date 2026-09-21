import json
from pathlib import Path
from damage_probe import DamageProbe
from checkpoint_probe import CheckpointProbe
from fire_weapon_cases import setup,check

class FireProbe(DamageProbe):restart=CheckpointProbe.restart

t=FireProbe('b','fire-reload-before');out={}

def burning():
    region=dict(dimension_id='minecraft:overworld',xmin=-4,ymin=63,zmin=-16,xmax=5,ymax=70,zmax=-8)
    rows=t.call('GetRegionSnapshot',dict(region=region,fields=['living_entities']))['records']
    return next(r['nbt'] for r in rows if r.get('actor',{}).get('actor_uuid')==target['actor_uuid'])

try:
    frame,target,weapon=setup(t);t.step(15)
    before=burning();assert before['Fire']>0 and 'mc_fire_evidence' in before,before
    identity=t.world.copy();t=t.restart('fire-reload-after')
    after=burning()
    assert t.world['episode_id']==identity['episode_id'] and t.world['tick']==identity['tick']
    assert (after['Fire'],after['mc_fire_evidence'])==(before['Fire'],before['mc_fire_evidence'])
    t.acquire('human_r');t.acquire();t.call('SetConfig',dict(mode='SPRINT'));t.step(60)
    result=check(t,frame,target,weapon)
    assert any(e['tick']>identity['tick'] for e in result['burns'])
    t.call('Reset');reset=burning()
    assert reset['Fire']<=0 and 'mc_fire_evidence' not in reset
    out.update(status='PASS',before=before,after=after,result=result,reset=reset)
    print('NATIVE_BURN_SOURCE_NBT_RELOAD_RESET_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:Path('fan-out/fire-reload-result.json').write_text(json.dumps(out,indent=2));t.close()
