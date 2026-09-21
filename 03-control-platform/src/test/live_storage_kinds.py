import json,shutil
from pathlib import Path
from mc_platform.instances import InstanceManager
from mc_platform.prepare import prepare
from mc_contracts.client import Client
from storage_kind_cases import before,after

root=Path.cwd();manager=InstanceManager(root);prior=manager.status('a')
folder=root/'fan-out/storage-kinds';folder.mkdir(exist_ok=True)
client=Client();report={}


def observe_b():
    state=manager.status('b');world=client.wait_world(state['world_uuid'],state['incarnation'],180)
    result=client.call(world,'Observe');assert result['code']=='OK',result
    return result['observation']


try:
    baseline=observe_b();manager.stop('a')
    run=prepare(root,'storage-probe',25565)
    shutil.copy2(root/'02-minecraft-runtime/build/libs/minecraft-runtime-dev-probe.jar',run/'mods/probe.jar')
    (run/'storage-probe.enabled').write_text('Native registered-item storage acceptance\n')
    started=manager.start('storage-probe',25565,'control')
    report['starts']=[started];print('STORAGE_PROBE_STARTED',started,flush=True)
    client.wait_world(started['world_uuid'],started['incarnation'],180)
    ids=json.loads((run/'storage-items.json').read_text())
    assert len(ids)==len(set(ids))==10000
    shutil.copy2(run/'storage-items.json',folder/'registered-items.json')
    initial,report['before']=before(ids)
    manager.stop('storage-probe')
    restarted=manager.start('storage-probe',25565,'control');report['starts'].append(restarted)
    report['after']=after(initial,report['before'])
    current=observe_b()
    for key in ('world_uuid','incarnation','episode_id','tick','actors'):
        assert current[key]==baseline[key],key
    report.update(status='PASS',registered_item_ids=len(ids),concurrent_world_limit=2,
        unaffected_world={k:current[k] for k in ('world_uuid','incarnation','episode_id','tick')})
    print('NATIVE_STORAGE_10000_REGISTERED_IDS_RACE_RELOAD_RESET_PASS',flush=True)
except Exception as error:report.update(status='FAIL',error=repr(error));raise
finally:
    manager.stop('storage-probe')
    if prior.get('running'):report['restored_a']=manager.start('a',prior['port'],prior['composition'])
    source=root/'02-minecraft-runtime/data/storage-probe/console.log'
    if source.exists():shutil.copy2(source,folder/'console.log')
    (folder/'result.json').write_text(json.dumps(report,indent=2));client.close()
