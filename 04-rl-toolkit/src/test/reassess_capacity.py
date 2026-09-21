import json,sys
from pathlib import Path


def assess(path):
    original=json.loads((path/'result.json').read_text())
    config=json.loads((path/'configuration.json').read_text())
    worlds=original['worlds']
    gates=dict(measured=original['qualification']=='MEASURED',
        duration=config['warmup_seconds']>=300 and config['measurement_seconds']>=1800,
        throughput=bool(worlds) and all(w['transitions_per_second']>=config['minimum_transitions_per_second'] for w in worlds),
        latency=all(w['step_p95_ms'] is not None and w['step_p95_ms']<=config['maximum_step_p95_ms'] for w in worlds),
        errors=all(not w['error'] and w.get('frame_consistency_pass',True) for w in worlds),
        ram=original['ram_peak_fraction'] is not None and original['ram_peak_fraction']<=config['maximum_ram_fraction'],
        growth=original['tracked_rss_ratio'] is not None and original['tracked_rss_ratio']<=config['maximum_rss_growth'],
        oom=original['oom_kill_delta']==0,processes=not original['missing_processes'],
        swap_measured=original['swap_written_delta'] is not None)
    out=dict(original_result=str(path/'result.json'),original_status=original['engineering_thresholds'],
        amendment='2026-09-21 user accepts swap I/O',swap_acceptable=True,
        swap_written_delta=original['swap_written_delta'],gates=gates,
        amended_status='PASS' if all(gates.values()) else 'FAIL',
        scope='Measured local workload only; no model/replay memory or LAN capacity claim',
        worlds=worlds,gaps=original['gaps'])
    (path/'amended-result.json').write_text(json.dumps(out,indent=2))
    print(path.name,out['amended_status'],gates)
    return out


if __name__=='__main__':
    for value in sys.argv[1:]:assess(Path(value))
