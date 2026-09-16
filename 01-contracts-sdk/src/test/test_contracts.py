import math
import pytest
from pydantic import ValidationError
from mc_contracts.models import Move, Step, Port


@pytest.mark.parametrize("x,z", [(math.nan, 0), (math.inf, 0), (.8, .8)])
def test_invalid_movement_rejected_before_transport(x, z):
    with pytest.raises(ValidationError):
        Move(world_dx=x, world_dz=z)


@pytest.mark.parametrize("ticks", [0, -1, 10001])
def test_tick_quota_is_bounded(ticks):
    with pytest.raises(ValidationError):
        Step(expected_tick=0, n_ticks=ticks)


def test_unprivileged_public_port_default():
    port = Port(port=8443, purpose="control")
    assert port.policy == "public" and not port.enable_whitelist
    with pytest.raises(ValidationError):
        Port(port=443, purpose="control")
