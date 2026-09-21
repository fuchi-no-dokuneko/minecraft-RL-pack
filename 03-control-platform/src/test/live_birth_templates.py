import json
from pathlib import Path
from birth_template_case import BirthProbe,setup,birth,progress,earned,TABLE

t=BirthProbe('a','birth-template-trace');path=Path('fan-out/birth-template-result.json')
result={'births':[],'independence':[]};ids=set()
try:
    for index in range(100):
        kind='human_r' if index<50 else 'human_s';reference=setup(t,kind,11+index)
        frame=t.acquire('human_r') if not t.leases else t.leases[0]
        child,transaction,reply=birth(t,frame,reference)
        assert child['actor_uuid'] not in ids;ids.add(child['actor_uuid'])
        assert t.world['actors'][0]['skills']['soul_balance']==10
        result['births'].append(dict(episode_id=t.world['episode_id'],kind=kind,child=child,
            transaction=transaction,actual_ticks=reply['actual_ticks']))
        if index in (0,50):
            t.item(frame,TABLE)
            assert t.query(frame['actor_uuid'],'minecraft:story/root')['done']
            completed=progress(t,child['actor_uuid'])
            reference_progress=progress(t,reference['actor_uuid'])
            assert earned(completed)==earned(reference_progress)
            assert not t.query(child['actor_uuid'],'minecraft:story/root')['done']
            other,txn,_=birth(t,frame,reference)
            assert other['actor_uuid']!=child['actor_uuid']
            assert t.world['actors'][0]['skills']['soul_balance']==0
            assert not t.query(other['actor_uuid'],'minecraft:story/root')['done']
            result['independence'].append(dict(kind=kind,first=child['actor_uuid'],second_uuid=other['actor_uuid'],
                first_progress=completed,reference_progress=reference_progress,second_transaction=txn))
        if (index+1)%10==0:print('BIRTH_TEMPLATE',index+1,'PASS',flush=True)
    result.update(status='PASS',world_uuid=t.world['world_uuid'],incarnation=t.world['incarnation'],unique_primary_births=len(ids))
    print('NATIVE_BIRTH_100_PLAYER_TEMPLATES_INDEPENDENT_INVENTORY_ADVANCEMENTS_PASS',flush=True)
except Exception as error:result.update(status='FAIL',error=repr(error));raise
finally:path.write_text(json.dumps(result,indent=2));t.close()
