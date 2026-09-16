import numpy as np


def gpu_report(samples):
    engines={};peak=0;clients=set()
    for row in samples:
        clients.update(row['gpu']);peak=max(peak,sum(g['resident_bytes'] for g in row['gpu'].values()))
    for before,after in zip(samples,samples[1:]):
        elapsed=after['at']-before['at']
        for key,gpu in after['gpu'].items():
            previous=before['gpu'].get(key)
            if previous is None or elapsed<=0:continue
            for engine,nanos in gpu['engine_ns'].items():
                old=previous['engine_ns'].get(engine)
                if old is not None and nanos>=old:
                    engines.setdefault(key+':'+engine,[]).append(100*(nanos-old)/(elapsed*1e9))
    return dict(status='MEASURED' if clients else 'UNAVAILABLE',resident_peak_bytes=peak if clients else None,
        engine_p95_percent={key:float(np.percentile(values,95)) for key,values in engines.items()})
