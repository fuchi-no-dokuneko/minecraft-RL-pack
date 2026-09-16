from collections import deque
from typing import Literal
from uuid import UUID
from pydantic import BaseModel,ConfigDict,Field
from mc_contracts.errors import DomainError


class WorldPoint(BaseModel):
    model_config=ConfigDict(extra='forbid')
    world_uuid:UUID
    incarnation:int=Field(ge=1)
    episode_id:UUID
    tick:int=Field(ge=0)


class MetricSample(BaseModel):
    model_config=ConfigDict(extra='forbid',allow_inf_nan=False)
    job_id:str=Field(pattern=r'^[a-zA-Z0-9_.:-]{1,96}$')
    sequence:int=Field(ge=0)
    status:Literal['RUNNING','COMPLETED','ABORTED']='RUNNING'
    worlds:list[WorldPoint]=Field(min_length=1,max_length=32)
    transitions:int=Field(ge=0)
    elapsed_seconds:float=Field(ge=0)
    transitions_per_second:float=Field(ge=0)
    successes:int=Field(ge=0)
    loss:float|None=None
    parameter_delta:float|None=Field(default=None,ge=0)


class TrainingMetrics:
    def __init__(self):
        self.jobs={}

    def publish(self,sample,registry):
        value=sample.model_dump(mode='json')
        for point in sample.worlds:
            world=registry.get(str(point.world_uuid))
            if world.incarnation!=point.incarnation:
                raise DomainError('WORLD_UNAVAILABLE',reason='training incarnation changed')
        rows=self.jobs.get(sample.job_id)
        if rows:
            if sample.sequence==rows[-1]['sequence'] and value==rows[-1]:return rows[-1]
            if sample.sequence<=rows[-1]['sequence']:raise DomainError('STALE_REQUEST')
        else:
            if len(self.jobs)>=128:raise DomainError('NO_CAPACITY',reason='training metric job limit')
            rows=self.jobs[sample.job_id]=deque(maxlen=256)
        rows.append(value)
        return value

    def listing(self):
        return [dict(job_id=key,latest=rows[-1],samples=list(rows)) for key,rows in self.jobs.items()]
