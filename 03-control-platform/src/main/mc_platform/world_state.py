import asyncio
from dataclasses import dataclass,field


@dataclass
class World:
    world_uuid:str
    incarnation:int
    info:dict
    queue:asyncio.Queue=field(default_factory=asyncio.Queue)
    pending:dict=field(default_factory=dict)
    dispatched:dict=field(default_factory=dict)
    operations:dict=field(default_factory=dict)
    sequence:int=0
    connected:bool=True
    reconciled:bool=True
