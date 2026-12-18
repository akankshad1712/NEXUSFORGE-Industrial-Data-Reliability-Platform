import pytest

from nexusforge.domain.errors import TenantContextMissing
from nexusforge.infrastructure.tenant_context import (
    current_tenant,
    reset_tenant,
    set_tenant,
)


def test_current_tenant_raises_when_context_is_missing():
    with pytest.raises(TenantContextMissing, match="Tenant context is required"):
        current_tenant()


def test_set_and_get_tenant():
    token = set_tenant("tenant-a")

    try:
        assert current_tenant() == "tenant-a"
    finally:
        reset_tenant(token)


def test_reset_tenant_restores_previous_context():
    original_token = set_tenant("tenant-a")

    try:
        nested_token = set_tenant("tenant-b")

        assert current_tenant() == "tenant-b"

        reset_tenant(nested_token)

        assert current_tenant() == "tenant-a"
    finally:
        reset_tenant(original_token)


def test_tenant_context_isolated_between_contexts():
    import contextvars

    token = set_tenant("tenant-a")

    try:
        isolated_context = contextvars.Context()

        with pytest.raises(TenantContextMissing):
            isolated_context.run(current_tenant)

        assert current_tenant() == "tenant-a"
    finally:
        reset_tenant(token)
