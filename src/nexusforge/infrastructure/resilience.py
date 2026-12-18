from collections import deque
from time import monotonic

class CircuitBreaker:
    """Small in-process breaker; use a shared/distributed implementation when needed."""
    def __init__(self, failure_threshold: int = 5, recovery_seconds: float = 30.0):
        self.failure_threshold = failure_threshold
        self.recovery_seconds = recovery_seconds
        self.failures = 0
        self.opened_at: float | None = None

    def allow(self) -> bool:
        if self.opened_at is None:
            return True
        if monotonic() - self.opened_at >= self.recovery_seconds:
            return True
        return False

    def record_success(self) -> None:
        self.failures = 0
        self.opened_at = None

    def record_failure(self) -> None:
        self.failures += 1
        if self.failures >= self.failure_threshold and self.opened_at is None:
            self.opened_at = monotonic()

class BoundedAdmission:
    """Reject work above a configured in-flight capacity to provide backpressure."""
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.in_flight = 0

    def acquire(self) -> bool:
        if self.in_flight >= self.capacity:
            return False
        self.in_flight += 1
        return True

    def release(self) -> None:
        self.in_flight = max(0, self.in_flight - 1)
