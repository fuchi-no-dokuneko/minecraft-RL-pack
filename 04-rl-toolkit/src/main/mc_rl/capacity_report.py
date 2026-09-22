import numpy as np
from .capacity_memory import memory_report
from .gpu_report import gpu_report
from .capacity_frames import stages
from .capacity_processes import process_memory
from .capacity_learning import qualifies


def report(config,workers,resources):
    warm=config['warmup_seconds'];duration=config['measurement_seconds']
    measured=[row for row in resources if row['at']>=warm]
    worlds=[]
    for worker in workers:
        steps=[r for r in worker['rows'] if r['kind']=='step' and r['phase']=='measure']
        elapsed=max(duration,worker.get('elapsed',warm)-warm)
        times=[s['duration_ms'] for s in steps];rate=len(steps)/elapsed
        p95=float(np.percentile(times,95)) if times else None
        resets=[r['duration_ms'] for r in worker['rows'] if r['kind']=='reset' and r['at']>=warm]
        detail=stages(steps)
        worlds.append(dict(world_uuid=worker['world_uuid'],model=worker.get('model'),model_workload_pass=qualifies(config,worker.get('model')),valid_transitions=len(steps),seconds=elapsed,
            transitions_per_second=rate,step_p50_ms=float(np.median(times)) if times else None,step_p95_ms=p95,
            simulation_p95_ms=float(np.percentile([s['simulation_ms'] for s in steps],95)) if steps else None,
            resets=len(resets),reset_p95_ms=float(np.percentile(resets,95)) if resets else None,
            error=worker.get('error') or next((r['error'] for r in worker['rows'] if r['kind']=='cleanup_error'),None),throughput_pass=rate>=config['minimum_transitions_per_second'],
            latency_pass=p95 is not None and p95<=config['maximum_step_p95_ms'],
            frame_consistency_pass=detail['frame_identity_errors']==0 and (config['observation']!='rgb' or detail['rgb_frames']==len(steps)),**detail))
    memory,memory_pass=memory_report(config,resources)
    passed=all(w['throughput_pass'] and w['latency_pass'] and w['frame_consistency_pass'] and w['model_workload_pass'] and not w['error'] for w in worlds)
    passed &= memory_pass
    full=warm>=300 and duration>=1800
    completed=all(w.get('elapsed',0)>=warm+duration for w in workers)
    return dict(qualification=('MEASURED' if completed else 'INCOMPLETE') if full else 'SMOKE_ONLY',
        engineering_thresholds=('PASS' if passed and completed else 'FAIL') if full else 'NOT_EVALUATED',worlds=worlds,**memory,
        cpu_p95_percent=float(np.percentile([r['cpu_percent'] for r in measured],95)) if measured else None,gpu=gpu_report(measured),
        process_memory=process_memory(config,resources),
        gaps=['worldlink residual combines transport and encoding','Python replay metadata is included in sampler RSS']+
            (['no model inference or replay buffer in this workload'] if config['model']=='none' else []))
