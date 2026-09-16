import pytest
from mc_contracts.errors import DomainError
from mc_platform.sessions import Sessions


def test_competition_and_revoked_lease_cannot_act():
    sessions = Sessions()
    lease = sessions.acquire(sessions.actors, ("world", "actor"), "mcp")
    with pytest.raises(DomainError, match="CONTROL_CONFLICT"):
        sessions.acquire(sessions.actors, ("world", "actor"), "gym")
    assert sessions.actor("world", "actor", lease["session_id"])["controller_id"] == "mcp"
    del sessions.actors[("world", "actor")]
    sessions.acquire(sessions.actors, ("world", "actor"), "gym")
    with pytest.raises(DomainError, match="CONTROL_CONFLICT"):
        sessions.actor("world", "actor", lease["session_id"])
