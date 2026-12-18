from dataclasses import dataclass
from random import uniform


@dataclass(frozen=True)
class RetryDecision:
    retry: bool
    delay_seconds: float
    terminal: bool

def retry_decision(attempt: int, max_attempts: int = 5, base: float = 1.0, cap: float = 300.0) -> RetryDecision:
    if attempt >= max_attempts:
        return RetryDecision(False, 0.0, True)
    # Full jitter reduces synchronized retry storms.
    delay = uniform(0, min(cap, base * (2 ** max(0, attempt - 1))))
    return RetryDecision(True, delay, False)
