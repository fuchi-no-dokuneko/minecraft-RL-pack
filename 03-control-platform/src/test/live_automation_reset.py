import argparse
from pathlib import Path
from mc_platform.instances import InstanceManager
from automation_process import AutomationProcess

parser=argparse.ArgumentParser()
parser.add_argument('--reload',action='store_true')
args=parser.parse_args()
root=Path.cwd();manager=InstanceManager(root);previous=manager.status('b')
folder=root/'fan-out'/('automation-reload' if args.reload else 'automation-reset')
folder.mkdir(exist_ok=True);probe=None
manager.stop('b')
try:
    probe=AutomationProcess(folder)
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
    print('NATIVE_AUTOMATED_CONTAINER_AND_SCHEDULE_RESET_PASS',flush=True)
finally:
    if probe is not None:probe.close()
    if previous.get('running'):
        state=manager.start('b',25566,previous.get('composition','full'))
        print('B_RESTORED',state['incarnation'],flush=True)
