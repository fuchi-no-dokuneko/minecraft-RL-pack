import json
from pathlib import Path
from live_session import LiveWorld

t=LiveWorld('a','acceptance-purchase-trace');out={}
try:
    t.call('Reset',dict(scene='gameplay',seed=11,actors=[
        dict(key='buyer',species='human_r',x=5.5,z=-12.5,souls=40)]))
    frame=t.acquire('human_r');before=t.world.copy();rows=[]
    for amount,bucket in [(15,'iron'),(25,'diamond')]:
        t.step(1,[dict(frame,operation=dict(action_type='purchase',args=dict(
            block_pos=[5,64,-10],soul_amount=amount)))])
        event=t.world['transactions'][-1]['payload']
        assert event['bucket_id']==bucket and event['resource_delta']==-amount
        assert event['item_delta']['count']==1
        rows.append(event)
    actor=t.actor('human_r')
    assert actor['skills']['soul_balance']==0 and len(actor['inventory'])==2
    assert len({r['transaction_id'] for r in rows})==2
    out.update(status='PASS',before=before,after=t.world,transactions=rows)
    print('G11_NATIVE_PURCHASE_FORTY_SOULS_TWO_BUCKETS_PASS')
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:t.close();Path('fan-out/acceptance-purchase-result.json').write_text(json.dumps(out,indent=2))
