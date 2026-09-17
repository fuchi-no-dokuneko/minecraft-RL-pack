import json
from pathlib import Path
from checkpoint_probe import CheckpointProbe,save
from mc_platform.instances import InstanceManager
from mc_contracts.process import owned

t=CheckpointProbe('b','checkpoint-crash-prepare')
try:
    # The clean-restart case established this durable gameplay baseline.
    t.call('Reset');assert len(t.world['actors'])==4
    old=t.acquire('human_r')
    t.step(7,[dict(old,move=dict(world_dx=1,world_dz=0,jump=False,sprint=False,sneak=False))])
    t.call('ReplaceMaterials',dict(mapping={'minecraft:stone_bricks':'minecraft:oak_planks'}))
    before=t.capture();save('checkpoint-crash-before',before)
    t.heartbeat.close();t.client.close()
    process=owned(Path('02-minecraft-runtime/data/b/instance.json'))
    assert process is not None
    process.kill();process.wait(10)
    manager=InstanceManager(Path.cwd());manager.start('b',25566,'control')
    t=CheckpointProbe('b','checkpoint-crash-restored')
    after=t.capture();save('checkpoint-crash-after',after)
    a,b=before['world'],after['world']
    assert b['load_kind']=='UNCLEAN_RESET' and b['tick']==0 and b['mode']=='FROZEN'
    assert b['world_uuid']==a['world_uuid'] and b['incarnation']==a['incarnation']+1
    assert b['episode_id']!=a['episode_id']
    assert not t.actor('human_r')['inventory']
    assert t.actor('human_r')['skills']['soul_balance']==20
    assert {r['state']['block_id'] for r in after['blocks']}=={'minecraft:stone_bricks'}
    t.step(1,[old],code='CONTROL_CONFLICT')
    t.step(1);assert t.world['tick']==1
    save('checkpoint-crash-result',dict(status='PASS',before_tick=a['tick'],after_tick=b['tick'],
        load_kind=b['load_kind'],durable_baseline=True,old_lease_rejected=True))
    print('NATIVE_CRASH_DURABLE_BASELINE_RESET_PASS',flush=True)
finally:t.close()
