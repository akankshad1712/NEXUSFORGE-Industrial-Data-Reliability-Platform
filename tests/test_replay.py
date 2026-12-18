import pytest

from nexusforge.application.replay import ReplayCommand, validate_replay


def test_replay_requires_same_tenant_and_reason():
    cmd = ReplayCommand("e1", "tenant-a", "operator", "replay after source correction")
    validate_replay(cmd, "tenant-a")
    with pytest.raises(PermissionError):
        validate_replay(cmd, "tenant-b")
