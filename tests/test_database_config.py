
import importlib

from nexusforge.infrastructure.database import Settings


def test_database_settings_defaults(monkeypatch):
    monkeypatch.delenv("DATABASE_URL", raising=False)
    monkeypatch.delenv("KAFKA_BOOTSTRAP_SERVERS", raising=False)

    settings = Settings(_env_file=None)

    assert settings.database_url == (
        "postgresql+psycopg://nexusforge:nexusforge@localhost:5432/nexusforge"
    )
    assert settings.kafka_bootstrap_servers == "localhost:19092"


def test_database_settings_environment_override(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "sqlite:///nexusforge_test.db")
    monkeypatch.setenv("KAFKA_BOOTSTRAP_SERVERS", "broker:9092")

    settings = Settings(_env_file=None)

    assert settings.database_url == "sqlite:///nexusforge_test.db"
    assert settings.kafka_bootstrap_servers == "broker:9092"


def test_engine_and_session_configuration(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "sqlite:///nexusforge_test.db")

    from nexusforge.infrastructure import database

    database = importlib.reload(database)

    assert str(database.engine.url) == "sqlite:///nexusforge_test.db"
    assert database.SessionLocal.kw["expire_on_commit"] is False
    assert database.SessionLocal.kw["bind"] is database.engine

    database.engine.dispose()

