from nexusforge.application.idempotency import idempotency_fingerprint


def test_same_tenant_key_and_payload_is_stable():
    a = idempotency_fingerprint("tenant-a", "key-1", {"x": 1, "y": 2})
    b = idempotency_fingerprint("tenant-a", "key-1", {"y": 2, "x": 1})
    assert a == b

def test_tenant_is_part_of_idempotency_scope():
    a = idempotency_fingerprint("tenant-a", "key-1", {"x": 1})
    b = idempotency_fingerprint("tenant-b", "key-1", {"x": 1})
    assert a != b
