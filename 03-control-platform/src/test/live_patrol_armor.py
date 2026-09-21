import json
from pathlib import Path
from live_session import LiveWorld

t=LiveWorld('b','patrol-armor-trace');rows=[];out={}
try:
    for species in ('human_r','human_s'):
        blocks=[dict(x=0,y=64,z=-12,block='minecraft:dispenser',properties=dict(facing='south'),
            items=[dict(slot=0,stack=dict(item_id='minecraft:iron_chestplate',count=1))]),
            dict(x=1,y=64,z=-12,block='minecraft:redstone_block')]
        t.call('Reset',dict(scene='gameplay',actors=[
            dict(key='attacker',species='human_r',x=2.5,z=-10.5),
            dict(key='wearer',species=species,x=.5,z=-10.5)],config=dict(scene_blocks=blocks)))
        frame=t.acquire('human_r');target=t.world['actors'][1]['actor_uuid'];t.step(61)
        wearer=next(a for a in t.world['actors'] if a['actor_uuid']==target)
        assert wearer['armor']==6 and wearer['health']==20,wearer
        armor=next(i for i in wearer['inventory'] if i['stack']['item_id']=='minecraft:iron_chestplate')
        result=t.step(1,[dict(frame,operation=dict(action_type='attack',args=dict(target_actor_uuid=target)))])
        hits=[e for e in t.call('GetEvents')['events'] if e['event_type']=='DAMAGE' and e['payload']['actor_uuid']==target]
        assert len(hits)==1 and 0<hits[0]['payload']['damage']<1,hits
        rows.append(dict(species=species,armor=armor,before=wearer,result=result,hit=hits[0]))
        t.release_actors()
    assert rows[0]['hit']['payload']['damage']==rows[1]['hit']['payload']['damage']
    out=dict(status='PASS',cases=rows)
    print('NATIVE_DISPENSER_HUMAN_R_S_ARMOR_DAMAGE_PARITY_PASS')
except Exception as error:out.update(status='FAIL',error=repr(error),cases=rows);raise
finally:
    t.close();Path('fan-out/patrol-armor-result.json').write_text(json.dumps(out,indent=2))
