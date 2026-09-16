import os
import sys
import time
from pathlib import Path
import yaml
from .train_castle import main


if __name__ == "__main__":
    app = Path(os.environ["MC_APP"])
    job = yaml.safe_load((app/"config/content-config/training-job.yaml").read_text())
    output = app/"data/train"/time.strftime("castle-%Y%m%d-%H%M%S")
    sys.argv = [sys.argv[0], "--world", job["world"], "--output", str(output)]
    main()
