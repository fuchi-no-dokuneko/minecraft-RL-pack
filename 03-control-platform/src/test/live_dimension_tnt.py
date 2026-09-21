import argparse,json
from pathlib import Path
from portal_fixture import PortalWorld
from dimension_tnt_case import prepare,entities

p=argparse.ArgumentParser();p.add_argument('--output',default='fan-out/dimension-tnt-result.json')
args=p.parse_args();t=PortalWorld('a','dimension-tnt-trace');out={}
try:
    frame=prepare(t);actor=t.actor('human_r');shots=t.world['tnt_projectiles']
    out.update(actor=actor,shots=shots,events=t.events(),
        nether=entities(t,'minecraft:the_nether',actor['position']),
        overworld=entities(t,'minecraft:overworld',actor['position']))
    assert len(shots)==1 and len(out['nether'])==1 and not out['overworld'],out['shots']
    shot=shots[0];assert shot['dimension_id']=='minecraft:the_nether'
    assert abs(shot['travelled']-.1)<1e-6
    t.step(30);out['events_after']=t.events()
    hit=[e for e in out['events_after'] if e['event_type']=='TNT_HIT']
    assert len(hit)==1 and hit[0]['payload']['dimension_id']=='minecraft:the_nether'
    assert hit[0]['payload']['entity_uuid']==shot['entity_uuid']
    assert hit[0]['payload']['hit_kind']=='BLOCK' and not t.world['tnt_projectiles']
    out.update(status='PASS',world=t.world.copy());print('NATIVE_NETHER_TNT_FLIGHT_HIT_PASS')
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:
    t.close();Path(args.output).write_text(json.dumps(out,indent=2))
