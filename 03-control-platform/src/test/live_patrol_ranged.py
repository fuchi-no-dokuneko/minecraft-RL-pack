import json,sys
from pathlib import Path
from patrol_ranged_fixture import RangedPatrol

mode=sys.argv[1] if len(sys.argv)>1 else "SPRINT"
out=dict(cases=[],mode=mode)
try:
    for weapon in ('bow','crossbow'):
        t=RangedPatrol('b','patrol-'+weapon+'-trace');case=dict(weapon=weapon);out['cases'].append(case)
        try:
            t.prepare(weapon);t.call('SetConfig',dict(mode=mode));s=t.actor('human_s');target=t.actor('witch_r')
            states=[];launches=[];damage=[]
            for _ in range(20):
                t.step(10);s=t.actor('human_s');target=t.actor('witch_r')
                states.append(dict(tick=t.world['tick'],human=s,target=target))
                events=t.events()
                launches=[e for e in events if e['event_type']=='PROJECTILE_LAUNCHED'
                    and e['payload'].get('source_actor_uuid')==s['actor_uuid']]
                damage=[e for e in events if e['event_type']=='DAMAGE'
                    and e['payload'].get('source_actor_uuid')==s['actor_uuid']
                    and e['payload'].get('damage_type')=='arrow']
                if launches and damage:break
            case.update(states=states,launches=launches,damage=damage)
            assert launches and damage,'Human S never fired its equipped '+weapon
            assert all(e['payload']['weapon_snapshot']['item_id']=='minecraft:'+weapon for e in launches+damage)
            assert target['health']<200 and s['health']==20
            remaining=sum(i['stack']['count'] for i in s['inventory'] if i['stack']['item_id']=='minecraft:arrow')
            assert remaining==8-len(launches) and not any(e['event_type']=='TNT_FIRED' for e in events)
            case.update(status='PASS',remaining_arrows=remaining)
        finally:t.close()
    out['status']='PASS';print('HUMAN_S_NATIVE_BOW_CROSSBOW_AMMO_DAMAGE_PASS',flush=True)
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:Path('fan-out/patrol-ranged-'+mode.lower()+'-result.json').write_text(json.dumps(out,indent=2))
