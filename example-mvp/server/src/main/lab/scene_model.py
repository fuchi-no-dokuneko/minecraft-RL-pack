from pydantic import BaseModel,ConfigDict,Field,StrictInt,model_validator

class Box(BaseModel):
    min: tuple[StrictInt,StrictInt,StrictInt]
    max: tuple[StrictInt,StrictInt,StrictInt]
    @model_validator(mode='after')
    def bounds(self):
        if any(a>b for a,b in zip(self.min,self.max)):raise ValueError('INVERTED_BOUNDS')
        return self

class Template(BaseModel):
    file: str
    sha256: str=Field(pattern=r'^[0-9a-f]{64}$')

class Scenario(BaseModel):
    model_config=ConfigDict(extra='allow')
    seed: StrictInt
    world_copy: str
    templates: dict[str,Template]
    spawn_regions: dict[str,Box]
    region_overlap_priority: list[str]
    @model_validator(mode='after')
    def priorities(self):
        order=self.region_overlap_priority
        if len(set(order))!=len(order) or any(k not in self.spawn_regions for k in order):
            raise ValueError('INVALID_REGION_PRIORITY')
        return self
