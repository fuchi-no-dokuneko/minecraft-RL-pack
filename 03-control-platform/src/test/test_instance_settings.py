import pytest
from pydantic import ValidationError
from mc_contracts.errors import DomainError
from mc_platform.instance_settings import validate
from mc_platform.instance_api import Provision


def test_launch_settings_defaults_partial_override_and_retention():
    assert validate({})==dict(view_distance=2,simulation_distance=2)
    assert validate(dict(view_distance=4),dict(simulation_distance=8))==dict(view_distance=4,simulation_distance=8)
    assert validate(dict(view_distance=4,simulation_distance=8))==dict(view_distance=4,simulation_distance=8)


@pytest.mark.parametrize('value',[1,33,-1,2.5,'4',True,float('nan')])
def test_invalid_native_distances_reject(value):
    with pytest.raises(DomainError):validate({},dict(view_distance=value))
    with pytest.raises(ValidationError):Provision(name='a',port=25565,simulation_distance=value)


def test_unknown_launch_setting_is_not_silently_ignored():
    with pytest.raises(DomainError):validate({},dict(view_distnce=4))
    with pytest.raises(ValidationError):Provision(name='a',port=25565,view_distnce=4)
