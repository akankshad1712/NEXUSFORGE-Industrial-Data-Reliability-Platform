from dataclasses import dataclass


@dataclass(frozen=True)
class Contract:
    name: str
    version: int
    required_fields: tuple[str, ...]
    compatibility: str

CONTRACTS = {
    ("industrial.telemetry", 1): {
        "name": "industrial.telemetry",
        "version": 1,
        "required_fields": ["asset_id", "metric", "value", "unit", "observed_at"],
        "compatibility": "backward",
        "owner": "industrial-data"
    }
}

def check_backward_compatibility(old_fields: set[str], new_fields: set[str]) -> bool:
    """A backward-compatible additive change retains every old required field."""
    return old_fields.issubset(new_fields)
