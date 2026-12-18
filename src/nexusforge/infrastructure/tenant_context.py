from contextvars import ContextVar

from nexusforge.domain.errors import TenantContextMissing

_current_tenant: ContextVar[str | None] = ContextVar("current_tenant", default=None)

def set_tenant(tenant_id: str):
    return _current_tenant.set(tenant_id)

def reset_tenant(token) -> None:
    _current_tenant.reset(token)

def current_tenant() -> str:
    tenant = _current_tenant.get()
    if not tenant:
        raise TenantContextMissing("Tenant context is required")
    return tenant
