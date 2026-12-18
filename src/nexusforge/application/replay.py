from dataclasses import dataclass


@dataclass(frozen=True)
class ReplayCommand:
    event_id: str
    tenant_id: str
    requested_by: str
    reason: str

def validate_replay(command: ReplayCommand, authorized_tenant: str) -> None:
    if command.tenant_id != authorized_tenant:
        raise PermissionError("Cross-tenant replay is forbidden")
    if len(command.reason.strip()) < 12:
        raise ValueError("Replay reason must contain at least 12 characters")
