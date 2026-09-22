import argparse
from pathlib import Path
from mc_platform.instances import InstanceManager
from automation_process import AutomationProcess

parser=argparse.ArgumentParser()
parser.add_argument('--reload',action='store_true')
parser.add_argument('--events',action='store_true')
args=parser.parse_args()
root=Path.cwd();manager=InstanceManager(root);previous=manager.status('b')
label=('automation-events' if args.events else 'automation')+('-reload' if args.reload else '-reset')
folder=root/'fan-out'/label
folder.mkdir(exist_ok=True);probe=None
manager.stop('b')
try:
    probe=AutomationProcess(folder,properties=['-Dmc.probe.automation.events=true'] if args.events else [])
    if args.reload:
        dirty=probe.wait(probe.start('save'))
        assert dirty['before']['containers']!=dirty['dirty']['containers'],'NO_NATIVE_CONTAINER_MUTATION'
        print('NATIVE_DIRTY_CHECKPOINT_SAVING',flush=True)
        probe.close()
        result=probe.wait(probe.start('resume'))
        assert result.get('unloaded_before_reset'),'FIXTURE_CHUNK_ALREADY_LOADED'
    else:
        result=probe.wait(probe.start('immediate'))
    assert result['before']['containers']!=result['dirty']['containers'],'NO_NATIVE_CONTAINER_MUTATION'
    assert result['status']=='PASS',result
    if args.events:
        before=result['before']['piston'];dirty=result['dirty']['piston']
        assert not before['extended'] and len(before['events'])==1
        assert dirty['extended'] and not dirty['events']
        assert result['after']['piston']==before
        rows=result['before']['piston_snapshot']
        assert len(rows)==1 and rows[0]['source']=='block_event'
        assert rows[0]['position']==[10,70,10] and rows[0]['event_type']==0 and rows[0]['event_data']==5
        assert result['after']['piston_snapshot']==rows and not result['dirty']['piston_snapshot']
    print('NATIVE_AUTOMATED_CONTAINER_AND_SCHEDULE_RESET_PASS',flush=True)
finally:
    if probe is not None:probe.close()
    if previous.get('running'):
        state=manager.start('b',25566,previous.get('composition','full'))
        print('B_RESTORED',state['incarnation'],flush=True)
