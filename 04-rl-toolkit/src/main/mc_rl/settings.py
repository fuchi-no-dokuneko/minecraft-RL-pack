from pathlib import Path
import math
import yaml


def timeouts():
    app=Path(__file__).resolve().parents[3]
    config=yaml.safe_load((app/'config/config.yaml').read_text())
    result={k:float(config[k]) for k in ['world_ready_timeout_ms','vector_batch_timeout_ms']}
    if any(not math.isfinite(v) or v<=0 for v in result.values()):
        raise ValueError('Startup and batch deadlines must be positive milliseconds')
    return result
