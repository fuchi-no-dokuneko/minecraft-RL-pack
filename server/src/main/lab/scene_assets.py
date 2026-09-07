"""Scenario asset validation is limited to the explicitly requested experiment locks."""
import hashlib
import yaml
from .paths import ROOT
from .scene_model import Scenario

def load(path=None,overrides=None):
    path=path or ROOT/'server/config/content-config/scenario.yaml'
    data={**yaml.safe_load(path.read_text()),**(overrides or {})}
    data=Scenario.model_validate(data).model_dump(mode='json')
    for name,template in data['templates'].items():
        file=(ROOT/template['file']).resolve()
        if not file.is_relative_to(ROOT.resolve()/'assets/templates'):
            raise ValueError('TEMPLATE_OUTSIDE_ASSETS:'+name)
        if hashlib.sha256(file.read_bytes()).hexdigest()!=template['sha256']:
            raise ValueError('TEMPLATE_HASH_MISMATCH:'+name)
    return data
