import json
import time
from pathlib import Path
from .provenance import ProvenanceCallback


class TrainingProgress(ProvenanceCallback):
    def __init__(self, directory, job_id):
        self.directory = Path(directory)
        self.started = time.monotonic()
        self.successes = 0
        super().__init__(self.directory / "transitions.jsonl", job_id)

    def _on_step(self):
        super()._on_step()
        self.successes += sum(i.get("end_reason") == "SUCCESS" for i in self.locals["infos"])
        if self.num_timesteps % 1000 == 0:
            elapsed = time.monotonic() - self.started
            report = dict(transitions=self.num_timesteps, elapsed_seconds=elapsed,
                          transitions_per_second=self.num_timesteps/elapsed,
                          successes=self.successes, loss=self.model.logger.name_to_value.get("train/loss"))
            (self.directory / "progress.json").write_text(json.dumps(report, indent=2))
            self.model.save(self.directory / "checkpoint")
            print("training", report, flush=True)
        return True
