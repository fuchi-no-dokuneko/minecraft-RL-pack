import argparse,json
from pathlib import Path
from checkpoint_probe import CheckpointProbe
from reset_probe import ResetProbe
from mc_platform.instances import InstanceManager
from c4_fixture import setup,baseline
from c4_dirty import dirty


class C4World(CheckpointProbe):
    call=ResetProbe.call


p=argparse.ArgumentParser();p.add_argument('--cycles',type=int,default=100)
p.add_argument('--rebuilds',type=int,default=1);p.add_argument('--label',default='c4-reset');args=p.parse_args()
t=C4World('a',args.label+'-trace');out={};target=Path('fan-out/'+args.label+'-result.json')
try:
    setup(t);expected=baseline(t);out['baseline']=expected;out['cycles']=[]
    for mode,count in [('runtime',args.cycles),('rebuild',args.rebuilds)]:
        for i in range(count):
            changed=dirty(t)
            if i==0:out[mode+'_dirty']=changed
            if mode=='rebuild':
                t.heartbeat.close();t.client.close();manager=InstanceManager(Path.cwd())
                previous=manager.status('a');manager.stop('a')
                manager.start('a',25565,previous.get('composition','control'),settings=previous.get('settings'))
                t=C4World('a',args.label+'-rebuild-'+str(i))
            t.call('Reset');actual=baseline(t)
            if expected!=actual:
                out['difference']=dict(expected=expected,actual=actual)
                raise AssertionError((mode,i,'C4_BASELINE_DIFFERS'))
            out['cycles'].append(dict(mode=mode,index=i,episode_id=t.world['episode_id'],incarnation=t.world['incarnation']))
            target.write_text(json.dumps(out,indent=2));print(mode,i+1,'PASS',flush=True)
    out['status']='PASS'
except Exception as error:out.update(status='FAIL',error=repr(error));raise
finally:target.write_text(json.dumps(out,indent=2));t.close()
