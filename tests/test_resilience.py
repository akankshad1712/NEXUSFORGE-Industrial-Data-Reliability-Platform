from nexusforge.infrastructure.resilience import BoundedAdmission, CircuitBreaker


def test_admission_applies_backpressure():
    gate = BoundedAdmission(1)
    assert gate.acquire()
    assert not gate.acquire()
    gate.release()
    assert gate.acquire()

def test_breaker_opens_after_threshold():
    breaker = CircuitBreaker(failure_threshold=2)
    breaker.record_failure()
    breaker.record_failure()
    assert not breaker.allow()
