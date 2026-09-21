import argparse,json,time
from pathlib import Path
from checkpoint_probe import CheckpointProbe
from reset_probe import ResetProbe
from reset_baseline_case import setup,capture,dirty

class BaselineProbe(CheckpointProbe):
    call=ResetProbe.call

args=argparse.ArgumentParser();args.add_argument('--cycles',type=int,default=100)
args.add_argument('--rebuilds',type=int,default=3)
args.add_argument('--label',default='reset-baseline');args=args.parse_args()
t=BaselineProbe('b',args.label+'-trace');result={};path=Path('fan-out/'+args.label+'-result.json')
try:
    setup(t);baseline=capture(t);result['baseline']=baseline;result['cycles']=[]
    for mode,count in [('runtime',args.cycles),('rebuild',args.rebuilds)]:
        for index in range(count):
            dirty(t);old=t.world.copy();start=time.perf_counter()
            if mode=='rebuild':t=t.restart(args.label+'-rebuild-'+str(index))
            t.call('Reset');actual=capture(t)
            if actual!=baseline:
                Path('fan-out/'+args.label+'-difference.json').write_text(json.dumps(dict(
                    mode=mode,index=index,baseline=baseline,actual=actual),indent=2))
                raise AssertionError((mode,index,'BASELINE_DIFFERS'))
            assert t.world['episode_id']!=old['episode_id'] and t.world['tick']==0
            assert t.world['incarnation']==old['incarnation']+(mode=='rebuild')
            result['cycles'].append(dict(mode=mode,index=index,episode_id=t.world['episode_id'],
                incarnation=t.world['incarnation'],seconds=time.perf_counter()-start))
            path.write_text(json.dumps(result,indent=2))
            print(mode,index+1,'PASS',flush=True)
    result.update(status='PASS',world_uuid=t.world['world_uuid'])
except Exception as error:result.update(status='FAIL',error=repr(error));raise
finally:path.write_text(json.dumps(result,indent=2));t.close()
