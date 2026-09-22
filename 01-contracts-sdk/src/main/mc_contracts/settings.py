"""Shared configuration description; native services validate world semantics."""
import json
from pathlib import Path


def settings_schema():
    folder=Path(__file__).resolve().parents[3]/'config/content-config/settings'
    result={'$schema':'https://json-schema.org/draft/2020-12/schema',
            'type':'object','properties':{},'$defs':{},'additionalProperties':False}
    for name in json.loads((folder/'index.json').read_text()):
        part=json.loads((folder/name).read_text())
        for key in ('properties','$defs'):
            entries=part.get(key,{})
            if result[key].keys() & entries.keys():raise ValueError('DUPLICATE_SETTING')
            result[key].update(entries)
    result['required']=list(result['properties'])
    result['description']='Effective gameplay settings. Native validation also checks registries, AABB ordering, pool totals, unique IDs, tick integrality and resource limits.'
    return result
