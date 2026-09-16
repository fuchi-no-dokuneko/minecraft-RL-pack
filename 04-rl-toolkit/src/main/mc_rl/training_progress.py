import json
import time
from pathlib import Path
from .provenance import ProvenanceCallback
from .metric_publisher import MetricPublisher


class TrainingProgress(ProvenanceCallback):
    def __init__(self, directory, job_id):
        self.directory = Path(directory)
        self.started = time.monotonic()
        self.successes = 0
        self.sequence=0;self.worlds=[];self.publisher=None
        super().__init__(self.directory / "transitions.jsonl", job_id)

    def _on_training_start(self):
        self.directory.mkdir(parents=True,exist_ok=True)
        self.publisher=MetricPublisher(self.directory)

    def report(self,status):
        if not self.worlds:return
        elapsed=time.monotonic()-self.started;self.sequence+=1
        loss=self.model.logger.name_to_value.get('train/loss')
        report=dict(job_id=self.job_id,sequence=self.sequence,status=status,worlds=self.worlds,
            transitions=self.num_timesteps,elapsed_seconds=elapsed,
            transitions_per_second=self.num_timesteps/elapsed,successes=self.successes,
            loss=float(loss) if loss is not None else None)
        (self.directory/'progress.json').write_text(json.dumps(report,indent=2))
        self.publisher.submit(report)
        print('training',report,flush=True)

    def finish(self,status):
        if self.publisher:
            self.report(status);self.publisher.close();self.publisher=None

    def _on_training_end(self):
        self.finish('COMPLETED')

    def _on_step(self):
        super()._on_step()
        self.successes += sum(i.get("end_reason") == "SUCCESS" for i in self.locals["infos"])
        self.worlds=[dict(world_uuid=p['world_uuid'],incarnation=p['incarnation'],
            episode_id=p['episode_id'],tick=p['tick_end']) for p in
            (i['provenance'] for i in self.locals['infos'])]
        if self.num_timesteps % 1000 == 0:
            self.report('RUNNING')
            self.model.save(self.directory / "checkpoint")
        return True
