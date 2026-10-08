"""Installed packages carry the same manifest embedded in the native Driver."""
import json
from importlib.resources import files
from .errors import DomainError


def identity():
    return json.loads(files('mc_contracts').joinpath('protocol.json').read_text())


def validate_registration(info):
    expected=identity();actual=info.get('contract')
    if actual!=expected:
        raise DomainError('PROTOCOL_MISMATCH',expected=expected,received=actual)
