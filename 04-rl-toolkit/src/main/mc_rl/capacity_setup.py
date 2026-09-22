import json
import math
import os
from pathlib import Path
import yaml
from mc_contracts.client import Client


def setup(root,args):
    config=yaml.safe_load((root/'04-rl-toolkit/config/content-config/capacity.yaml').read_text())
    if args.warmup is not None:config['warmup_seconds']=args.warmup
    if args.duration is not None:config['measurement_seconds']=args.duration
    config['observation']=args.observation
    config.update(model=args.model,buffer_size=args.buffer_size,replay_buffer='tagged_sb3' if args.model=='dqn' else 'none')
    config['rgb_encoder']=args.rgb_encoder if args.observation=='rgb' else None
    config['torch_threads']=args.torch_threads
    if args.observation=='rgb':
        config.update(minimum_transitions_per_second=5,maximum_step_p95_ms=200,
            render_contexts=['train-'+name for name in args.world])
        from mc_contracts.process import context_id
        for context in config['render_contexts']:context_id(context)
    valid=all(math.isfinite(config[k]) for k in ('warmup_seconds','measurement_seconds'))
    valid &= config['warmup_seconds']>=0 and config['measurement_seconds']>0
    valid &= 1<=len(args.world)<=2 and len(set(args.world))==len(args.world)
    valid &= (config['step_ticks'],config['action'])==(10,0) and args.buffer_size>=64
    valid &= 1<=args.torch_threads<=os.cpu_count()
    if not valid:raise ValueError('Requires 1–2 distinct worlds, finite times, Step10 and buffer>=64')
    instances=[dict(json.loads((root/f'02-minecraft-runtime/data/{name}/instance.json').read_text()),name=name) for name in args.world]
    client=Client()
    try:registered=[dict(world_uuid=w['world_uuid'],incarnation=w['incarnation'],composition=w['composition']) for w in client.worlds() if w['connected']]
    finally:client.close()
    cpu=next(line.split(':',1)[1].strip() for line in Path('/proc/cpuinfo').read_text().splitlines() if line.startswith('model name'))
    config.update(cpu_model=cpu,logical_cpus=os.cpu_count(),registered_worlds=registered,
        sampled_worlds=[i['world_uuid'] for i in instances],inference='CPU DQN greedy' if args.model=='dqn' else 'not used',
        replay=config['replay_buffer'],learning='one batch64 per4 transitions after1000' if args.model=='dqn' else 'not used')
    return config,instances
