
from nexusforge.domain.errors import (
    ContractViolation,
    DuplicateEvent,
    NexusForgeError,
    TenantContextMissing,
)


def test_base_error():
    error = NexusForgeError("application error")
    assert str(error) == "application error"


def test_contract_violation():
    error = ContractViolation("invalid contract")
    assert isinstance(error, NexusForgeError)
    assert str(error) == "invalid contract"


def test_duplicate_event():
    error = DuplicateEvent("duplicate event")
    assert isinstance(error, NexusForgeError)


def test_tenant_context_missing():
    error = TenantContextMissing("tenant missing")
    assert isinstance(error, NexusForgeError)
