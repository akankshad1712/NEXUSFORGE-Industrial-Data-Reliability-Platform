from unittest.mock import Mock

from nexusforge.infrastructure.storage import S3CompatibleStore


def test_s3_store_put_returns_object_uri():
    client = Mock()
    store = S3CompatibleStore(client, "nexusforge-data")

    result = store.put(
        "telemetry/asset-001.json",
        b'{"temperature": 25.5}',
        "application/json",
    )

    client.put_object.assert_called_once_with(
        Bucket="nexusforge-data",
        Key="telemetry/asset-001.json",
        Body=b'{"temperature": 25.5}',
        ContentType="application/json",
    )
    assert result == "s3://nexusforge-data/telemetry/asset-001.json"


def test_s3_store_get_returns_object_bytes():
    client = Mock()
    body = Mock()
    body.read.return_value = b'{"temperature": 25.5}'
    client.get_object.return_value = {"Body": body}

    store = S3CompatibleStore(client, "nexusforge-data")

    result = store.get("telemetry/asset-001.json")

    client.get_object.assert_called_once_with(
        Bucket="nexusforge-data",
        Key="telemetry/asset-001.json",
    )
    body.read.assert_called_once_with()
    assert result == b'{"temperature": 25.5}'


def test_s3_store_supports_empty_object():
    client = Mock()
    body = Mock()
    body.read.return_value = b""
    client.get_object.return_value = {"Body": body}

    store = S3CompatibleStore(client, "test-bucket")

    assert store.get("empty.bin") == b""
