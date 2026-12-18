class NexusForgeError(Exception):
    """Base application error."""

class ContractViolation(NexusForgeError):
    pass

class DuplicateEvent(NexusForgeError):
    pass

class TenantContextMissing(NexusForgeError):
    pass
