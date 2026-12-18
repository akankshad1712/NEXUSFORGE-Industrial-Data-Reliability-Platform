from nexusforge.application.retry import retry_decision


def test_retry_stops_at_max_attempts():
    decision = retry_decision(5, max_attempts=5)
    assert decision.terminal and not decision.retry

def test_retry_delay_is_bounded():
    decision = retry_decision(3, max_attempts=5, base=2, cap=10)
    assert decision.retry and 0 <= decision.delay_seconds <= 8
