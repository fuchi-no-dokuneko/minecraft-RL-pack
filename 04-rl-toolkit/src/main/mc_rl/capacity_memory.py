import statistics


def memory_report(config,resources):
    warm=config['warmup_seconds'];duration=config['measurement_seconds']
    measured=[r for r in resources if r['at']>=warm]
    first=[sum(p.get('rss',0) for p in r['processes'].values()) for r in measured if r['at']<warm+600]
    last=[sum(p.get('rss',0) for p in r['processes'].values()) for r in measured if r['at']>=warm+duration-600]
    ratio=statistics.mean(last)/statistics.mean(first) if first and last and duration>=1200 and statistics.mean(first)>0 else None
    peak=max((r['ram_used']/r['ram_total'] for r in resources),default=None)
    swap=resources[-1]['swap_written']-resources[0]['swap_written'] if resources else None
    oom=resources[-1]['oom_kill']-resources[0]['oom_kill'] if resources and all(r['oom_kill'] is not None for r in resources) else None
    missing=sorted({pid for r in resources for pid,p in r['processes'].items() if p.get('missing')})
    swap_pass=swap is not None and (config.get('swap_acceptable',False) or swap==0)
    passed=peak is not None and peak<=config['maximum_ram_fraction'] and swap_pass and oom==0
    passed &= ratio is not None and ratio<=config['maximum_rss_growth'] and not missing
    return dict(ram_peak_fraction=peak,tracked_rss_ratio=ratio,swap_written_delta=swap,
                oom_kill_delta=oom,missing_processes=missing,
                swap_acceptable=config.get('swap_acceptable',False)),passed
