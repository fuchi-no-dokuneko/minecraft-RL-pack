import json
from functools import lru_cache
from pathlib import Path


@lru_cache(maxsize=512)
def identity_examples(name):
    """Small previews; full identity/event histories remain in referenced evidence."""
    path=Path(name)
    if path.suffix!='.json' or path.stat().st_size>20_000_000:return []
    value=json.loads(path.read_text());found={};stack=[(value,{},'$')]
    fields=('world_uuid','incarnation','episode_id','tick','snapshot_id','request_id','event_id')
    while stack and len(found)<8:
        node,parent,where=stack.pop()
        if isinstance(node,dict):
            current=dict(parent)
            current.update({k:node[k] for k in fields if k in node and isinstance(node[k],(str,int))})
            if current.get('world_uuid') and current.get('episode_id'):
                key=(current['world_uuid'],current['episode_id'])
                found.setdefault(key,dict(source=name,json_path=where,**current))
            for key,child in node.items():
                if isinstance(child,(dict,list)):stack.append((child,current,where+'.'+key))
        elif isinstance(node,list):
            for index,child in enumerate(node):
                if isinstance(child,(dict,list)):stack.append((child,parent,where+f'[{index}]'))
    return list(found.values())
